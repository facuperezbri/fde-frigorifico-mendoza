# AGENTS.md

Guía para agentes de IA y colaboradores que trabajan en este repositorio.

## Commits

- Escribir los mensajes en **inglés**.
- Seguir [Conventional Commits](https://www.conventionalcommits.org/): `<type>(<scope>): <description>`.
- Usar el modo imperativo, en minúsculas y sin punto final (ej. `add`, no `added`).
- Tipos habituales: `feat`, `fix`, `docs`, `chore`, `refactor`, `test`.

Ejemplos:

```text
feat(engine): add pydantic input and output schemas
chore(setup): initialize uv project and gitignore
fix(validation): handle anthropic api errors and retry logic
docs(readme): add setup instructions and kpi benchmarks
```

## Gestión de dependencias

- Instalar y administrar paquetes **siempre con `uv`** (por ejemplo, `uv add <package>`). No usar `pip` directamente.

## Seguridad

- **Nunca** commitear `.env` ni ningún archivo con credenciales o claves de API.
- Documentar las variables necesarias en `.env.example`, sin valores reales.

## Convenciones de código

- Toda entrada, salida y configuración se **valida con Pydantic**.
- Todos los identificadores (clases, funciones, variables, enums, módulos) se escriben en **inglés**.
