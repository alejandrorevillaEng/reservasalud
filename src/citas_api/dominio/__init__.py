"""Dominio de ReservaSalud: reglas de negocio puras, sin frameworks ni infraestructura."""

from .reglas import DURACIONES, validar_y_calcular_fin

__all__ = ["DURACIONES", "validar_y_calcular_fin"]
