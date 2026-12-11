---
name: odd-classify
description: Clasificador de Organic-Driven Development (ODD). Analiza una issue o petición de forma aislada y determina su carril (Verde, Amarillo o Rojo). Si es Rojo, indica si se divide en varias features Amarillas o si requiere SDD.
---

# Clasificador ODD (`/odd-classify`)

## Propósito
Determinar el carril adecuado para una issue, ticket o prompt sin necesidad de contexto previo de chat. Puede invocarse de forma aislada (manual o desde fábrica) o como primer paso de `/odd`.

## Entrada
- Descripción de la issue, ticket o prompt.
- **Pre-check de features abiertas (0 tokens):** ejecuta `python .agents/hooks/check_open_features.py` para obtener la lista de features con `Estado != Completada`. Si la issue amplía o modifica una de ellas, devuelve directamente **`CLARIFY <NNN-nombre>`** (`/odd-clarify <NNN-nombre>`).
- Si no hay relación con ninguna feature abierta y el repo es grande, delega la exploración inicial en el subagente nativo `research` (o explora tú directamente si el CLI no dispone de él) para estimar alcance e impacto sin llenar el contexto principal.

## Criterios de Clasificación

| Carril | Criterio | Siguiente paso |
| :--- | :--- | :--- |
| 🟢 **Verde** (`fast`) | < 50 líneas, bug / chore / ajuste puntual | Ejecutar `/odd-fast` |
| 🟡 **Amarillo** (`feature`) | 50–500 líneas, feature estándar | Ejecutar `/odd-feature` |
| 🔴 **Rojo** (`epic`) | > 500 líneas, breaking change o cambio troncálico | Evaluar divisibilidad (ver abajo) |

> Si hay duda entre dos carriles, **elige siempre el mayor**.

### Resolución del Carril Rojo
Cuando el resultado es 🔴 **Rojo**, debes indicar explícitamente una de estas dos salidas:
1. **Rojo divisible → Varias Amarillas:** La iniciativa se puede partir en N features independientes (cada una de 50–500 líneas). Lista las features Amarillas propuestas (y si hay decisión arquitectónica previa, indica `/adr`).
2. **Rojo indivisible → SDD:** No se puede trocear sin perder coherencia. Se deriva al flujo completo de las skills SDD de `.agents/skills/` (`sdd-spec` → `sdd-plan` → `sdd-task` → `sdd-implement` → `sdd-validate`).

## Salida Esperada
Devuelve un bloque claro y estructurado (para que pueda leerlo tanto un humano como una fábrica):
- **Carril:** `CLARIFY <NNN-nombre>` | `VERDE` | `AMARILLO` | `ROJO_DIVISIBLE` | `ROJO_SDD`
- **Justificación:** 1–2 líneas con el motivo técnico y archivos/componentes afectados.
- **Siguiente acción:** Skill(s) a invocar o lista de features Amarillas propuestas.
