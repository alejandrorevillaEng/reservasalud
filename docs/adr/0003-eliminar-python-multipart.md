# ADR-0003: Eliminar python-multipart sin uso

- **Estado:** Aceptada
- **Fecha:** 2026-12-13

## Contexto

`python-multipart==0.0.17` estaba fijada en el lockfile, pero la API no usa
`Form`, `UploadFile` ni ninguna funcionalidad multipart. Trivy la identifica con
vulnerabilidades altas, incluida CVE-2024-53981.

## Opciones

1. Actualizar la dependencia aunque no se use.
2. Aceptar el riesgo y documentarlo.
3. Eliminarla de `requirements.in` y regenerar el lockfile.

## Decisión

Se elige la opción 3: una dependencia sin uso solo añade superficie de ataque.
El lockfile ya no contiene `python-multipart==0.0.17` y los cuatro checks de CI
quedan en verde.

## Consecuencias

Se reduce la superficie de suministro y Trivy deja de bloquear el pipeline. Si se
implementan formularios multipart en el futuro, habrá que introducir una versión
corregida mediante un PR independiente.
