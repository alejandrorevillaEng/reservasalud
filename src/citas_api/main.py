"""Composición de la API HTTP de ReservaSalud."""

from fastapi import FastAPI

from citas_api.adaptadores.persistencia import RepositorioPostgres
from citas_api.adaptadores.smtp import NotificadorSMTP
from citas_api.api.rutas import crear_router
from citas_api.aplicacion.servicio import ServicioDeCitas

app = FastAPI(title="ReservaSalud · citas-api", version="0.9.0")
app.include_router(crear_router(ServicioDeCitas(RepositorioPostgres(), NotificadorSMTP())))
