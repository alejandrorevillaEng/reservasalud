"""Puertos que necesita la aplicación para comunicarse con el exterior."""

from datetime import datetime
from typing import Protocol


class RepositorioCitas(Protocol):
    def reservar(
        self,
        *,
        paciente: str,
        telefono: str,
        especialidad: str,
        inicio: datetime,
        fin: datetime,
    ) -> dict: ...

    def obtener(self, cita_id: int) -> dict: ...

    def marcar_cancelada(self, cita_id: int) -> None: ...

    def historial(self, telefono: str) -> list[dict]: ...


class NotificadorSMS(Protocol):
    def enviar_confirmacion(self, *, telefono: str, datos: dict) -> None: ...

    def enviar_cancelacion(self, *, telefono: str, datos: dict) -> None: ...
