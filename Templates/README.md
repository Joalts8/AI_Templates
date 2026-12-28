# Plantillas de proyecto

Este directorio contiene las plantillas que usa la app Rust y que también se pueden copiar a mano. Hay dos modos: **SDD** (spec → plan → tareas → código) y **ODD** (carriles Verde, Amarillo y Rojo).

Cada modo se describe en su propio documento: [`docs/sdd.md`](docs/sdd.md) y [`docs/odd.md`](docs/odd.md). Este README reúne lo que comparten los dos.

## Carpetas

| Carpeta | Contenido | ¿Se copia? |
| :--- | :--- | :--- |
| `global/` | Archivos comunes a los dos modos: `.github/`, `.env.example`, `README.md` base y documentos de comunidad. También las skills y agentes compartidos. | Siempre |
| `SDD/` | Solo lo específico de SDD: `AGENTS.md` y las skills exclusivas (`sdd`, `sdd-change`, `sdd-decisions-review`, `sdd-rev`, `sdd-status`). | Solo en modo SDD |
| `ODD/` | Solo lo específico de ODD: `AGENTS.md`, `hooks.json`, hooks y skills `odd-*`. | Solo en modo ODD |
| `docs/` | Documentación del repositorio de plantillas: `sdd.md`, `odd.md` y `github.md`. | Nunca |

## Regla de composición

```text
proyecto = global/ + (SDD/ | ODD/) + carpetas vacías del modo
```

No hay mezcla de archivos: si una ruta aparece en dos sitios, es un error de plantilla. El proyecto generado es autocontenido; no necesita este repositorio.

## Contenido común (`global/`)

- **`.github/`**: plantillas de PR e issues, `dependabot.yml` y los workflows `issue-triage.yml` y `security.yml`. La plantilla de PR y los issues son neutras: sirven para SDD y ODD.
- **Documentos de comunidad**: `CONTRIBUTING.md`, `CODE_OF_CONDUCT.md` y `SECURITY.md`.
- **`.env.example`**: variables de entorno de ejemplo. El `.env` real nunca se sube.
- **`README.md` base**: plantilla del README del proyecto con `{{project_name}}`.
- **`.agents/agents/`**: `reviewer` y `writer` (comunes a SDD y ODD, incluido el Carril Rojo indivisible).
- **`.agents/skills/`**: skills compartidas que ambos modos pueden usar: `adr`, `constitution`, `sdd-clarify`, `sdd-spec`, `sdd-plan`, `sdd-task`, `sdd-implement` y `sdd-validate`.

La carpeta `docs/` del repositorio de plantillas **no se copia**. En particular, `docs/github.md` es la guía de CI/CD y mantenimiento de `.github/`, y no viaja al proyecto generado.

## Proyecto generado con SDD

```text
<proyecto>/
├── .agents/
│   ├── agents/          ← reviewer, writer
│   └── skills/          ← skills compartidas + sdd, sdd-change, sdd-decisions-review, sdd-rev, sdd-status
├── .github/             ← issues, PR, dependabot y workflows
├── constitution/        ← vacía; se rellena con la skill constitution
├── docs/
│   └── ADR/             ← vacía; un archivo por decisión de arquitectura
├── features/            ← vacía; una carpeta por feature
├── src/                 ← vacía; código fuente
├── .env.example
├── AGENTS.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── README.md
└── SECURITY.md
```

`docs/approved-decisions.md` y `docs/NNN-nombre-feature/` se crean al trabajar, no al generar el proyecto.

## Proyecto generado con ODD

```text
<proyecto>/
├── .agents/
│   ├── agents/          ← reviewer, writer
│   ├── hooks.json       ← registro de hooks de Antigravity
│   ├── hooks/           ← sync_roadmap.py, check_open_features.py, check_odd_placeholders.py
│   └── skills/          ← odd, odd-* + skills compartidas de SDD
├── .github/             ← issues, PR, dependabot y workflows
├── constitution/        ← vacía; se rellena con la skill constitution
├── docs/
│   ├── ADR/             ← vacía; solo decisiones críticas del carril Rojo
│   └── fast/            ← vacía; bitácora del carril Verde
├── features/            ← vacía; una carpeta por feature con su feature.md
├── src/                 ← vacía; código fuente
├── .env.example
├── AGENTS.md
├── CODE_OF_CONDUCT.md
├── CONTRIBUTING.md
├── README.md
└── SECURITY.md
```

`docs/approved-decisions.md`, `docs/NNN-nombre/` y los archivos de `docs/fast/` se crean al trabajar.

## Uso manual

1. Copia el contenido de `global/` en la raíz del proyecto, incluidas las carpetas ocultas `.github/` y `.agents/`.
2. Copia encima el contenido de `SDD/` u `ODD/`.
3. Crea las carpetas vacías del modo:
   - SDD: `constitution/`, `docs/ADR/`, `features/`, `src/`.
   - ODD: `constitution/`, `docs/ADR/`, `docs/fast/`, `features/`, `src/`.
4. Sustituye `{{project_name}}` en `README.md`.
5. Completa los `<...>` de `README.md` y `AGENTS.md`, añade tu `LICENSE` y tu `.gitignore`, y ejecuta `git init`.

Ejemplo en PowerShell:

```powershell
$destino = "C:\ruta\a\mi-proyecto"
New-Item -ItemType Directory -Force $destino | Out-Null
Get-ChildItem -Path Templates\global -Force | Copy-Item -Destination $destino -Recurse -Force
Get-ChildItem -Path Templates\ODD -Force | Copy-Item -Destination $destino -Recurse -Force
New-Item -ItemType Directory -Force "$destino\constitution","$destino\docs\ADR","$destino\docs\fast","$destino\features","$destino\src" | Out-Null
```

Ejemplo en Bash:

```bash
destino=~/mi-proyecto
mkdir -p "$destino"
cp -r Templates/global/. "$destino/"
cp -r Templates/ODD/. "$destino/"
mkdir -p "$destino"/{constitution,docs/ADR,docs/fast,features,src}
```

## Placeholders

- `{{project_name}}`: nombre visible del proyecto. Lo sustituye la app; en manual, hazlo tú.
- Los `<...>` de `AGENTS.md`, `README.md` y `config.yml` son campos para completar a mano o por el agente. La app no los toca.

## Invocación de skills según el CLI

- **OpenCode:** antepone `@` (ej. `@constitution`, `@odd-feature`, `@adr`).
- **Claude Code / Antigravity CLI / Cursor:** usa `/` (ej. `/constitution`, `/odd-feature`, `/adr`).
- **Lenguaje natural:** pídelo por su nombre (*"ejecuta la skill sdd-plan"*, *"crea un ADR con la skill adr"*).
- Si tu CLI solo carga una skill por turno, invoca tú la subskill o pídele al agente que lea su `SKILL.md`.

## Subagentes, hooks y portabilidad entre CLIs

Los subagentes de `.agents/agents/` (`reviewer` y `writer`, comunes a SDD y ODD) están escritos para **Antigravity** y usan su esquema oficial (`model: pro|flash_lite`, `subagent: true`, `tools: [read_file, write_file, edit_file]`). Claude Code, Cursor, Codex u OpenCode no interpretan esos campos: tradúcelos a su modelo y permisos equivalentes (en OpenCode, por ejemplo, `model: <proveedor>/<modelo>` y reglas `tools`/`permissions`).

La idea de fondo se mantiene en cualquier CLI:

- El auditor (`reviewer`) usa un modelo de mayor razonamiento (`pro`) y es de solo lectura.
- El redactor (`writer`) usa un modelo rápido y barato (`flash_lite`), con permiso de lectura y escritura.
- Si el CLI no soporta subagentes, cambia el modelo del worker para esas tareas.

### Hooks de ODD

- En **Antigravity**, `.agents/hooks.json` activa automáticamente `check_open_features.py` (`SessionStart`) y `sync_roadmap.py` + `check_odd_placeholders.py` (`PostToolUse` en `write_file|edit_file`).
- Los scripts de `.agents/hooks/` funcionan también en modo manual por CLI (`python .agents/hooks/<script>.py`), así que en otros CLIs basta con adaptar `hooks.json` a su formato de hooks o invocarlos directamente desde `AGENTS.md`/skills.

El resto no depende del CLI y se reutiliza tal cual: skills (`SKILL.md` + `assets/`), `AGENTS.md`, `constitution/`, `features/` y `docs/`.

## Constitución, decisiones y ADR

- `constitution/` y `docs/ADR/` se crean vacías al generar el proyecto.
- La constitución (`mission.md`, `tech-stack.md`, `roadmap.md`) se genera al arrancar con la skill `constitution`, desde `.agents/skills/constitution/assets/`.
- Los ADR se crean con la skill `adr`, desde `.agents/skills/adr/assets/ADR-NN.md`.
- La memoria global `docs/approved-decisions.md` se inicializa desde los assets de la skill de decisiones del modo (`sdd-decisions-review` u `odd-decisions-review`).

## Licencia y `.gitignore`

La plantilla no incluye ninguno de los dos. Al iniciar el proyecto real, crea un `.gitignore` según el lenguaje y las herramientas (`.env`, `node_modules/`, `target/`, `dist/`, `security-reports/`…) y añade la licencia que elijas.

## GitHub y CI/CD

El `.github/` de `global/` ya trae las plantillas de issues y PRs, `dependabot.yml` y los workflows de triaje y DevSecOps. Para el CI y el CD de tu stack, y para los ajustes manuales en GitHub (secretos, protección de ramas y opciones de seguridad), sigue [`docs/github.md`](docs/github.md). Ese documento no se copia al proyecto: úsalo como guía.

Resumen de lo manual en GitHub:

- **Dependabot:** cambia `package-ecosystem` (`maven` por defecto) al stack real (`cargo`, `npm`, `pip`, `gradle`, `gomod` o `docker`) y ajusta `directory` si el manifiesto no está en la raíz.
- **Secretos** (`Settings > Secrets and variables > Actions`): Docker Hub, Strix y VirusTotal son opcionales; `GITHUB_TOKEN` lo genera GitHub.
- **Ramas** (`Settings > Branches`): exige PR y checks en verde antes de fusionar en `main` (y `develop` si existe). Los checks mínimos son `Escaneo de Secretos y SAST Universal` y `SCA de Dependencias y Vulnerabilidades`.
- **Seguridad** (`Settings > Code security and analysis`): activa Dependabot alerts, Secret Scanning, Push Protection y los reportes privados de vulnerabilidades. El code scanning con SARIF es gratis en repos públicos; en privados requiere GitHub Advanced Security.

## Diferencias entre modos

| Aspecto | SDD | ODD |
| :--- | :--- | :--- |
| Documento de trabajo | `spec.md`, `plan.md`, `tasks.md` | `feature.md` unificado |
| Documentación por cambio | Siempre | Carril Verde: `docs/fast/`; Amarillo: `feature.md`; Rojo: ADR |
| Skills propias | `sdd`, `sdd-change`, `sdd-decisions-review`, `sdd-rev`, `sdd-status` | `odd`, `odd-*` |
| Validación | `sdd-validate` | `odd-validate` |
| Decisiones | `sdd-decisions-review` | `odd-decisions-review` |
| Uso de SDD | Flujo completo | Solo carril Rojo indivisible |
