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

- Prueba de fuego de G3: PR inocuo para comprobar que la fusión sin aprobación
  se rechaza.
