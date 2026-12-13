"""Caracterización de las reglas observables de la API heredada."""

from datetime import datetime, timedelta

import pytest

from tests.caracterizacion.conftest import dia_laborable, solicitud


def test_salud_devuelve_estado_ok(cliente):
    respuesta = cliente.get("/salud")

    assert respuesta.status_code == 200
    assert respuesta.json() == {"estado": "ok"}


def test_especialidades_devuelve_duraciones(cliente):
    respuesta = cliente.get("/especialidades")

    assert respuesta.status_code == 200
    assert respuesta.json() == [
        {"especialidad": "cardiologia", "duracion_min": 45},
        {"especialidad": "dermatologia", "duracion_min": 30},
        {"especialidad": "medicina_general", "duracion_min": 30},
    ]


def test_reservar_cardiologia_calcula_cuarenta_y_cinco_minutos(cliente):
    inicio = dia_laborable(hora=11)

    respuesta = cliente.post(
        "/citas",
        json=solicitud(especialidad="cardiologia", inicio=inicio.isoformat()),
    )

    assert respuesta.status_code == 201
    assert respuesta.json()["fin"] == (inicio + timedelta(minutes=45)).isoformat()


@pytest.mark.parametrize(
    ("cambios", "detalle"),
    [
        ({"especialidad": "pediatria"}, "Especialidad desconocida"),
        ({"paciente": ""}, "Faltan datos del paciente"),
        ({"telefono": "123"}, "Teléfono no válido"),
        ({"telefono": "+34-600111222"}, "Teléfono no válido"),
        ({"inicio": "no-es-una-fecha"}, "Fecha no válida"),
        ({"inicio": ""}, "Fecha no válida"),
    ],
)
def test_reservar_rechaza_datos_fuera_de_la_particion(cambios, detalle, cliente):
    respuesta = cliente.post("/citas", json=solicitud(**cambios))

    assert respuesta.status_code == 422
    assert respuesta.json()["detail"] == detalle


def test_reservar_rechaza_una_fecha_pasada(cliente):
    respuesta = cliente.post(
        "/citas",
        json=solicitud(inicio=(datetime.now() - timedelta(days=2)).isoformat()),
    )

    assert respuesta.status_code == 422
    assert respuesta.json()["detail"] == "No se puede reservar en el pasado"


def test_reservar_rechaza_el_fin_de_semana(cliente):
    inicio = dia_laborable()
    inicio += timedelta(days=5 - inicio.weekday())

    respuesta = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert respuesta.status_code == 422
    assert respuesta.json()["detail"] == "La consulta no abre en fin de semana"


def test_reservar_rechaza_inicio_que_no_es_cada_quince_minutos(cliente):
    inicio = dia_laborable(minuto=7)

    respuesta = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert respuesta.status_code == 422
    assert respuesta.json()["detail"] == "Las citas empiezan cada 15 minutos"


@pytest.mark.parametrize("hora", [7, 20])
def test_reservar_rechaza_horas_fuera_del_horario(hora, cliente):
    inicio = dia_laborable(hora=hora)

    respuesta = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    assert respuesta.status_code == 422
    assert respuesta.json()["detail"] == "Fuera del horario de consulta"


def test_reservar_asigna_profesionales_libres_en_orden(cliente):
    inicio = dia_laborable(hora=12)

    primera = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    segunda = cliente.post(
        "/citas",
        json=solicitud(
            paciente="Paciente Prueba Dos",
            telefono="+34600111223",
            inicio=inicio.isoformat(),
        ),
    )

    assert primera.status_code == 201
    assert segunda.status_code == 201
    assert primera.json()["profesional"] == "Dr. Pablo Santos"
    assert segunda.json()["profesional"] == "Dra. Elena Vidal"


def test_reservar_rechaza_cuando_no_quedan_profesionales_libres(cliente):
    inicio = dia_laborable(hora=13)

    for indice in range(3):
        respuesta = cliente.post(
            "/citas",
            json=solicitud(
                paciente=f"Paciente {indice}",
                telefono=f"+3460011122{indice}",
                especialidad="cardiologia",
                inicio=inicio.isoformat(),
            ),
        )
        assert respuesta.status_code == 201

    respuesta = cliente.post(
        "/citas",
        json=solicitud(
            paciente="Paciente Cuatro",
            telefono="+34600111225",
            especialidad="cardiologia",
            inicio=inicio.isoformat(),
        ),
    )

    assert respuesta.status_code == 409
    assert respuesta.json()["detail"] == "No hay profesionales libres"


def test_historial_normaliza_el_telefono_y_devuelve_la_cita(cliente):
    inicio = dia_laborable(hora=14)
    reserva = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    respuesta = cliente.get("/pacientes/ +34 600 111 222 /citas")

    assert reserva.status_code == 201
    assert respuesta.status_code == 200
    assert len(respuesta.json()) == 1
    assert respuesta.json()[0]["estado"] == "activa"


def test_cancelar_cita_existente_devuelve_sin_contenido(cliente, buzon_sms):
    inicio = dia_laborable(dias_vista=3, hora=15)
    reserva = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    respuesta = cliente.delete(f"/citas/{reserva.json()['id']}")

    assert respuesta.status_code == 204
    assert respuesta.content == b""
    assert buzon_sms.mensajes()[-1]["asunto"] == "Cita cancelada"


def test_cancelar_cita_inexistente_devuelve_no_encontrada(cliente):
    respuesta = cliente.delete("/citas/99999")

    assert respuesta.status_code == 404
    assert respuesta.json()["detail"] == "La cita no existe"


def test_cancelar_dos_veces_devuelve_conflicto(cliente):
    inicio = dia_laborable(dias_vista=3, hora=16)
    reserva = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))

    primera = cliente.delete(f"/citas/{reserva.json()['id']}")
    segunda = cliente.delete(f"/citas/{reserva.json()['id']}")

    assert primera.status_code == 204
    assert segunda.status_code == 409
    assert segunda.json()["detail"] == "La cita ya estaba cancelada"


def test_cita_cancelada_libera_el_hueco(cliente):
    inicio = dia_laborable(dias_vista=3, hora=17)
    primera = cliente.post("/citas", json=solicitud(inicio=inicio.isoformat()))
    cliente.delete(f"/citas/{primera.json()['id']}")

    segunda = cliente.post(
        "/citas",
        json=solicitud(
            paciente="Paciente Segundo",
            telefono="+34600999888",
            inicio=inicio.isoformat(),
        ),
    )

    assert segunda.status_code == 201
    assert segunda.json()["profesional"] == "Dr. Pablo Santos"


def test_paciente_sin_citas_devuelve_lista_vacia(cliente):
    respuesta = cliente.get("/pacientes/34999999999/citas")

    assert respuesta.status_code == 200
    assert respuesta.json() == []


def test_telefono_con_espacios_se_normaliza_en_el_sms(cliente, buzon_sms):
    inicio = dia_laborable(hora=18)

    respuesta = cliente.post(
        "/citas",
        json=solicitud(telefono="+34 600 111 555", inicio=inicio.isoformat()),
    )

    assert respuesta.status_code == 201
    assert buzon_sms.mensajes()[0]["para"] == "34600111555@sms.reservasalud.test"


def test_dos_horas_distintas_reutilizan_el_primer_profesional_hoy(cliente):
    primera = dia_laborable(hora=10)
    segunda = primera.replace(minute=15)

    r1 = cliente.post("/citas", json=solicitud(inicio=primera.isoformat()))
    r2 = cliente.post(
        "/citas",
        json=solicitud(
            paciente="Paciente Segundo",
            telefono="+34600111333",
            inicio=segunda.isoformat(),
        ),
    )

    assert r1.status_code == 201
    assert r2.status_code == 201
    assert r1.json()["profesional"] == "Dr. Pablo Santos"
    assert r2.json()["profesional"] == "Dr. Pablo Santos"
