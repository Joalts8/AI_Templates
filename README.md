# AI_Templates

Plantillas para crear proyectos con **SDD** (Spec-Driven Development) u **ODD** (Organic-Driven Development), más un generador en Rust que compone la plantilla automáticamente.

[![Release](https://img.shields.io/github/v/release/Joalts8/AI_Templates)](https://github.com/Joalts8/AI_Templates/releases)
[![CI](https://github.com/Joalts8/AI_Templates/actions/workflows/ci.yml/badge.svg)](https://github.com/Joalts8/AI_Templates/actions/workflows/ci.yml)

## Estructura del repositorio

```text
AI_Templates/
├── Templates/
│   ├── README.md      ← lo común a ambos modos, composición y uso manual
│   ├── global/        ← archivos comunes a SDD y ODD
│   ├── SDD/           ← solo lo específico de SDD
│   ├── ODD/           ← solo lo específico de ODD
│   └── docs/          ← documentación del repo (no se copia): sdd.md, odd.md, github.md
└── app/               ← generador en Rust
```

## Requisitos

- **Para usar un binario precompilado:** ninguno. Es un ejecutable autocontenido.
- **Para compilar:** Rust estable reciente (`rustc` y `cargo`). No hay dependencias nativas ni servicios externos.

## Instalación

### Binarios precompilados (recomendado)

Descarga el archivo de la última [Release](https://github.com/Joalts8/AI_Templates/releases) según tu sistema:

| Sistema | Arquitectura | Archivo |
| :--- | :--- | :--- |
| Windows | x86_64 | `ai-templates-x86_64-pc-windows-msvc.zip` |
| Windows | ARM64 | `ai-templates-aarch64-pc-windows-msvc.zip` |
| Linux | x86_64 | `ai-templates-x86_64-unknown-linux-gnu.tar.gz` |
| Linux | ARM64 | `ai-templates-aarch64-unknown-linux-gnu.tar.gz` |
| macOS | Intel | `ai-templates-x86_64-apple-darwin.tar.gz` |
| macOS | Apple Silicon | `ai-templates-aarch64-apple-darwin.tar.gz` |

**Windows (.exe)**

1. Descomprime el `.zip`.
2. Ejecuta `ai-templates.exe` desde esa carpeta o muévelo a una ruta del `PATH` (por ejemplo `C:\Tools\`).
3. Si SmartScreen lo bloquea, usa **Más información → Ejecutar de todas formas**. El binario no está firmado.

**Linux**

```bash
tar xzf ai-templates-x86_64-unknown-linux-gnu.tar.gz
chmod +x ai-templates
sudo mv ai-templates /usr/local/bin/
ai-templates --version
```

**macOS**

```bash
tar xzf ai-templates-aarch64-apple-darwin.tar.gz
chmod +x ai-templates
sudo mv ai-templates /usr/local/bin/
```

El binario no está firmado ni notarizado. Si Gatekeeper lo bloquea:

```bash
xattr -d com.apple.quarantine /usr/local/bin/ai-templates
```

### Desde el código fuente

```bash
git clone https://github.com/Joalts8/AI_Templates.git
cd AI_Templates/app
cargo install --path . --locked
```

Queda en `~/.cargo/bin/ai-templates` (en Windows, `%USERPROFILE%\.cargo\bin\ai-templates.exe`).

Para compilar sin instalar:

```bash
cd app
cargo build --release
# binario en app/target/release/ai-templates
```

### Gestores de paquetes

Todavía **no** hay paquete en AUR, Homebrew, winget, Scoop ni Chocolatey. Las vías disponibles son las dos anteriores. Si quieres mantener un paquete para tu gestor, el binario de la Release es suficiente: no tiene dependencias en tiempo de ejecución.

## Uso

```bash
ai-templates new mi-proyecto --mode sdd
ai-templates new mi-proyecto --mode odd
```

| Argumento / opción | Descripción |
| :--- | :--- |
| `<nombre>` | Nombre del proyecto. También se usa como nombre de la carpeta. |
| `--mode sdd\|odd` | Modo de desarrollo. Obligatorio. |
| `--dir <ruta>` | Directorio **padre** donde crear el proyecto. Por defecto, el actual. |
| `--force` | Genera aunque el destino ya tenga contenido. No borra archivos ajenos. |

Ejemplos:

```bash
# Crear el proyecto en ./mi-proyecto
ai-templates new mi-proyecto --mode sdd

# Crear el proyecto en C:\Proyectos\mi-proyecto (Windows)
ai-templates new mi-proyecto --mode odd --dir C:\Proyectos

# Regenerar las plantillas sobre un proyecto existente
ai-templates new mi-proyecto --mode sdd --force
```

Qué hace:

1. Copia `Templates/global/` y el modo elegido, sin mezclar rutas.
2. Crea las carpetas vacías del modo (`constitution/`, `docs/ADR/`, `features/`, `src/`; ODD añade `docs/fast/`).
3. Sustituye `{{project_name}}` en el `README.md` generado.
4. Aborta si el destino existe y no está vacío, salvo con `--force`.

El proyecto generado es autocontenido: no necesita este repositorio.

## Subagentes, hooks y compatibilidad con CLIs

Los subagentes de `.agents/agents/` (`reviewer` y `writer`, comunes a SDD y ODD — incluido el Carril Rojo indivisible) están escritos para **Antigravity** y usan campos propios de esa herramienta: `model: pro|flash_lite`, `subagent: true` y `tools: [read_file, write_file, edit_file]`.

Si usas otro CLI o IDE (Claude Code, Cursor, Codex, OpenCode…), **hay que adaptarlos**: esos campos no se interpretan igual y debes traducirlos a los modelos y permisos equivalentes de tu herramienta (en OpenCode, por ejemplo, `model: <proveedor>/<modelo>` y reglas `tools`/`permissions`).

La intención se mantiene en cualquier CLI:

- El auditor (`reviewer`) usa un modelo de mayor razonamiento (`pro`) y es de solo lectura (`read_file`).
- El redactor (`writer`) usa un modelo rápido y barato (`flash_lite`), con permiso de lectura y escritura (`read_file`, `write_file`, `edit_file`).
- Si tu herramienta no soporta subagentes, cambia el modelo del worker para esas tareas.

### Hooks (ODD)

En ODD, `.agents/hooks.json` registra los scripts de `.agents/hooks/` como **hooks reales de Antigravity** (`SessionStart` para `check_open_features.py`, y `PostToolUse` en `write_file|edit_file` para `sync_roadmap.py` y `check_odd_placeholders.py`).

Los tres scripts son duales (aceptan JSON por `stdin` como hook y argumentos por CLI en modo manual). Si usas otro CLI que no lea `.agents/hooks.json`:

- Traduce `.agents/hooks.json` al formato de hooks de tu herramienta, **o**
- Ejecútalos manualmente desde las skills o `AGENTS.md`: `python .agents/hooks/sync_roadmap.py`, `python .agents/hooks/check_open_features.py` y `python .agents/hooks/check_odd_placeholders.py <archivo.md>`.

El resto es portable tal cual: skills (`SKILL.md` + `assets/`), `AGENTS.md`, `constitution/`, `features/` y `docs/`. Está explicado con más detalle en [`Templates/README.md`](Templates/README.md#subagentes-hooks-y-portabilidad-entre-clis).

## Documentación de las plantillas

- [`Templates/README.md`](Templates/README.md): composición, contenido común, uso manual y diferencias entre modos.
- [`Templates/docs/sdd.md`](Templates/docs/sdd.md): flujo SDD.
- [`Templates/docs/odd.md`](Templates/docs/odd.md): carriles ODD.
- [`Templates/docs/github.md`](Templates/docs/github.md): guía de `.github/`, CI/CD y configuración de GitHub.

## Seguridad en GitHub (proyectos generados)

Las plantillas incluyen `.github/workflows/security.yml` y `.github/dependabot.yml`, pero **no funcionan solos**: GitHub necesita permisos, secretos y ajustes que solo se pueden activar desde la interfaz web o desde el propio repositorio.

### 1. Ajusta Dependabot a tu stack

`dependabot.yml` viene con `package-ecosystem: "maven"`. Si tu proyecto no es Java, cámbialo o Dependabot fallará al no encontrar el manifiesto:

| Stack | `package-ecosystem` |
| :--- | :--- |
| Rust | `cargo` |
| Node.js (npm, pnpm, yarn) | `npm` |
| Python | `pip` |
| Java (Maven / Gradle) | `maven` / `gradle` |
| Go | `gomod` |
| Docker | `docker` |

Ajusta también `directory` si el manifiesto no está en la raíz. El bloque de `github-actions` no hace falta tocarlo.

### 2. Secretos (opcionales)

En `Settings > Secrets and variables > Actions`:

| Secreto | Workflow | Uso |
| :--- | :--- | :--- |
| `OPENAI_API_KEY` o `ANTHROPIC_API_KEY` | `security.yml` (Strix) | Pentesting dinámico con IA. |
| `STRIX_API_KEY` | `security.yml` (Strix) | Plataforma Strix gestionada, si la usas. |
| `VIRUSTOTAL_API_KEY` | `security.yml` (VirusTotal) | Reputación de dependencias npm. Sin clave, el job se omite. |

`GITHUB_TOKEN` lo genera GitHub automáticamente. El workflow ya declara `security-events: write` para subir los SARIF.

### 3. Activa el análisis de seguridad

- **Code scanning:** el workflow sube SARIF a `Security > Code scanning`. En repositorios públicos es gratis; en privados requiere GitHub Advanced Security. Si no está disponible, los escaneos siguen ejecutándose pero los resultados no aparecen en la pestaña Security.
- **Dependabot alerts y security updates:** actívalos en `Settings > Code security and analysis` para que Dependabot abra PRs de vulnerabilidades, además de las actualizaciones semanales.
- **Secret scanning y push protection:** actívalos en la misma pantalla para bloquear credenciales antes de que lleguen al repositorio.
- **Private vulnerability reporting:** actívalo en `Security > Advisories` para recibir reportes privados.

### 4. Protege las ramas

En `Settings > Branches`, añade una regla para `main` (y `develop` si la usas) con:

- **Require a pull request before merging**.
- **Require status checks to pass before merging**, marcando al menos:
  - `Escaneo de Secretos y SAST Universal`
  - `SCA de Dependencias y Vulnerabilidades`

### 5. Ten en cuenta el alcance de cada job

- `security.yml` se ejecuta en pushes a ramas que no sean `main`/`develop`, en PRs hacia `main`/`develop`, y cada lunes a las 03:00 UTC.
- **Semgrep** es informativo por defecto (`|| true`: no bloquea PRs, solo sube SARIF). Para hacerlo bloqueante, añade `--error` y quita `|| true`.
- **Strix** corre solo bajo demanda (`workflow_dispatch`). **Noir** y **VirusTotal** corren en el `schedule` semanal y en `workflow_dispatch` (no en cada push/PR); en manual se pueden desactivar con sus inputs.
- **VirusTotal** solo revisa `package-lock.json` (**dependencias npm**) y limita las consultas por la cuota de la API. Si tu proyecto usa otro stack (Maven, Gradle, Cargo, pip…), hay que adaptar el script del job.
- Las imágenes Docker de **Semgrep** y **Noir** usan `latest` por defecto; si necesitas escaneos reproducibles o evitar cambios inesperados, fíjalas a un tag de versión concreto en `security.yml`.
- En PRs desde forks no hay acceso a secretos: Strix y VirusTotal no podrán ejecutarse.

La guía completa, con las plantillas de CI y CD, está en [`Templates/docs/github.md`](Templates/docs/github.md).

## Desarrollo

```bash
cd app
cargo fmt --all -- --check
cargo clippy --all-targets --all-features -- -D warnings
cargo test --locked
```

Los tags `v*` disparan el CD y publican los seis binarios. Ver [`CONTRIBUTING.md`](CONTRIBUTING.md) para el flujo de contribución.

## Licencia

Este repositorio se distribuye bajo la licencia incluida en [`LICENSE`](LICENSE).
