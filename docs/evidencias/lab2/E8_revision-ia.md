Herramienta: OpenCode · Fecha: 2026-12-13 · Revisión realizada en chat

# Revisión de código de `servicio_citas.py`

## Hallazgos

1. **SRP — alta:** `ServicioCitas` valida entradas, persiste citas, asigna
   profesionales, envía mensajes y expone errores HTTP. Conviene separar esas
   responsabilidades en dominio, aplicación, adaptadores y API.
2. **DIP — alta:** el constructor crea el motor SQLAlchemy y usa SMTP
   directamente. Inyectar interfaces permitiría probar el caso de uso sin
   PostgreSQL ni Mailpit.
3. **Seguridad — alta:** `historial` concatena el teléfono en SQL. Debe usar
   una consulta fija con parámetros enlazados.
4. **Testabilidad — media:** varias reglas dependen directamente de
   `datetime.now()`, especialmente la cancelación con 24 horas. Conviene
   introducir un reloj sustituible.
5. **Capas — alta:** `HTTPException` aparece en la lógica del servicio. La capa
   de aplicación debería lanzar errores propios y la API traducirlos a HTTP.
6. **OCP — media:** la duración y las especialidades se mantienen mediante
   constantes y ramas. Una política de dominio o configuración única reduciría
   los puntos de cambio.
7. **Seguridad de transporte — media:** el adaptador SMTP debería documentar
   explícitamente las garantías de transporte que exige producción.
8. **Pruebas — media:** deben cubrir las particiones del horario, los efectos
   SMS, la asignación de profesionales y los límites de cancelación.

La revisión debe verificarse contra el código y las pruebas; ninguna propuesta
se integra automáticamente.
