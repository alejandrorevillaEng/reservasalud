"""Casos de uso de citas, sin dependencias de HTTP ni infraestructura."""

from datetime import datetime, timedelta

from citas_api.dominio.errores import ErrorDeNegocio
from citas_api.dominio.reglas import DURACIONES, validar_y_calcular_fin

from .puertos import NotificadorSMS, RepositorioCitas


class ServicioDeCitas:
    def __init__(self, repositorio: RepositorioCitas, notificador: NotificadorSMS):
        self.repositorio = repositorio
        self.notificador = notificador

    def reservar(self, datos: dict) -> dict:
        telefono, inicio, fin = validar_y_calcular_fin(datos)
        cita = self.repositorio.reservar(
            paciente=datos["paciente"],
            telefono=telefono,
            especialidad=datos["especialidad"],
            inicio=inicio,
            fin=fin,
        )
        self.notificador.enviar_confirmacion(telefono=telefono, datos=cita)
        return cita

    def cancelar(self, cita_id: int) -> None:
        cita = self.repositorio.obtener(cita_id)
        ahora = datetime.now()
        if cita["inicio"] < ahora:
            raise ErrorDeNegocio("La cita ya ha pasado")
        if cita["inicio"] - ahora < timedelta(hours=24):
            raise ErrorDeNegocio("Solo se puede cancelar con 24 horas de antelación")
        self.repositorio.marcar_cancelada(cita_id)
        self.notificador.enviar_cancelacion(telefono=cita["telefono"], datos=cita)

    def historial(self, telefono: str) -> list[dict]:
        return self.repositorio.historial(telefono.replace(" ", ""))


__all__ = ["DURACIONES", "ServicioDeCitas"]
