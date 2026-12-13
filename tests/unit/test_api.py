"""Traducción de errores de negocio a respuestas HTTP."""

from fastapi import FastAPI
from fastapi.testclient import TestClient

from citas_api.api.rutas import crear_router
from citas_api.aplicacion.servicio import ServicioDeCitas
from tests.unit.dobles import NotificadorEspia, RepositorioEnMemoria


def cliente_unitario() -> TestClient:
    app = FastAPI()
    app.include_router(crear_router(ServicioDeCitas(RepositorioEnMemoria(), NotificadorEspia())))
    return TestClient(app)


def test_api_traduce_cita_inexistente_a_404():
    respuesta = cliente_unitario().delete("/citas/999")

    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "La cita no existe"


def test_api_traduce_datos_invalidos_a_422():
    respuesta = cliente_unitario().post(
        "/citas",
        json={
            "paciente": "Paciente",
            "telefono": "600111222",
            "especialidad": "pediatria",
            "inicio": "2030-01-07T10:00:00",
        },
    )

    assert respuesta.status_code == 422
    assert respuesta.json()["detail"] == "Especialidad desconocida"
