# ADR-0001: Fijar el comportamiento heredado antes de refactorizar

- **Estado:** Aceptada
- **Fecha:** 2026-12-13

## Contexto

`servicio_citas.py` mezcla reglas de negocio, persistencia, SMTP y HTTP. El equipo
necesita separarlo sin cambiar el comportamiento observable de la API.

## Decisión

Ampliar `tests/caracterizacion/` con pruebas de la API, usando PostgreSQL y Mailpit
de prueba, antes de mover código. Se mantienen durante toda la refactorización.

## Consecuencias

La refactorización tendrá una red de seguridad reproducible. Estas pruebas
requieren los servicios locales del laboratorio y no sustituyen a las unitarias.
