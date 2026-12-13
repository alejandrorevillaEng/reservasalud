"""Reglas puras para reservar citas."""

from datetime import datetime, time, timedelta

from .errores import ErrorDeNegocio

DURACIONES = {"cardiologia": 45, "dermatologia": 30, "medicina_general": 30}


def validar_y_calcular_fin(datos: dict) -> tuple[str, datetime, datetime]:
    especialidad = datos.get("especialidad")
    if especialidad not in DURACIONES:
        raise ErrorDeNegocio("Especialidad desconocida")
    if not datos.get("paciente") or not datos.get("telefono"):
        raise ErrorDeNegocio("Faltan datos del paciente")

    telefono = datos["telefono"].replace(" ", "")
    if not telefono.lstrip("+").isdigit() or len(telefono.lstrip("+")) < 9:
        raise ErrorDeNegocio("Teléfono no válido")

    try:
        inicio = datetime.fromisoformat(datos.get("inicio", ""))
    except ValueError as exc:
        raise ErrorDeNegocio("Fecha no válida") from exc

    if inicio < datetime.now():
        raise ErrorDeNegocio("No se puede reservar en el pasado")
    if inicio.weekday() >= 5:
        raise ErrorDeNegocio("La consulta no abre en fin de semana")
    if inicio.minute % 15 != 0 or inicio.second != 0:
        raise ErrorDeNegocio("Las citas empiezan cada 15 minutos")
    if inicio.time() < time(8, 0) or inicio.time() > time(19, 30):
        raise ErrorDeNegocio("Fuera del horario de consulta")

    fin = inicio + timedelta(minutes=DURACIONES[especialidad])
    return telefono, inicio, fin
