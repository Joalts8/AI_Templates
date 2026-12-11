# Plantillas de proyecto

Este directorio contiene las plantillas que usa la app Rust y que también se pueden copiar a mano. Hay dos modos: **SDD** (spec → plan → tareas → código) y **ODD** (carriles Verde, Amarillo y Rojo).

## Carpetas

| Carpeta | Contenido | ¿Se copia? |
| :--- | :--- | :--- |
| `global/` | Archivos comunes a los dos modos: `.github/`, `.env.example`, `README.md` base y documentos de comunidad. También las skills y agentes compartidos. | Siempre |
| `SDD/` | Solo lo específico de SDD: `AGENTS.md` y las skills exclusivas (`sdd`, `sdd-change`, `sdd-decisions-review`, `sdd-rev`, `sdd-status`). | Solo en modo SDD |
| `ODD/` | Solo lo específico de ODD: `AGENTS.md`, agentes, hooks y skills `odd-*`. | Solo en modo ODD |
| `docs/` | Documentación del repositorio de plantillas: `sdd.md`, `odd.md` y `github.md`. | Nunca |

## Regla de composición

```text
proyecto = global/ + (SDD/ | ODD/) + carpetas vacías del modo
```

No hay mezcla de archivos: si una ruta aparece en dos sitios, es un error de plantilla. El proyecto generado es autocontenido; no necesita este repositorio.

Las skills y agentes compartidos viven en `global/.agents/` porque ODD los reutiliza en el carril Rojo: `adr`, `sdd-constitution`, `sdd-clarify`, `sdd-spec`, `sdd-plan`, `sdd-task`, `sdd-implement`, `sdd-validate`, `sdd-plan-reviewer` y `sdd-qa-writer`.

## Proyecto generado con SDD

```text
<proyecto>/
├── .agents/
│   ├── agents/          ← sdd-plan-reviewer, sdd-qa-writer
│   └── skills/          ← skills compartidas + sdd, sdd-change, sdd-decisions-review, sdd-rev, sdd-status
├── .github/             ← issues, PR, dependabot y workflows
├── constitution/        ← vacía; se rellena con la skill sdd-constitution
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
│   ├── agents/          ← odd-writer, odd-reviewer + sdd-plan-reviewer, sdd-qa-writer
│   ├── hooks/           ← sync_roadmap.py, check_open_features.py, check_odd_placeholders.py
│   └── skills/          ← odd, odd-* + skills compartidas de SDD
├── .github/             ← issues, PR, dependabot y workflows
├── constitution/        ← vacía; se rellena con la skill sdd-constitution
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

## Qué no se copia

- `Templates/docs/`, incluida la guía de CI/CD `github.md`.
- `LICENSE` y `.gitignore`: no forman parte de las plantillas; los añade el proyecto según su licencia y su stack.
- Ningún `.keep`: las carpetas vacías las crea la app o, en manual, las creas tú.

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

## Diferencias entre modos

| Aspecto | SDD | ODD |
| :--- | :--- | :--- |
| Documento de trabajo | `spec.md`, `plan.md`, `tasks.md` | `feature.md` unificado |
| Documentación por cambio | Siempre | Carril Verde: `docs/fast/`; Amarillo: `feature.md`; Rojo: ADR |
| Skills propias | `sdd`, `sdd-change`, `sdd-decisions-review`, `sdd-rev`, `sdd-status` | `odd`, `odd-*` |
| Validación | `sdd-validate` | `odd-validate` |
| Decisiones | `sdd-decisions-review` | `odd-decisions-review` |
| Uso de SDD | Flujo completo | Solo carril Rojo indivisible |
