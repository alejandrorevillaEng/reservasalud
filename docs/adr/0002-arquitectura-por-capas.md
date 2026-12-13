# ADR-0002: Separar dominio, aplicación, adaptadores y API

- **Estado:** Aceptada
- **Fecha:** 2026-12-13

## Contexto

La implementación heredada mezcla reglas de negocio, persistencia, SMTP y HTTP en
un único servicio. Esto dificulta probar reglas sin infraestructura.

## Decisión

Organizar el código en cuatro capas: `dominio`, `aplicacion`, `adaptadores` y
`api`. El dominio no importará frameworks ni infraestructura. Las dependencias
externas se conectarán mediante puertos y adaptadores, y `import-linter`
comprobará los límites.

## Consecuencias

El dominio y los casos de uso podrán probarse rápidamente. Habrá más módulos y
constructores explícitos, pero los límites serán visibles y verificables.
