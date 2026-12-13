# ADR-0002: Convertir la arquitectura en contratos ejecutables

- **Estado:** Aceptada
- **Fecha:** 2026-12-13

## Contexto

La revisión manual no detecta de forma fiable una dependencia transitiva desde
el dominio o la aplicación hacia infraestructura. El dominio debe permanecer
independiente de FastAPI, SQLAlchemy, psycopg, SMTP y HTTP.

## Decisión

Se declaran tres contratos con import-linter: capas `api > adaptadores >
aplicacion > dominio`, dominio sin frameworks ni infraestructura y aplicación
limitada a puertos. Los contratos se ejecutan en pre-commit y en CI.

## Alternativas y consecuencias

Se descartó una revisión manual porque depende de la atención del revisor. Se
descartó escribir un analizador propio con `ast` porque duplicaría una herramienta
existente. Aceptamos que una excepción justificada podría requerir mantenimiento,
pero toda excepción deberá quedar en una ADR.
