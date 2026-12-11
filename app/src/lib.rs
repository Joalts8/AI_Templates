use std::collections::HashSet;
use std::fs;
use std::path::{Path, PathBuf};

use anyhow::{bail, Context, Result};
use clap::ValueEnum;
use include_dir::{include_dir, Dir};

static GLOBAL: Dir<'_> = include_dir!("$CARGO_MANIFEST_DIR/../Templates/global");
static SDD: Dir<'_> = include_dir!("$CARGO_MANIFEST_DIR/../Templates/SDD");
static ODD: Dir<'_> = include_dir!("$CARGO_MANIFEST_DIR/../Templates/ODD");

#[derive(Clone, Copy, Debug, PartialEq, Eq, ValueEnum)]
pub enum Mode {
    Sdd,
    Odd,
}

impl Mode {
    fn dir(self) -> &'static Dir<'static> {
        match self {
            Mode::Sdd => &SDD,
            Mode::Odd => &ODD,
        }
    }

    /// Carpetas vacías que el proyecto necesita pero que no viajan en git.
    fn empty_dirs(self) -> &'static [&'static str] {
        match self {
            Mode::Sdd => &["constitution", "docs/ADR", "features", "src"],
            Mode::Odd => &["constitution", "docs/ADR", "docs/fast", "features", "src"],
        }
    }
}

#[derive(Debug)]
pub struct Options {
    pub name: String,
    pub mode: Mode,
    /// Directorio padre donde se crea `<name>`. Si falta, se usa el actual.
    pub dir: Option<PathBuf>,
    /// Sobrescribe aunque el destino tenga contenido.
    pub force: bool,
}

pub fn generate(options: &Options) -> Result<PathBuf> {
    let name = validate_name(&options.name)?;
    let parent = options.dir.clone().unwrap_or_else(|| PathBuf::from("."));
    let dest = parent.join(name);

    if dest.exists() {
        if !dest.is_dir() {
            bail!(
                "El destino {} ya existe y no es un directorio",
                dest.display()
            );
        }
        let mut entries = fs::read_dir(&dest).context("no se pudo leer el destino")?;
        if !options.force && entries.next().is_some() {
            bail!(
                "El destino {} no está vacío. Usa --force para sobrescribir.",
                dest.display()
            );
        }
    }

    let mut written = HashSet::new();
    copy_dir(&GLOBAL, &dest, name, &mut written)?;
    copy_dir(options.mode.dir(), &dest, name, &mut written)?;

    for dir in options.mode.empty_dirs() {
        fs::create_dir_all(dest.join(dir))
            .with_context(|| format!("no se pudo crear la carpeta {dir}"))?;
    }

    Ok(dest)
}

fn validate_name(name: &str) -> Result<&str> {
    let trimmed = name.trim();
    if trimmed.is_empty()
        || trimmed == "."
        || trimmed == ".."
        || trimmed.chars().any(|c| matches!(c, '/' | '\\' | ':'))
    {
        bail!("Nombre de proyecto inválido: {name:?}");
    }
    Ok(trimmed)
}

fn copy_dir(
    dir: &Dir<'_>,
    dest: &Path,
    project: &str,
    written: &mut HashSet<PathBuf>,
) -> Result<()> {
    for entry in dir.entries() {
        match entry {
            include_dir::DirEntry::Dir(sub) => copy_dir(sub, dest, project, written)?,
            include_dir::DirEntry::File(file) => {
                let relative = file.path();
                if !written.insert(relative.to_path_buf()) {
                    bail!(
                        "Colisión de plantillas en {}: la ruta aparece en global y en el modo.",
                        relative.display()
                    );
                }

                let target = dest.join(relative);
                if let Some(parent) = target.parent() {
                    fs::create_dir_all(parent)?;
                }
                match std::str::from_utf8(file.contents()) {
                    Ok(text) => fs::write(&target, text.replace("{{project_name}}", project))?,
                    Err(_) => fs::write(&target, file.contents())?,
                }
            }
        }
    }
    Ok(())
}
