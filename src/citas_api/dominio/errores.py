"""Errores de negocio independientes de HTTP."""


class ErrorDeNegocio(Exception):
    """Error esperado producido por una regla de negocio."""

    def __init__(self, detalle: str):
        super().__init__(detalle)
        self.detalle = detalle


class SinProfesionalesDisponibles(ErrorDeNegocio):
    """No queda ningún profesional libre para la franja solicitada."""
