# AGENTS.md — <proyecto>

<Qué es, en 2-3 frases. Arquitectura, tecnologías..>

## Estructura del proyecto
- `[carpeta]/` — [qué contiene]
- `[carpeta]/` — [qué contiene]
- `[carpeta]/` — [qué contiene]

## Comandos 
Opcional si hay tech-Stack junto a alguna cosa mas de ese archivo.
- Ejecutar: `<comando>`
- Tests: `<comando>`
- Lint/formato: `<comando>`

## Estilo y convenciones
<Versión del lenguaje, convenciones de nombres y código, idioma del código y mensajes de commit.>
- Código y nombres: <Clases en PascalCase, métodos/variables en camelCase, constantes en UPPER_CASE.>
- **Mensajes de commit:** <Obligatorio seguir el estándar de **Conventional Commits** con el **mensaje en español** (ejemplos: `feat: carpeta creada`, `fix: corrección de validación de token`, `test: pruebas unitarias de filtro de seguridad`, `docs: actualización de especificación`).>
- **Documentación de código:** <Comentar obligatoriamente con formato estándar estilo **Javadoc** / **Doxygen** (o **TSDoc** / **JSDoc** en TypeScript/JavaScript) para clases, interfaces, servicios, funciones y métodos clave (`@param`, `@return`, `@throws`). En clases o estructuras donde se utilicen anotaciones o decoradores (como Lombok con `@Data`, decoradores de TypeScript, etc.), **prevalecen las anotaciones frente al código boilerplate hecho a mano**; se documentará la clase a nivel global y sus campos clave, sin requerir documentar en getters/setters/constructores autogenerados por anotaciones.>

## Flujo de trabajo
- <Antes de una tarea no trivial, propón un plan y espera mi OK.>
- **Memoria de decisiones y Fábrica Autónoma:** Antes de proponer o consultar decisiones técnicas, revisa obligatoriamente `docs/approved-decisions.md` (catálogo global, inicializable desde `.agents/skills/sdd-decisions-review/assets/approved-decisions.md` si aún no existe) y secundariamente `docs/NNN-nombre-feature/decisions.md` de features no consolidadas. Si existe una decisión previa aplicable, adóptala de forma 100% autónoma sin detenerte a preguntar y sin registrarla de nuevo en `decisions.md`. Solo las **nuevas decisiones inéditas** se registran en `docs/NNN-nombre-feature/decisions.md`.
- **Desarrollo guiado por pruebas (TDD):** Toda tarea de implementación debe seguir estrictamente la metodología **Test-Driven Development (TDD)** aplicando el ciclo Red-Green-Refactor (escribir primero el test que falla antes de tocar código de producción).
- **Architectural Decision Records (ADRs):** Siempre que se deba tomar una decisión técnica o de diseño de arquitectura significativa (elección de librerías, cambios en el modelo de persistencia o seguridad, patrones de comunicación, etc.), es obligatorio documentarla creando un nuevo ADR en `docs/ADR/` usando la skill `adr` (que utiliza la plantilla en `.agents/skills/adr/assets/ADR-NN.md`).

## Al terminar cualquier tarea
- <Verificación obligatoria, p. ej. ejecutar los tests.>
- Verificar que los tests unitarios y de integración pasen. En validaciones con la fábrica autónoma, las bases de datos locales deben estar levantadas obligatoriamente para ejecutar los tests de persistencia. Únicamente si un test depende de una API externa de terceros no simulada y no puede conectarse, se marcará limpiamente como "No comprobado" para su revisión manual en el `qa-note.md` sin penalizar en falso la ejecución local.

## Subagentes
- Los subagentes de `.agents/agents/` (`reviewer` y `writer`) son comunes a SDD y ODD y están escritos para **Antigravity** (`model`, `subagent: true`, `tools: [...]`). Si usas otro CLI (Claude Code, Cursor, Codex, OpenCode…), traduce esos campos a su modelo y permisos equivalentes.
- `reviewer` → modelo de mayor razonamiento (`pro`) y solo lectura; `writer` → modelo rápido/barato (`flash_lite`) con permiso de lectura y escritura. Si el CLI no soporta subagentes, cambia el modelo del worker para esas tareas.

## Creación de Pull Requests e Issues
- **Pull Requests:** Al preparar o crear un PR (con `gh pr create` o como propuesta), lee obligatoriamente `.github/pull_request_template.md` y completa todas sus secciones (descripción, tipo de cambio, issue relacionado, cambios detallados y checklist). Sustituye todos los campos `<...>` y no dejes secciones vacías.
- **Issues:** Al proponer o abrir un issue, revisa `.github/ISSUE_TEMPLATE/` (`bug_report.md` o `feature_request.md`) y utiliza el formato correspondiente, incluyendo el prefijo en el título (`[Bug]: ` o `[Feature]: `) y completando todos los apartados requeridos.

## Documentación
- Referencias a más reglas, contexto, documentación y especificaciones.

## Modo de Ejecución y Sincronización
- **Modo (`gated` vs `auto`):** Por defecto todas las skills operan en `gated` (pausas de revisión humana). Si el prompt indica `modo: auto` (fábrica), no esperan confirmación humana y continúan de forma autónoma (o marcan bloqueo si falta una decisión crítica).
- **Roadmap:** Si existe `.agents/hooks/sync_roadmap.py` (p. ej. al usar SDD desde ODD), ejecútalo con `python .agents/hooks/sync_roadmap.py` en cada cambio de fase para ahorrar cuota; si no existe, actualiza `constitution/roadmap.md` manualmente.
- **Commits:** Conventional Commits en español, salvo que el proyecto especifique otro formato. Un commit por tarea completada y uno de cierre de feature.
