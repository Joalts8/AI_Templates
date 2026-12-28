# Plantilla SDD con agentes

> Plantilla para documentar cualquier proyecto con desarrollo dirigido por especificación (SDD): primero se escribe la spec, luego el plan, luego las tareas, y solo entonces se toca el código.
>
> El proyecto se compone de `Templates/global/` + `Templates/SDD/`. Lo común a ambos modos (composición, skills compartidas, subagentes, GitHub, placeholders) está en [`Templates/README.md`](../README.md).

---

## Flujo para una feature nueva

1. Crear `features/NNN-nombre-feature/` con el siguiente número libre (`001`, `002`, …).
2. Escribir `spec.md`: qué hace, por qué y criterios de aceptación medibles en notación EARS.
3. Escribir `plan.md`: enfoque técnico y decisiones, respetando `constitution/tech-stack.md` y consultando `docs/approved-decisions.md`.
4. Desglosar en `tasks.md` y marcar el progreso.
5. Implementar y validar mediante TDD (unitarios y persistencia con BD levantada; APIs externas no disponibles marcadas como "No comprobado").
6. Actualizar `constitution/roadmap.md` (mover la feature a "Hecho" tras emitir `qa-note.md`).

> La constitución manda: si una feature choca con `mission.md` o `tech-stack.md`, se replantea la feature, no la constitución.

---

## Artefactos de una feature

```text
features/NNN-nombre-feature/
├── spec.md                 ← qué y por qué, con criterios EARS
├── plan.md                 ← enfoque técnico y decisiones
└── tasks.md                ← tareas atómicas y progreso

docs/NNN-nombre-feature/
├── decisions.md            ← decisiones tomadas durante el plan
├── NN-task.md              ← notas de implementación por tarea
└── qa-note.md              ← resultado de la validación
```

`docs/approved-decisions.md` es la memoria global de decisiones y se consulta antes de planificar.

---

## Skills SDD

| Skill | Origen | Para qué |
| :--- | :--- | :--- |
| `sdd` | Exclusiva | Orquestador: enruta una petición al flujo SDD y sus puertas. |
| `sdd-change` | Exclusiva | Modifica una feature ya existente de forma controlada. |
| `sdd-rev` | Exclusiva | Revisa el estado y la calidad de una feature en curso. |
| `sdd-status` | Exclusiva | Muestra el estado de las features y del roadmap. |
| `sdd-decisions-review` | Exclusiva | Consolida decisiones en `docs/approved-decisions.md`. |
| `sdd-spec` | Compartida | Redacta `spec.md`. |
| `sdd-plan` | Compartida | Redacta `plan.md` y `decisions.md`. |
| `sdd-task` | Compartida | Desglosa el plan en `tasks.md`. |
| `sdd-implement` | Compartida | Implementa tareas con TDD. |
| `sdd-validate` | Compartida | Valida y emite `qa-note.md`. |
| `constitution` | Compartida | Inicializa `constitution/`. |
| `sdd-clarify` | Compartida | Resuelve dudas y propaga cambios sobre una feature abierta. |
| `adr` | Compartida | Registra decisiones arquitectónicas en `docs/ADR/`. |

---

## Subagentes (comunes con ODD)

- **`reviewer`**: auditor de solo lectura (`model: pro`). Revisa `plan.md` y las propuestas de diseño contra la constitución y `docs/approved-decisions.md`.
- **`writer`**: redactor de bajo consumo (`model: flash_lite`). Redacta `qa-note.md`, `repair.md` y notas de validación.

> Ambos están escritos para **Antigravity** (`model`, `subagent: true`, `tools: [...]`). Si usas otro CLI, traduce esos campos a su modelo y permisos equivalentes; si no soporta subagentes, cambia el modelo del worker. Ver [`Templates/README.md`](../README.md#subagentes-hooks-y-portabilidad-entre-clis).
