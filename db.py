"""Conexión y acceso a datos. Todo el SQL del proyecto está en este archivo."""
from contextlib import contextmanager

import mysql.connector

CONFIG = {
    "host": "localhost",
    "user": "root",
    "password": "",
    "database": "academico",
}


def conectar():
    return mysql.connector.connect(**CONFIG)


@contextmanager
def abrir_cursor():
    """Entrega un cursor; confirma, revierte si hay error y siempre cierra."""
    conexion = conectar()
    cursor = None
    try:
        cursor = conexion.cursor(dictionary=True)
        yield cursor
        conexion.commit()
    except Exception:
        conexion.rollback()
        raise
    finally:
        if cursor is not None:
            cursor.close()
        conexion.close()


# ---------- Carreras ----------

def obtener_carreras():
    with abrir_cursor() as cursor:
        cursor.execute(
            """SELECT c.id, c.nombre, c.descripcion, COUNT(e.id) AS total
               FROM carreras c
               LEFT JOIN estudiantes e ON e.carrera_id = c.id
               GROUP BY c.id, c.nombre, c.descripcion
               ORDER BY c.nombre"""
        )
        return cursor.fetchall()


def obtener_carrera(id):
    with abrir_cursor() as cursor:
        cursor.execute("SELECT * FROM carreras WHERE id = %s", (id,))
        return cursor.fetchone()


def insertar_carrera(nombre, descripcion):
    with abrir_cursor() as cursor:
        cursor.execute(
            "INSERT INTO carreras (nombre, descripcion) VALUES (%s, %s)",
            (nombre, descripcion),
        )


def actualizar_carrera(id, nombre, descripcion):
    with abrir_cursor() as cursor:
        cursor.execute(
            "UPDATE carreras SET nombre = %s, descripcion = %s WHERE id = %s",
            (nombre, descripcion, id),
        )


def borrar_carrera(id):
    with abrir_cursor() as cursor:
        cursor.execute("DELETE FROM carreras WHERE id = %s", (id,))


def contar_estudiantes_de_carrera(carrera_id):
    with abrir_cursor() as cursor:
        cursor.execute(
            "SELECT COUNT(*) AS total FROM estudiantes WHERE carrera_id = %s",
            (carrera_id,),
        )
        return cursor.fetchone()["total"]


def obtener_estudiantes_de_carrera(carrera_id):
    with abrir_cursor() as cursor:
        cursor.execute(
            """SELECT * FROM estudiantes WHERE carrera_id = %s
               ORDER BY apellido, nombre""",
            (carrera_id,),
        )
        return cursor.fetchall()


# ---------- Estudiantes ----------

def _filtros(texto, carrera_id):
    """Arma el WHERE con condiciones fijas; los valores van como parámetros."""
    condiciones, valores = [], []
    if texto:
        patron = texto.replace("!", "!!").replace("%", "!%").replace("_", "!_")
        condiciones.append("(e.apellido LIKE %s ESCAPE '!' OR e.correo LIKE %s ESCAPE '!')")
        valores += [f"%{patron}%", f"%{patron}%"]
    if carrera_id:
        condiciones.append("e.carrera_id = %s")
        valores.append(carrera_id)
    where = " WHERE " + " AND ".join(condiciones) if condiciones else ""
    return where, valores


def contar_estudiantes(texto="", carrera_id=None):
    where, valores = _filtros(texto, carrera_id)
    with abrir_cursor() as cursor:
        cursor.execute("SELECT COUNT(*) AS total FROM estudiantes e" + where, tuple(valores))
        return cursor.fetchone()["total"]


def obtener_estudiantes(texto="", carrera_id=None, limite=5, desde=0):
    where, valores = _filtros(texto, carrera_id)
    with abrir_cursor() as cursor:
        cursor.execute(
            """SELECT e.*, c.nombre AS carrera
               FROM estudiantes e
               INNER JOIN carreras c ON c.id = e.carrera_id"""
            + where
            + " ORDER BY e.apellido, e.nombre, e.id LIMIT %s OFFSET %s",
            tuple(valores + [limite, desde]),
        )
        return cursor.fetchall()


def obtener_estudiante(id):
    with abrir_cursor() as cursor:
        cursor.execute("SELECT * FROM estudiantes WHERE id = %s", (id,))
        return cursor.fetchone()


def insertar_estudiante(nombre, apellido, correo, carrera_id):
    with abrir_cursor() as cursor:
        cursor.execute(
            """INSERT INTO estudiantes (nombre, apellido, correo, carrera_id)
               VALUES (%s, %s, %s, %s)""",
            (nombre, apellido, correo, carrera_id),
        )


def actualizar_estudiante(id, nombre, apellido, correo, carrera_id):
    with abrir_cursor() as cursor:
        cursor.execute(
            """UPDATE estudiantes
               SET nombre = %s, apellido = %s, correo = %s, carrera_id = %s
               WHERE id = %s""",
            (nombre, apellido, correo, carrera_id, id),
        )


def borrar_estudiante(id):
    with abrir_cursor() as cursor:
        cursor.execute("DELETE FROM estudiantes WHERE id = %s", (id,))
