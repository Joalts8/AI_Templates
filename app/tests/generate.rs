use std::fs;
use std::path::Path;

use ai_templates::{generate, Mode, Options};
use tempfile::TempDir;

fn opts(name: &str, mode: Mode, parent: &Path) -> Options {
    Options {
        name: name.to_string(),
        mode,
        dir: Some(parent.to_path_buf()),
        force: false,
    }
}

#[test]
fn genera_un_proyecto_sdd_completo() {
    let temp = TempDir::new().unwrap();
    generate(&opts("mi-proyecto", Mode::Sdd, temp.path())).unwrap();

    let root = temp.path().join("mi-proyecto");
    for file in [
        "AGENTS.md",
        "README.md",
        "SECURITY.md",
        "CODE_OF_CONDUCT.md",
        "CONTRIBUTING.md",
        ".env.example",
        ".agents/agents/reviewer.md",
        ".agents/agents/writer.md",
        ".agents/skills/constitution/SKILL.md",
        ".agents/skills/sdd/SKILL.md",
        ".github/pull_request_template.md",
        ".github/ISSUE_TEMPLATE/bug_report.md",
    ] {
        assert!(root.join(file).is_file(), "falta {file}");
    }

    for dir in ["constitution", "docs/ADR", "features", "src"] {
        assert!(root.join(dir).is_dir(), "falta la carpeta {dir}");
    }

    // Exclusivo de ODD: no debe aparecer.
    assert!(!root.join(".agents/skills/odd").exists());
    assert!(!root.join("docs/fast").exists());
    // La guía del repo no se copia.
    assert!(!root.join("docs/github.md").exists());

    let readme = fs::read_to_string(root.join("README.md")).unwrap();
    assert!(readme.starts_with("# mi-proyecto"));
    assert!(!readme.contains("{{project_name}}"));
}

#[test]
fn genera_un_proyecto_odd_completo() {
    let temp = TempDir::new().unwrap();
    generate(&opts("otro-proyecto", Mode::Odd, temp.path())).unwrap();

    let root = temp.path().join("otro-proyecto");
    for file in [
        "AGENTS.md",
        ".agents/agents/reviewer.md",
        ".agents/agents/writer.md",
        ".agents/hooks.json",
        ".agents/hooks/sync_roadmap.py",
        ".agents/skills/odd/SKILL.md",
        ".agents/skills/sdd-plan/SKILL.md",
    ] {
        assert!(root.join(file).is_file(), "falta {file}");
    }

    for dir in ["constitution", "docs/ADR", "docs/fast", "features", "src"] {
        assert!(root.join(dir).is_dir(), "falta la carpeta {dir}");
    }

    // Exclusivo de SDD: no debe aparecer.
    assert!(!root.join(".agents/skills/sdd-change").exists());
}

#[test]
fn no_sobrescribe_un_directorio_con_contenido_sin_force() {
    let temp = TempDir::new().unwrap();
    let root = temp.path().join("ocupado");
    fs::create_dir_all(&root).unwrap();
    fs::write(root.join("importante.txt"), "no borrar").unwrap();

    let err = generate(&opts("ocupado", Mode::Sdd, temp.path())).unwrap_err();
    assert!(err.to_string().contains("no está vacío"), "{err}");
    assert_eq!(
        fs::read_to_string(root.join("importante.txt")).unwrap(),
        "no borrar"
    );
}

#[test]
fn force_permite_generar_sobre_un_directorio_con_contenido() {
    let temp = TempDir::new().unwrap();
    let root = temp.path().join("ocupado");
    fs::create_dir_all(&root).unwrap();
    fs::write(root.join("importante.txt"), "no borrar").unwrap();

    let mut options = opts("ocupado", Mode::Sdd, temp.path());
    options.force = true;
    generate(&options).unwrap();

    assert!(root.join("AGENTS.md").is_file());
    // No se borra lo que ya había.
    assert!(root.join("importante.txt").is_file());
}

#[test]
fn rechaza_un_nombre_invalido() {
    let temp = TempDir::new().unwrap();
    for name in ["", " ", "a/b", "."] {
        assert!(
            generate(&opts(name, Mode::Sdd, temp.path())).is_err(),
            "aceptó {name:?}"
        );
    }
}
