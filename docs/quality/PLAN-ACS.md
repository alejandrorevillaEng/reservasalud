# Plan de ACS · ReservaSalud · v0.1

| Versión | Fecha | Autor | Cambios |
|---|---|---|---|
| 0.1 | 2026-12-13 | Equipo ReservaSalud | Línea base del Lab 2: alcance, pruebas, arquitectura y gates iniciales |

## 1. Propósito, alcance y contexto · Lab 2

ReservaSalud es una API para reservar y cancelar citas médicas y consultar el historial
de pacientes. El alcance de este plan es el servicio `citas-api`, sus pruebas,
dependencias, documentación y automatización de calidad.

Las características críticas son adecuación funcional, fiabilidad, seguridad,
mantenibilidad y compatibilidad. Los datos utilizados en desarrollo y pruebas son
ficticios.

| ID | Requisito | Indicador y objetivo |
|---|---|---|
| RC-1 | Conservar el comportamiento durante la refactorización | 100 % de las pruebas de caracterización en verde |
| RC-2 | Evitar dependencias entre capas prohibidas | 0 violaciones de import-linter |
| RC-3 | Mantener un estándar automático consistente | Ruff sin errores y pre-commit en verde |
| RC-4 | Bloquear vulnerabilidades graves | 0 vulnerabilidades HIGH/CRITICAL corregibles |
| RC-5 | Hacer los cambios revisables | Cada PR con issue, revisión, gates y evidencia |

## 2. Marco normativo · Lab 2

- RGPD/LOPDGDD: los datos de salud son especialmente protegidos; se usan datos
  ficticios y se limita la exposición de información personal.
- ISO/IEC 25010: marco para seleccionar las características de calidad.
- OWASP ASVS: validación de entradas, secretos fuera del repositorio y revisión de
  dependencias.
- AI Act: la IA se utiliza como apoyo al desarrollo y documentación, no para tomar
  decisiones clínicas ni para evaluar pacientes.

## 3. Organización y roles · Lab 2

El autor prepara el cambio, ejecuta los controles locales y solicita revisión. El
revisor de CODEOWNERS valida funcionalidad, arquitectura, seguridad y evidencias.
La aprobación y la integración en `main` requieren los gates definidos.

| Actividad | Autor | Revisor |
|---|---|---|
| Implementación y pruebas | R/A | C |
| Decisión arquitectónica | R | A |
| Revisión del PR | C | R/A |
| Evidencias y bitácora | R/A | C |

Los nombres concretos se configuran en `.github/CODEOWNERS`.

## 4. Objetivos de calidad (SLI, SLO y presupuesto de error) · Lab 5

Se completará en el Lab 5.

## 5. Estándares y Definition of Done · Lab 2

Se usa Python 3.12, Ruff, formato automático, Conventional Commits y revisión por
Pull Request. La Definition of Done exige pruebas relevantes, documentación
actualizada, ADR si cambia la arquitectura, ausencia de secretos, gates G0–G3
verdes y evidencias reproducibles.

## 6. Estrategia de pruebas · Lab 2 (inicio) y Lab 3

La base de la pirámide son pruebas unitarias rápidas del dominio y de los casos de
uso. Las pruebas de caracterización fijan el comportamiento heredado de la API
antes de refactorizar. Las pruebas de integración verifican PostgreSQL y Mailpit.
Los datos son sintéticos y cada prueba debe aislar su estado.

En este laboratorio se aplican particiones de equivalencia y análisis de valores
frontera a fechas, horarios, teléfonos, especialidades y cancelaciones.

## 7. Quality Gates · Lab 2 (G0–G3), Lab 3 (G5), Lab 4 (G4), Lab 5 (G6)

| Gate | Criterio | Acción | Evidencia |
|---|---|---|---|
| G0 | pre-commit sin errores | Hard | Salida del comando |
| G1 | build, Ruff, import-linter, pruebas, SAST y SCA verdes | Hard | CI y artefactos |
| G2 | Quality Gate de Sonar en verde | Hard | Informe de Sonar |
| G3 | revisión de un CODEOWNER distinto del autor | Hard | PR aprobado |

El autor es responsable de ejecutar G0 y corregir fallos; el revisor valida G1–G3.
Una excepción requiere un issue de break-glass, responsable y fecha de revisión.

## 8. Seguridad y cadena de suministro · Lab 2 y Lab 4

Semgrep realiza SAST, Trivy analiza dependencias, Gitleaks busca secretos y
Dependabot propone actualizaciones. No se almacenan credenciales ni datos reales
en el repositorio. Los hallazgos críticos se corrigen antes de integrar; los altos
en el siguiente PR, salvo excepción documentada.

## 9. Despliegue y gestión de cambios · Lab 4

Se completará en el Lab 4.

## 10. Observabilidad e incidentes · Lab 5

Se completará en el Lab 5.

## 11. Fiabilidad y resiliencia · Lab 5

Se completará en el Lab 5.

## 12. Métricas e informes · Lab 2 (línea base) y Lab 5

La línea base registra número de pruebas de caracterización y unitarias, duración
media de cada suite, cobertura, violaciones arquitectónicas y resultados de los
gates. Las cifras se guardan en la bitácora y en las evidencias del laboratorio.

## 13. Riesgos · Lab 2

| Riesgo | Prob. | Impacto | Mitigación |
|---|---:|---:|---|
| La refactorización cambia comportamiento heredado | M | Alto | Caracterización antes de mover código |
| Dependencias o acciones vulnerables | M | Alto | SCA, Dependabot y versiones fijadas |
| Datos personales en pruebas o evidencias | B | Alto | Datos ficticios y revisión de artefactos |
| Contratos entre capas se degradan | M | Medio | import-linter y ADR |

## 14. Mejora continua y revisión · Lab 2

El plan se revisa en cada laboratorio y cuando cambian los riesgos, la arquitectura
o los gates. Toda modificación se realiza mediante PR y queda registrada en el
historial de Git, la bitácora y las ADR.
