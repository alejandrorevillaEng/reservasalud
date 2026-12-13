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

## Sesión 2 (Partes D a F)

## Sesión 3 (Partes G y H)

## Sesión 4 (Partes I y J)
