"""Dobles mínimos para probar los casos de uso sin PostgreSQL ni SMTP."""

from datetime import datetime


class RepositorioEnMemoria:
    def __init__(self):
        self.citas = []
        self.siguiente_id = 1

    def reservar(self, *, paciente, telefono, especialidad, inicio, fin):
        profesionales = {
            "cardiologia": ["Dra. Lucía Ferrer", "Dr. Andrés Molina", "Dra. Carmen Ibáñez"],
            "dermatologia": ["Dr. Pablo Santos", "Dra. Elena Vidal"],
            "medicina_general": ["Dr. Javier Ortega", "Dra. Nuria Campos", "Dr. Sergio Prieto"],
        }[especialidad]
        usados = {
            cita["profesional"]
            for cita in self.citas
            if cita["especialidad"] == especialidad
            and cita["inicio"] == inicio.isoformat()
            and cita["estado"] == "activa"
        }
        profesional = next((nombre for nombre in profesionales if nombre not in usados), None)
        if profesional is None:
            from citas_api.dominio.errores import SinProfesionalesDisponibles

            raise SinProfesionalesDisponibles("No hay profesionales libres")
        cita = {
            "id": self.siguiente_id,
            "profesional": profesional,
            "especialidad": especialidad,
            "inicio": inicio.isoformat(),
            "fin": fin.isoformat(),
            "estado": "activa",
            "telefono": telefono,
            "paciente": paciente,
        }
        self.siguiente_id += 1
        self.citas.append(cita)
        return cita

    def obtener(self, cita_id):
        from citas_api.dominio.errores import ErrorDeNegocio

        for cita in self.citas:
            if cita["id"] == cita_id:
                if cita["estado"] != "activa":
                    raise ErrorDeNegocio("La cita ya estaba cancelada")
                return {**cita, "inicio": datetime.fromisoformat(cita["inicio"])}
        raise ErrorDeNegocio("La cita no existe")

    def marcar_cancelada(self, cita_id):
        for cita in self.citas:
            if cita["id"] == cita_id:
                cita["estado"] = "cancelada"

    def historial(self, telefono):
        return [
            {k: v for k, v in cita.items() if k not in {"telefono", "paciente"}}
            for cita in self.citas
            if cita["telefono"] == telefono
        ]


class NotificadorEspia:
    def __init__(self):
        self.confirmaciones = []
        self.cancelaciones = []

    def enviar_confirmacion(self, *, telefono, datos):
        self.confirmaciones.append((telefono, datos))

    def enviar_cancelacion(self, *, telefono, datos):
        self.cancelaciones.append((telefono, datos))
