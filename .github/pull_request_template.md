## Descripción
<Añade una descripción concisa de los cambios introducidos y qué problema resuelven.>

## Tipo de cambio
_Selecciona las opciones que apliquen marcando con una `[x]`._
- [ ] Corrección de error (Bug fix)
- [ ] Nueva funcionalidad (Feature)
- [ ] Refactorización / Optimización
- [ ] Mejora de documentación
- [ ] Mantenimiento / Configuración (Chore / CI)

## Áreas afectadas
- [ ] `app/` (generador en Rust)
- [ ] `Templates/global/` (común a SDD y ODD)
- [ ] `Templates/SDD/` (exclusivo de SDD)
- [ ] `Templates/ODD/` (exclusivo de ODD)
- [ ] `Templates/docs/` o `README.md` / `CONTRIBUTING.md`
- [ ] `.github/` (workflows / plantillas)

## Issue relacionado
- Closes #<número-de-issue> (o N/A)

## ¿Contiene cambios incompatibles (Breaking Changes)?
- [ ] Sí (detallar impacto y migración en la descripción)
- [ ] No

## Cambios realizados
- <Detalle del cambio 1>
- <Detalle del cambio 2>

## Checklist de validación
- [ ] He probado los cambios localmente (si toca `app/` o plantillas embebidas).
- [ ] `cargo fmt --all -- --check`, `cargo clippy --all-targets --all-features -- -D warnings` y `cargo test --locked` pasan (si aplica).
- [ ] La documentación (`README.md`, `Templates/README.md`, `Templates/docs/`) se ha actualizado si aplica.
- [ ] Los mensajes de commit siguen Conventional Commits en español (`feat:`, `fix:`, `docs:`, `ci:`, etc.).
