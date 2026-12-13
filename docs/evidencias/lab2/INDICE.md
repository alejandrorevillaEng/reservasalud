# Índice de evidencias · Lab 2 · E054

Las evidencias se guardan aquí con el identificador de estudiante `E054` y se
generan mediante `scripts/evidencia.sh`. Cada entrada incluye el comando
ejecutado, su salida y la fecha, sin secretos ni datos reales.

Enlace del repositorio: <https://github.com/alejandrorevillaEng/reservasalud>

| ID | Qué demuestra | Archivo | Commit | Enlace (PR, ejecución del pipeline o Release) |
|---|---|---|---|---|
| E1 | Versiones del equipo | [E1_20261213T173844Z.txt](E1_20261213T173844Z.txt) | `c0b35ba` | [PR #9](https://github.com/alejandrorevillaEng/reservasalud/pull/9) |
| E2 | Push directo a main rechazado por el ruleset (GH013) | [E2_20261213T173845Z.txt](E2_20261213T173845Z.txt) | `39f5347` | [PR #9](https://github.com/alejandrorevillaEng/reservasalud/pull/9) |
| E2b | Ruleset activo en el repositorio | [E2b_20261213T173848Z.txt](E2b_20261213T173848Z.txt) | `c0b35ba` | [Ruleset de main](https://github.com/alejandrorevillaEng/reservasalud/rules/29421784) |
| E3 | Reserva creada, historial y SMS en Mailpit | [E3_20261213T174334Z.txt](E3_20261213T174334Z.txt) | `03c0e46` | [PR #11](https://github.com/alejandrorevillaEng/reservasalud/pull/11) |
| E4 | Línea base de SonarQube Cloud en main | [E4_20261213T175125Z.txt](E4_20261213T175125Z.txt) | `1f99644` | [PR #13](https://github.com/alejandrorevillaEng/reservasalud/pull/13) |
| E5 | Hotspots y bus factor del historial; V(G) con Ruff | [E5_20261213T175126Z.txt](E5_20261213T175126Z.txt) | `1f99644` | [PR #13](https://github.com/alejandrorevillaEng/reservasalud/pull/13) |
| E6 | Suite de caracterización completa en verde | [E6_20261213T190322Z.txt](E6_20261213T190322Z.txt) | `eeb5244` | [PR #17](https://github.com/alejandrorevillaEng/reservasalud/pull/17) |
| E7a | Prueba de inyección SQL en rojo antes de corregir | [E7a_20261213T190250Z.txt](E7a_20261213T190250Z.txt) | `eeb5244` | [PR #19](https://github.com/alejandrorevillaEng/reservasalud/pull/19) |
| E7b | Prueba de inyección SQL en verde tras la consulta parametrizada | [E7b_20261213T190313Z.txt](E7b_20261213T190313Z.txt) | `eeb5244` | [PR #19](https://github.com/alejandrorevillaEng/reservasalud/pull/19) |
| E8 | Revisión propia y auditoría de la revisión de IA | [E8_revision-ia.md](E8_revision-ia.md) | `4cbf609` | [PR #22](https://github.com/alejandrorevillaEng/reservasalud/pull/22) |
| E9 | Refactorización por pasos y caracterización en verde sin el servicio heredado | [E9_20261213T211406Z.txt](E9_20261213T211406Z.txt) | `dd0a36a` | [PR #2](https://github.com/alejandrorevillaEng/reservasalud/pull/2) |
| E10a | Medición: cinco ejecuciones de cada suite | [E10a_20261213T192715Z.txt](E10a_20261213T192715Z.txt) | `4cbf609` | [PR #24](https://github.com/alejandrorevillaEng/reservasalud/pull/24) |
| E10b | Pruebas unitarias en verde con Docker parado | [E10b_20261213T192909Z.txt](E10b_20261213T192909Z.txt) | `4cbf609` | [PR #24](https://github.com/alejandrorevillaEng/reservasalud/pull/24) |
| E11a | Prueba de fuego: contratos de arquitectura rotos | [E11a_20261213T200511Z.txt](E11a_20261213T200511Z.txt) | `3eac6d0` | [PR #26](https://github.com/alejandrorevillaEng/reservasalud/pull/26) |
| E11b | Tres contratos de arquitectura cumplidos | [E11b_20261213T200520Z.txt](E11b_20261213T200520Z.txt) | `3eac6d0` | [PR #26](https://github.com/alejandrorevillaEng/reservasalud/pull/26) |
| E12a | G0: Gitleaks bloquea un secreto | [E12a_20261213T202053Z.txt](E12a_20261213T202053Z.txt) | `0b2bb4c` | [PR #28](https://github.com/alejandrorevillaEng/reservasalud/pull/28) |
| E12b | G0: import-linter bloquea un import prohibido | [E12b_20261213T202018Z.txt](E12b_20261213T202018Z.txt) | `0b2bb4c` | [PR #28](https://github.com/alejandrorevillaEng/reservasalud/pull/28) |
| E13a | G1 en rojo: Trivy bloquea la CVE de python-multipart | [E13a_20261213T213042Z.txt](E13a_20261213T213042Z.txt) | `16db668` | [Ejecución 49165613306](https://github.com/alejandrorevillaEng/reservasalud/actions/runs/49165613306) |
| E13b | G1 y G2 en verde: cuatro checks superados | [E13b_20261213T202926Z.txt](E13b_20261213T202926Z.txt) | `46ed655` | [Ejecución 49159919380](https://github.com/alejandrorevillaEng/reservasalud/actions/runs/49159919380) |
| E14a | G1: Semgrep bloquea SQL construido con cadenas | [E14a_20261213T210825Z.txt](E14a_20261213T210825Z.txt) | `8be3d10` | [Ejecución 49162825670](https://github.com/alejandrorevillaEng/reservasalud/actions/runs/49162825670) |
| E14b | G3: la fusión sin aprobación se rechaza | [E14b_20261213T211220Z.txt](E14b_20261213T211220Z.txt) | `ab1e855` | [PR #32](https://github.com/alejandrorevillaEng/reservasalud/pull/32) |
| E14c | G3: estado del PR sin aprobación (REVIEW_REQUIRED) | [E14c_20261213T211224Z.txt](E14c_20261213T211224Z.txt) | `ab1e855` | [PR #32](https://github.com/alejandrorevillaEng/reservasalud/pull/32) |
| E15 | Release v1.0.0 con notas y paquete de evidencias descargado y verificado | [E15_20261213T214626Z.txt](E15_20261213T214626Z.txt) | `6eb0848` | [Release v1.0.0](https://github.com/alejandrorevillaEng/reservasalud/releases/tag/v1.0.0) |
| E15 | Release v1.0.0 con notas y paquete de evidencias adjunto | [E15_20261213T214515Z.txt](E15_20261213T214515Z.txt) | `6eb0848` |  |
| E15 | Release v1.0.0 con notas y paquete de evidencias verificado | [E15_20261213T214626Z.txt](E15_20261213T214626Z.txt) | `6eb0848` |  |
