use std::path::PathBuf;

use ai_templates::{generate, Mode, Options};
use clap::{Parser, Subcommand};

#[derive(Parser)]
#[command(name = "ai-templates", version, about = "Genera proyectos SDD u ODD")]
struct Cli {
    #[command(subcommand)]
    command: Command,
}

#[derive(Subcommand)]
enum Command {
    /// Crea un proyecto nuevo a partir de las plantillas.
    New {
        /// Nombre del proyecto.
        name: String,
        /// Modo de desarrollo.
        #[arg(long, value_enum)]
        mode: Mode,
        /// Directorio padre donde crear el proyecto.
        #[arg(long)]
        dir: Option<PathBuf>,
        /// Sobrescribe aunque el destino tenga contenido.
        #[arg(long)]
        force: bool,
    },
}

fn main() -> anyhow::Result<()> {
    let cli = Cli::parse();

    match cli.command {
        Command::New {
            name,
            mode,
            dir,
            force,
        } => {
            let dest = generate(&Options {
                name,
                mode,
                dir,
                force,
            })?;
            println!("Proyecto creado en {}", dest.display());
        }
    }

    Ok(())
}
