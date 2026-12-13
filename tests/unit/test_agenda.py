from datetime import datetime, timedelta

from citas_api.dominio.agenda import Franja, solapa


def franja(profesional, inicio, minutos):
    comienzo = datetime(2026, 12, 14, 10, inicio)
    return Franja(profesional, comienzo, comienzo + timedelta(minutes=minutos))


def test_dos_franjas_del_mismo_profesional_se_solapan():
    assert solapa(franja(1, 0, 30), franja(1, 15, 30))


def test_franjas_adyacentes_no_se_solapan():
    assert not solapa(franja(1, 0, 30), franja(1, 30, 30))


def test_franjas_de_profesionales_distintos_no_se_solapan():
    assert not solapa(franja(1, 0, 30), franja(2, 15, 30))
