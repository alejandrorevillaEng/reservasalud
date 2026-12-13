# ADR-0003: Automatizar los controles de calidad en cada cambio

- **Estado:** Aceptada
- **Fecha:** 2026-12-13

## Contexto

El proyecto necesita que estilo, pruebas, arquitectura y seguridad se comprueben
de forma consistente, no solo manualmente al final.

## Decisión

Usar pre-commit como G0 local y GitHub Actions para G1 y G2. CODEOWNERS y la
plantilla de PR forman G3. Las acciones externas se fijan por SHA y el workflow
usa permisos mínimos.

## Consecuencias

Los errores se detectan antes de integrar y las evidencias son reproducibles. La
configuración requiere mantenimiento periódico cuando cambian las herramientas.
