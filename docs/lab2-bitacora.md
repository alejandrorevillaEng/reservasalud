# Bitácora del Lab 2 · ReservaSalud

Una entrada por sesión: qué hice, qué medí, qué me bloqueó y cómo lo resolví.
Las cifras que pide la guía se copian aquí; el anexo de evidencias las referencia.

## Sesión 1 (Partes 0 a C)

- Se verificaron Python, Git, GitHub CLI y VS Code.
- Se confirmó el repositorio inicial `lab2-inicio` y se corrigió únicamente la
  detección local de permisos con `core.filemode=false`.
- Se activaron las plantillas de calidad en `.github/`, `.pre-commit-config.yaml`
  y `sonar-project.properties`.
- Se redactó el Plan de ACS v0.1 y tres ADR iniciales.
- Se configuró el código de estudiante E054 para el Lab 2.
- Se ampliaron las pruebas de caracterización hasta 14 funciones, con
  parametrización de particiones y fronteras.
- Se separaron las capas de dominio, aplicación, adaptadores y API, y se añadieron
  pruebas unitarias con dobles de infraestructura.
- Parte B: se levantaron PostgreSQL, Mailpit y la API. Una reserva de cardiología
  devolvió una cita de 45 minutos, el historial la mostró como activa y Mailpit
  recibió el SMS de confirmación.
- Reglas observadas en la API: especialidad desconocida (422), datos del paciente
  ausentes (422), teléfono no válido (422), fecha no válida o pasada (422),
  fin de semana (422), inicio no múltiplo de 15 minutos (422), fuera del horario
  (422), sin profesional libre (409), cita inexistente al cancelar (404), cita
  pasada o cancelación con menos de 24 horas (409).
- El mapa del flujo heredado tiene tres dependencias externas principales desde
  el servicio: PostgreSQL, SMTP/Mailpit y el reloj del sistema. La separación por
  puertos permite sustituir las dos primeras y controlar el tiempo en pruebas.
- Parte C, línea base disponible en SonarQube Cloud para `main`: 331 líneas,
  maintainability A, deuda técnica 0 minutos, ratio 0 %, 0 vulnerabilidades,
  0 hotspots y 0 % de duplicación.
- El historial del servicio heredado registra 11 cambios: 8 de Marta Ruiz, 2 de
  Óscar Lema y 1 de Alejandro Revilla Blanco. Ruff C901 sobre la versión inicial
  informó V(G) 13 para `reservar`, 5 para `cancelar`, 3 para `crear_tablas` y 2
  para `historial`: suma 23; el hotspot aproximado es 11 × 23 = 253.
  `main.py` registró 4 cambios y una suma V(G) aproximada de 5: 4 × 5 = 20.
- La consulta de historial de la versión heredada concatenaba el teléfono en SQL,
  una vulnerabilidad de confidencialidad de severidad alta con plazo de corrección
  de 7 días. La implementación actual usa parámetros enlazados; la prueba de
  regresión se conservará en la Parte E.

## Sesión 2 (Partes D a F)

- Plan de ACS v0.1 con alcance, marco normativo (ISO/IEC 25010), roles,
  requisitos de calidad medibles, estrategia de pruebas, gates y riesgos.
- Requisitos de calidad con umbral y evidencia: cobertura ≥ 90 % (medida 97 %
  local), 0 vulnerabilidades altas, V(G) ≤ 10 por función, 0 violaciones de
  arquitectura y revisión obligatoria de un CODEOWNER.
- Tres ADR: fijar el comportamiento heredado antes de refactorizar (0001),
  convertir la arquitectura en contratos ejecutables (0002) y eliminar
  `python-multipart` sin uso (0003).
- E4 confirmó en SonarQube Cloud la línea base de `main`: 331 líneas, 0 minutos
  de deuda, 0 % de ratio, 0 vulnerabilidades, 0 hotspots y 0 % de duplicación.
- E5 midió el riesgo del código heredado: hotspot de 253 en el servicio
  (11 cambios × V(G) 23) y de 20 en `main.py` (4 cambios × V(G) 5), con un bus
  factor de tres personas.
- E6 dejó la suite de caracterización en 26 pruebas verdes, que cubren las
  reglas de negocio y los códigos 404, 409 y 422 de la API.
- E7a reprodujo el fallo de inyección SQL en el historial antes de corregirlo y
  E7b lo confirmó en verde con la consulta parametrizada (PR #19). La
  vulnerabilidad era de confidencialidad y severidad alta.
- E8 recoge la revisión estructural propia y la auditoría de la revisión
  asistida: qué observaciones se aceptaron, cuáles se descartaron y por qué.
  La deliberación quedó como Entrada 3 en `docs/lab2-ia.md` (PR #22).
- Bloqueo: la primera versión de la prueba de inyección usaba la misma consulta
  vulnerable, así que pasaba sin demostrar nada. Se reescribió para afirmar el
  fallo en rojo y después la corrección en verde, con dos evidencias separadas.

## Sesión 3 (Partes G y H)

- Se ampliaron los dobles y las pruebas unitarias con disponibilidad agotada,
  cancelación inexistente y pasada, límites de 24 horas y traducción de errores
  de negocio a HTTP.
- La medición E10a registró 26 pruebas de caracterización con media de 4,280 s
  (164,6 ms/prueba) y 13 unitarias con media de 0,351 s (27,0 ms/prueba).
  La suite unitaria es aproximadamente 6,1 veces más rápida por prueba.
- Tras detener y eliminar los contenedores con `make parar`, E10b confirmó
  13 pruebas unitarias pasadas con la lista de contenedores vacía. El script de
  medición se ajustó para usar `.venv/bin/pytest` cuando no existe `pytest` en
  `PATH`.
- En la prueba de fuego E11a se añadieron temporalmente imports de `smtplib` y
  SQLAlchemy al dominio. import-linter terminó con código 1 y detectó las
  dependencias directas y transitivas desde aplicación. Tras retirar los imports,
  E11b confirmó los 3 contratos cumplidos. Esto demuestra que una dependencia
  prohibida en el dominio también puede romper el contrato de aplicación por
  propagación transitiva.
## Sesión 4 (Partes I y J)

- G0 con pre-commit: E12a muestra a Gitleaks bloqueando un token falso y E12b a
  import-linter rechazando un import prohibido (PR #28). El pipeline repite los
  mismos controles para que no dependan de la máquina del autor.
- SAST: se añadió la regla propia `sql-construida-con-cadenas` en
  `.semgrep/reservasalud.yml` (PR #30). En E14a, un PR desechable con
  `text(f"...")` puso en rojo `G1 · SAST` y el test de seguridad; se cerró sin
  fusionar.
- SCA: E13b registra los cuatro checks en verde (build, SAST, Trivy y Sonar).
  E13a reintrodujo `python-multipart==0.0.17` y Trivy bloqueó el PR con 4 CVE
  altas, entre ellas CVE-2024-53981; el PR desechable #33 se cerró sin fusionar.
- G3: el ruleset `main protegida` exige una aprobación de CODEOWNER distinta
  del autor, descarta revisiones obsoletas, exige aprobación del último push,
  hilos resueltos y los cuatro checks sobre la rama actualizada. E14b
  (`BLOCKED`) y E14c (`REVIEW_REQUIRED`) demuestran el rechazo sin aprobación
  en el PR desechable #32.
- E9 cierra la refactorización: `servicio_citas.py` ya no existe y las 26
  pruebas de caracterización siguen en verde, de modo que el comportamiento
  heredado se conserva.
- Parte J: Plan de ACS en v1.0.0 con métricas medidas (V(G) máxima 9, 39
  pruebas, 98,7 % de cobertura en Sonar, 3 contratos cumplidos, 0
  vulnerabilidades y 0 % de deuda). `pyproject.toml` y la aplicación quedan en
  1.0.0 y `scripts/verificar_lab2.sh` termina con 32 OK y 0 FALTA.
- Release `v1.0.0` publicada con el paquete `evidencias-lab2-E054.tar.gz` de 24
  archivos y su `.sha256`; E15 descarga ambos y comprueba que la suma coincide.
- Bloqueo: con el ruleset endurecido, cada push posterior a la aprobación
  invalida la revisión y hay que volver a solicitarla. Además, `gh pr checks`
  no informa de nada si el PR tiene conflictos con `main`.
- Bloqueo: una evidencia no puede contener la suma del paquete que la incluye,
  porque cambiaría la propia suma. E15 verifica la integridad contra el
  `.sha256` adjunto en lugar de repetir el valor.
