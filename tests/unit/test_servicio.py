from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.servicio import ServicioDeCitas
from citas_api.dominio.errores import ErrorDeNegocio
from tests.unit.dobles import NotificadorEspia, RepositorioEnMemoria


def datos_validos():
    inicio = datetime.now() + timedelta(days=3)
    while inicio.weekday() >= 5:
        inicio += timedelta(days=1)
    return {
        "paciente": "Paciente Unitario",
        "telefono": "+34600111222",
        "especialidad": "dermatologia",
        "inicio": inicio.replace(hour=10, minute=0, second=0, microsecond=0).isoformat(),
    }


def test_reservar_delega_en_repositorio_y_notifica():
    repositorio = RepositorioEnMemoria()
    notificador = NotificadorEspia()
    servicio = ServicioDeCitas(repositorio, notificador)

    resultado = servicio.reservar(datos_validos())

    assert resultado["id"] == 1
    assert len(notificador.confirmaciones) == 1


def test_reservar_rechaza_especialidad_desconocida_sin_efectos_externos():
    repositorio = RepositorioEnMemoria()
    notificador = NotificadorEspia()
    servicio = ServicioDeCitas(repositorio, notificador)
    datos = datos_validos()
    datos["especialidad"] = "pediatria"

    with pytest.raises(ErrorDeNegocio, match="Especialidad desconocida"):
        servicio.reservar(datos)

    assert repositorio.citas == []
    assert notificador.confirmaciones == []
