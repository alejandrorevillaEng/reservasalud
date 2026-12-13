"""Adaptador PostgreSQL para los casos de uso de citas."""

import os

from sqlalchemy import create_engine, text


class RepositorioPostgres:
    def __init__(self):
        url = os.environ.get(
            "DATABASE_URL",
            "postgresql+psycopg://reservasalud:reservasalud@localhost:15432/reservasalud",
        )
        self.engine = create_engine(url)
        self.crear_tablas()

    def crear_tablas(self):
        with self.engine.begin() as conn:
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS profesionales ("
                    " id SERIAL PRIMARY KEY, nombre TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL)"
                )
            )
            conn.execute(
                text(
                    "CREATE TABLE IF NOT EXISTS citas ("
                    " id SERIAL PRIMARY KEY,"
                    " profesional_id INTEGER NOT NULL REFERENCES profesionales(id),"
                    " paciente TEXT NOT NULL, telefono TEXT NOT NULL,"
                    " especialidad TEXT NOT NULL, inicio TIMESTAMP NOT NULL,"
                    " fin TIMESTAMP NOT NULL, estado TEXT NOT NULL DEFAULT 'activa')"
                )
            )
            profesionales = (
                ("Dra. Lucía Ferrer", "cardiologia"),
                ("Dr. Andrés Molina", "cardiologia"),
                ("Dra. Carmen Ibáñez", "cardiologia"),
                ("Dr. Pablo Santos", "dermatologia"),
                ("Dra. Elena Vidal", "dermatologia"),
                ("Dr. Javier Ortega", "medicina_general"),
                ("Dra. Nuria Campos", "medicina_general"),
                ("Dr. Sergio Prieto", "medicina_general"),
            )
            if conn.execute(text("SELECT count(*) FROM profesionales")).scalar() == 0:
                for nombre, especialidad in profesionales:
                    conn.execute(
                        text(
                            "INSERT INTO profesionales (nombre, especialidad)"
                            " VALUES (:nombre, :especialidad)"
                        ),
                        {"nombre": nombre, "especialidad": especialidad},
                    )

    def reservar(self, *, paciente, telefono, especialidad, inicio, fin):
        with self.engine.begin() as conn:
            profesionales = conn.execute(
                text(
                    "SELECT id, nombre FROM profesionales"
                    " WHERE especialidad = :especialidad ORDER BY id"
                ),
                {"especialidad": especialidad},
            ).all()
            elegido = None
            for profesional in profesionales:
                ocupado = conn.execute(
                    text(
                        "SELECT count(*) FROM citas WHERE profesional_id = :profesional"
                        " AND inicio = :inicio AND estado = 'activa'"
                    ),
                    {"profesional": profesional.id, "inicio": inicio},
                ).scalar()
                if ocupado == 0:
                    elegido = profesional
                    break
            if elegido is None:
                from citas_api.dominio.errores import SinProfesionalesDisponibles

                raise SinProfesionalesDisponibles("No hay profesionales libres")
            nuevo_id = conn.execute(
                text(
                    "INSERT INTO citas (profesional_id, paciente, telefono, especialidad,"
                    " inicio, fin) VALUES (:profesional, :paciente, :telefono,"
                    " :especialidad, :inicio, :fin) RETURNING id"
                ),
                {
                    "profesional": elegido.id,
                    "paciente": paciente,
                    "telefono": telefono,
                    "especialidad": especialidad,
                    "inicio": inicio,
                    "fin": fin,
                },
            ).scalar()
        return {
            "id": nuevo_id,
            "profesional": elegido.nombre,
            "especialidad": especialidad,
            "inicio": inicio.isoformat(),
            "fin": fin.isoformat(),
        }

    def obtener(self, cita_id: int) -> dict:
        from citas_api.dominio.errores import ErrorDeNegocio

        with self.engine.connect() as conn:
            fila = conn.execute(
                text("SELECT id, telefono, especialidad, inicio, estado FROM citas WHERE id = :id"),
                {"id": cita_id},
            ).first()
            if fila is None:
                raise ErrorDeNegocio("La cita no existe")
            if fila.estado != "activa":
                raise ErrorDeNegocio("La cita ya estaba cancelada")
        return {
            "id": fila.id,
            "telefono": fila.telefono,
            "especialidad": fila.especialidad,
            "inicio": fila.inicio,
            "estado": fila.estado,
        }

    def marcar_cancelada(self, cita_id: int) -> None:
        with self.engine.begin() as conn:
            conn.execute(
                text("UPDATE citas SET estado = 'cancelada' WHERE id = :id"),
                {"id": cita_id},
            )

    def historial(self, telefono: str) -> list[dict]:
        with self.engine.connect() as conn:
            filas = conn.execute(
                text(
                    "SELECT id, profesional_id, especialidad, inicio, fin, estado"
                    " FROM citas WHERE telefono = :telefono ORDER BY inicio"
                ),
                {"telefono": telefono},
            ).all()
            resultado = []
            for fila in filas:
                nombre = conn.execute(
                    text("SELECT nombre FROM profesionales WHERE id = :id"),
                    {"id": fila.profesional_id},
                ).scalar()
                resultado.append(
                    {
                        "id": fila.id,
                        "profesional": nombre,
                        "especialidad": fila.especialidad,
                        "inicio": fila.inicio.isoformat(),
                        "fin": fila.fin.isoformat(),
                        "estado": fila.estado,
                    }
                )
        return resultado
