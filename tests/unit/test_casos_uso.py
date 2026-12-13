"""Casos de uso cubiertos con dobles, sin base de datos ni red."""

from datetime import datetime, timedelta

import pytest

from citas_api.aplicacion.servicio import ServicioDeCitas
from citas_api.dominio.errores import (
    ErrorDeNegocio,
    SinProfesionalesDisponibles,
)
from tests.unit.dobles import NotificadorEspia, RepositorioEnMemoria

AHORA = datetime(2026, 12, 14, 9, 0)
INICIO = "2030-01-07T10:00:00"


def solicitud() -> dict:
    return {
        "paciente": "Paciente Unitario",
        "telefono": "+34600111222",
        "especialidad": "dermatologia",
        "inicio": INICIO,
    }


def test_sin_profesionales_libres_no_envia_sms():
    repo = RepositorioEnMemoria()
    notificador = NotificadorEspia()
    servicio = ServicioDeCitas(repo, notificador)

    for telefono in ("600111001", "600111002"):
        datos = solicitud()
        datos["telefono"] = telefono
        servicio.reservar(datos)

    datos = solicitud()
    datos["telefono"] = "600111003"
    with pytest.raises(SinProfesionalesDisponibles, match="No hay profesionales libres"):
        servicio.reservar(datos)

    assert len(notificador.confirmaciones) == 2


def test_cancelar_cita_inexistente():
    servicio = ServicioDeCitas(RepositorioEnMemoria(), NotificadorEspia())

    with pytest.raises(ErrorDeNegocio, match="La cita no existe"):
        servicio.cancelar(999)


def test_cancelar_cita_pasada():
    repo = RepositorioEnMemoria()
    repo.citas.append(
        {
            "id": 1,
            "profesional": "Dr. Pablo Santos",
            "especialidad": "dermatologia",
            "inicio": "2020-01-06T10:00:00",
            "fin": "2020-01-06T10:30:00",
            "estado": "activa",
            "telefono": "600111222",
            "paciente": "Paciente",
        }
    )
    servicio = ServicioDeCitas(repo, NotificadorEspia())

    with pytest.raises(ErrorDeNegocio, match="La cita ya ha pasado"):
        servicio.cancelar(1)


@pytest.mark.parametrize(
    ("margen", "permitida"),
    [
        (timedelta(hours=24, minutes=1), True),
        (timedelta(hours=24), True),
        (timedelta(hours=23, minutes=59), False),
    ],
)
def test_cancelacion_en_los_limites_de_24_horas(monkeypatch, margen, permitida):
    class RelojFijo:
        @classmethod
        def now(cls):
            return AHORA

    monkeypatch.setattr("citas_api.aplicacion.servicio.datetime", RelojFijo)
    repo = RepositorioEnMemoria()
    inicio = AHORA + margen
    repo.citas.append(
        {
            "id": 1,
            "profesional": "Dr. Pablo Santos",
            "especialidad": "dermatologia",
            "inicio": inicio.isoformat(),
            "fin": (inicio + timedelta(minutes=30)).isoformat(),
            "estado": "activa",
            "telefono": "600111222",
            "paciente": "Paciente",
        }
    )
    servicio = ServicioDeCitas(repo, NotificadorEspia())

    if permitida:
        servicio.cancelar(1)
        assert repo.citas[0]["estado"] == "cancelada"
    else:
        with pytest.raises(ErrorDeNegocio, match="24 horas"):
            servicio.cancelar(1)
