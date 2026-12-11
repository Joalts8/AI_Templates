# AI_Templates

Plantillas para crear proyectos con **SDD** (Spec-Driven Development) u **ODD** (Organic-Driven Development), más un generador en Rust que compone la plantilla automáticamente.

## Estructura del repositorio

```text
AI_Templates/
├── Templates/
│   ├── README.md      ← qué carpetas tendrá el proyecto generado y uso manual
│   ├── global/        ← archivos comunes a SDD y ODD
│   ├── SDD/           ← solo lo específico de SDD
│   ├── ODD/           ← solo lo específico de ODD
│   └── docs/          ← documentación del repo (no se copia): sdd.md, odd.md, github.md
└── app/               ← generador en Rust (en desarrollo)
```

`Templates/global/` contiene `.github/`, `.env.example`, el `README.md` base y los documentos de comunidad, además de las skills y agentes que comparten ambos modos.

## Uso previsto de la app

```bash
cd app
cargo run -- new mi-proyecto --mode odd
cargo run -- new mi-proyecto --mode sdd
```

La app copiará `Templates/global/` + el modo elegido, creará las carpetas vacías y sustituirá `{{project_name}}`. El proyecto resultante queda autocontenido.

## Uso manual

Si no quieres usar la app:

1. Copia `Templates/global/` en la raíz del proyecto.
2. Copia encima `Templates/SDD/` u `Templates/ODD/`.
3. Crea las carpetas vacías del modo.
4. Sustituye `{{project_name}}` y completa los `<...>`.
5. Añade tu `LICENSE` y tu `.gitignore`.

El detalle de cada modo, el árbol generado y los comandos están en [`Templates/README.md`](Templates/README.md).

## Notas

- El `.github/` de las plantillas está en `Templates/global/`, por lo que **no se activa en este repositorio**. Si se quiere CI para la app Rust, hay que añadir un `.github/` propio en la raíz.
- `Templates/docs/github.md` es la guía de CI/CD y mantenimiento de `.github/`; no se copia al proyecto.
- Las plantillas **no incluyen** `LICENSE` ni `.gitignore`: los añade cada proyecto según su licencia y su stack.
- La documentación no depende de ningún editor concreto.

## Licencia

Este repositorio se distribuye bajo la licencia incluida en [`LICENSE`](LICENSE).
