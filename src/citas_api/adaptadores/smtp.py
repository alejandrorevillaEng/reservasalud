"""Adaptador SMTP para la pasarela que convierte correos en SMS."""

import os
import smtplib
from email.message import EmailMessage


class NotificadorSMTP:
    def __init__(self):
        self.host = os.environ.get("SMTP_HOST", "localhost")
        self.port = int(os.environ.get("SMTP_PORT", "11025"))

    def _enviar(self, *, telefono: str, asunto: str, texto: str) -> None:
        mensaje = EmailMessage()
        mensaje["From"] = "avisos@reservasalud.test"
        mensaje["To"] = telefono.lstrip("+") + "@sms.reservasalud.test"
        mensaje["Subject"] = asunto
        mensaje.set_content(texto)
        with smtplib.SMTP(self.host, self.port, timeout=10) as servidor:
            servidor.send_message(mensaje)

    def enviar_confirmacion(self, *, telefono: str, datos: dict) -> None:
        inicio = datos["inicio"]
        self._enviar(
            telefono=telefono,
            asunto="Cita confirmada",
            texto=(
                "ReservaSalud: cita de "
                + datos["especialidad"]
                + " el "
                + inicio[:10].split("-")[2]
                + "/"
                + inicio[:10].split("-")[1]
                + "/"
                + inicio[:10].split("-")[0]
                + " a las "
                + inicio[11:16]
                + " con "
                + datos["profesional"]
                + ". Ref. "
                + str(datos["id"])
            ),
        )

    def enviar_cancelacion(self, *, telefono: str, datos: dict) -> None:
        inicio = datos["inicio"]
        self._enviar(
            telefono=telefono,
            asunto="Cita cancelada",
            texto=(
                "ReservaSalud: se ha cancelado su cita de "
                + datos["especialidad"]
                + " del "
                + inicio.strftime("%d/%m/%Y")
                + " a las "
                + inicio.strftime("%H:%M")
                + ". Ref. "
                + str(datos["id"])
            ),
        )
