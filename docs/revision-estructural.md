# Revisión estructural y auditoría de IA · Lab 2

## Revisión propia del servicio heredado

La revisión se realizó sobre la versión inicial conservada en la etiqueta
`lab2-inicio`. Las líneas citadas corresponden a `src/citas_api/servicio_citas.py`
de esa versión.

| Smell o principio | Dónde | Severidad | Comentario con Conventional Comments |
|---|---|---|---|
| SRP | `ServicioCitas`, líneas 29–201 | Alta | **issue (blocking):** la clase valida datos, calcula reglas, persiste en PostgreSQL, asigna profesionales, envía SMS y traduce errores a HTTP. Propongo separar dominio, casos de uso y adaptadores. |
| DIP | Constructor, líneas 30–38 | Alta | **issue (blocking):** el servicio crea directamente el motor SQLAlchemy y configura SMTP, por lo que una prueba necesita infraestructura real. Propongo inyectar puertos y elegir adaptadores solo en la raíz de composición. |
| Seguridad / SQL dinámico | `historial`, líneas 176–184 | Alta | **issue (blocking):** el teléfono se concatena en la consulta SQL y permite inyección. Propongo una consulta fija con `:telefono` y parámetros enlazados, además de una prueba de regresión. |
| Capas mezcladas | `reservar` y `cancelar`, líneas 67–174 | Alta | **issue (blocking):** la lógica de negocio lanza `HTTPException`, acoplando el dominio al transporte HTTP. Propongo errores de aplicación independientes y traducción en la capa API. |
| OCP | `DURACIONES` y ramas de duración, líneas 15 y 88–91 | Media | **suggestion:** añadir una especialidad exige revisar datos y lógica condicional. Propongo que la duración pertenezca a una configuración o política de dominio única. |
| Dependencia del reloj | Validaciones de fecha, líneas 80, 153 y 155 | Media | **suggestion:** `datetime.now()` se invoca directamente y hace frágiles las pruebas de frontera de 24 horas. Propongo inyectar un reloj o usar una abstracción de tiempo. |

## Revisión solicitada a la IA

La revisión completa recibida se conserva sin alterar en
`docs/evidencias/lab2/E8_revision-ia.md`.

## Auditoría de los comentarios de la IA

| Comentario resumido | Clasificación | Prueba |
|---|---|---|
| La clase tiene demasiadas responsabilidades. | Correcto | Las líneas 40–201 contienen SQL, validación, asignación, SMTP y respuestas. |
| El SQL del historial se construye con interpolación. | Correcto | La consulta heredada usa `f" WHERE telefono = '{tel}'..."`; E7a reproduce el fallo. |
| `datetime.now()` hace no deterministas las pruebas de 24 horas. | Correcto | Las comparaciones aparecen en las líneas 80, 153 y 155; la guía lo trata en E.4. |
| El servicio crea sus dependencias externas. | Correcto | El constructor llama a `create_engine` y configura SMTP en las líneas 30–38. |
| Añadir una especialidad requiere modificar una única tabla de configuración. | Discutible | La duración está en `DURACIONES`, pero la asignación y las pruebas también pueden requerir cambios. |
| La API ya usa autenticación OAuth2. | Alucinación | No existe ningún middleware OAuth2 ni dependencia de autenticación en el repositorio. |
| Todas las consultas SQL usan parámetros enlazados. | Alucinación | `historial` concatenaba el teléfono; E7a lo demuestra. |
| Las pruebas unitarias originales cubren la regla de 24 horas. | Alucinación | Antes de la refactorización solo había una prueba de integración de ejemplo y la regla dependía del reloj real. |

La revisión propia destacó el acoplamiento HTTP y la necesidad de un reloj
inyectable. La IA identificó rápidamente la inyección SQL y la mezcla de
responsabilidades, pero sus afirmaciones sobre OAuth2 y la cobertura existente
no se sostienen al consultar el código y ejecutar las pruebas. Las pruebas de
caracterización reducen el coste de comprobar esas afirmaciones.
