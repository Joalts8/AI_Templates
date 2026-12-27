# Contribuir a AI_Templates

Gracias por querer contribuir. Este repositorio tiene dos partes bien distintas: las **plantillas** (`Templates/`) y el **generador** (`app/`). Antes de abrir un PR, identifica cuál vas a tocar.

## Antes de empezar

1. Abre un issue o comenta el existente para acordar el cambio.
2. Haz un fork y trabaja en una rama (`feat/...`, `fix/...`, `docs/...`).
3. No incluyas cambios no relacionados en el mismo PR.

## Requisitos

- Rust estable reciente (`cargo`, `rustc`).
- Git.
- Para probar plantillas generadas: no hace falta nada más, el generador es autocontenido.

## Estructura

```text
Templates/
├── global/   ← común a SDD y ODD; se copia siempre
├── SDD/      ← solo SDD
├── ODD/      ← solo ODD
└── docs/     ← documentación del repo; nunca se copia
app/          ← generador en Rust
```

## Reglas de las plantillas

Estas reglas mantienen la composición `global + modo` predecible:

- **`global/` solo contiene lo que comparten ambos modos.** Si algo es exclusivo de SDD u ODD, va en su carpeta.
- **No dupliques rutas.** Si una misma ruta existe en `global/` y en un modo, el generador aborta por colisión.
- **No añadas `.gitignore`, `LICENSE`, `.keep` ni `.zed/`.** El proyecto generado los crea según su stack.
- **`Templates/docs/` no se copia.** Es documentación del repositorio.
- **Cada modo conserva su `AGENTS.md` completo.** No hay deltas ni herencia entre ellos.
- **Las carpetas vacías las crea la app**, no se versionan con `.keep`.
- **Los placeholders son `{{project_name}}`.** Los `<...>` son campos que rellena el usuario o el agente; la app no los toca.
- **Nada específico de un stack en `global/`.** Un Dockerfile de Java, un `package.json` o un workflow de despliegue concreto no van ahí.

Si cambias una skill, un agente o un `AGENTS.md`, actualiza también la documentación afectada en `Templates/README.md` o `Templates/docs/`.

## Desarrollo del generador

```bash
cd app
cargo fmt --all              # formatea el código (usa -- --check solo para comprobar)
cargo clippy --all-targets --all-features -- -D warnings
cargo test --locked
```

Prueba manual de una generación:

```bash
cd app
cargo run -- new prueba-sdd --mode sdd --dir ../tmp
cargo run -- new prueba-odd --mode odd --dir ../tmp
```

Comprueba que:

- el árbol coincide con el documentado en `Templates/README.md`;
- las carpetas vacías existen;
- no queda `{{project_name}}`;
- un proyecto SDD no contiene skills exclusivas de ODD (y al revés);
- no aparece `Templates/docs/`.

Los tests de integración viven en `app/tests/generate.rs`. Si cambias la composición o las rutas, actualízalos.

### Añadir o quitar archivos de plantilla

El generador embebe `Templates/` en tiempo de compilación con `include_dir!`. No hay lista de archivos que mantener: lo que esté en `global/`, `SDD/` u `ODD/` se copia. Sí debes actualizar los tests y los árboles de `Templates/README.md` cuando cambie la estructura.

## Commits

Usa [Conventional Commits](https://www.conventionalcommits.org/) en español:

```text
feat: añade modo odd
fix: corrige la detección de colisiones
docs: explica la instalación con binarios
ci: publica binarios arm64
chore: actualiza dependencias
```

## Pull Requests

- Un cambio por PR, con una descripción clara de qué y por qué.
- Incluye tests si tocas el generador y actualiza la documentación si tocas las plantillas.
- Asegúrate de que `fmt`, `clippy` y `test` pasan; el CI ejecuta `fmt` y `clippy` en Linux (`ubuntu-latest`) y `test` en Linux, Windows y macOS.
- Si el cambio afecta a las plantillas, indica qué proyecto (SDD u ODD) y qué archivos se ven afectados.

## Releases

El CD se dispara al empujar un tag `v*`:

```bash
git tag v0.1.0
git push origin v0.1.0
```

Publica los binarios de Linux, Windows y macOS en x86_64 y ARM64. Antes del tag, actualiza `version` en `app/Cargo.toml` y comprueba que el CI está en verde. No publiques un tag si la generación de ambos modos no está verificada.

## Seguridad

No abras issues públicos con detalles de vulnerabilidades. Usa el reporte privado de GitHub: `Security > Advisories > Report a vulnerability`.
