"""Rutas HTTP de la API de citas."""

from fastapi import APIRouter, HTTPException, Response
from pydantic import BaseModel

from citas_api.aplicacion.servicio import ServicioDeCitas
from citas_api.dominio.errores import ErrorDeNegocio, SinProfesionalesDisponibles


class SolicitudCita(BaseModel):
    paciente: str
    telefono: str
    especialidad: str
    inicio: str


def crear_router(servicio: ServicioDeCitas) -> APIRouter:
    router = APIRouter()

    @router.get("/salud")
    def salud():
        return {"estado": "ok"}

    @router.get("/especialidades")
    def especialidades():
        from citas_api.dominio.reglas import DURACIONES

        return [{"especialidad": e, "duracion_min": d} for e, d in DURACIONES.items()]

    @router.post("/citas", status_code=201)
    def reservar(solicitud: SolicitudCita):
        try:
            return servicio.reservar(solicitud.model_dump())
        except ErrorDeNegocio as exc:
            status = 409 if isinstance(exc, SinProfesionalesDisponibles) else 422
            raise HTTPException(status_code=status, detail=exc.detalle) from exc

    @router.delete("/citas/{cita_id}", status_code=204)
    def cancelar(cita_id: int):
        try:
            servicio.cancelar(cita_id)
        except ErrorDeNegocio as exc:
            status = 404 if exc.detalle == "La cita no existe" else 409
            raise HTTPException(status_code=status, detail=exc.detalle) from exc
        return Response(status_code=204)

    @router.get("/pacientes/{telefono}/citas")
    def historial(telefono: str):
        return servicio.historial(telefono)

    return router
