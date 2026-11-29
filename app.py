"""Configuración de Flask y rutas. El SQL está en db.py."""
import math
import re

from flask import Flask, abort, flash, redirect, render_template, request, url_for
from mysql.connector import IntegrityError

import db

app = Flask(__name__)
app.config["SECRET_KEY"] = "clave-para-mensajes-flash"

POR_PAGINA = 5
CORREO_VALIDO = re.compile(r"^[^@\s]+@[^@\s]+\.[^@\s]+$")


def leer_carrera():
    datos = {
        "nombre": request.form.get("nombre", "").strip(),
        "descripcion": request.form.get("descripcion", "").strip(),
    }
    errores = []
    if not datos["nombre"]:
        errores.append("El nombre es obligatorio.")
    if len(datos["nombre"]) > 100:
        errores.append("El nombre admite hasta 100 caracteres.")
    if len(datos["descripcion"]) > 255:
        errores.append("La descripción admite hasta 255 caracteres.")
    return datos, errores


def leer_estudiante():
    datos = {
        campo: request.form.get(campo, "").strip()
        for campo in ("nombre", "apellido", "correo", "carrera_id")
    }
    errores = []
    for campo, maximo in (("nombre", 80), ("apellido", 80), ("correo", 120)):
        if not datos[campo]:
            errores.append(f"El campo {campo} es obligatorio.")
        elif len(datos[campo]) > maximo:
            errores.append(f"El campo {campo} admite hasta {maximo} caracteres.")
    if datos["correo"] and not CORREO_VALIDO.match(datos["correo"]):
        errores.append("El correo no tiene un formato válido.")

    datos["carrera_id"] = request.form.get("carrera_id", type=int)
    if datos["carrera_id"] is None or db.obtener_carrera(datos["carrera_id"]) is None:
        errores.append("Seleccione una carrera que exista.")
    return datos, errores


def mostrar_errores(errores):
    for error in errores:
        flash(error, "danger")


@app.route("/")
def inicio():
    return redirect(url_for("listar_carreras"))


# ---------- Carreras ----------

@app.route("/carreras")
def listar_carreras():
    return render_template("carreras/lista.html", carreras=db.obtener_carreras())


@app.route("/carreras/<int:id>")
def detalle_carrera(id):
    carrera = db.obtener_carrera(id) or abort(404)
    return render_template(
        "carreras/detalle.html",
        carrera=carrera,
        estudiantes=db.obtener_estudiantes_de_carrera(id),
    )


@app.route("/carreras/nueva", methods=["GET", "POST"])
def crear_carrera():
    datos = {}
    if request.method == "POST":
        datos, errores = leer_carrera()
        if not errores:
            try:
                db.insertar_carrera(**datos)
                flash("Carrera creada correctamente.", "success")
                return redirect(url_for("listar_carreras"))
            except IntegrityError:
                errores.append("Ya existe una carrera con ese nombre.")
        mostrar_errores(errores)
    return render_template("carreras/form.html", carrera=datos, titulo="Nueva carrera")


@app.route("/carreras/<int:id>/editar", methods=["GET", "POST"])
def editar_carrera(id):
    datos = db.obtener_carrera(id) or abort(404)
    if request.method == "POST":
        datos, errores = leer_carrera()
        if not errores:
            try:
                db.actualizar_carrera(id, **datos)
                flash("Carrera actualizada correctamente.", "success")
                return redirect(url_for("listar_carreras"))
            except IntegrityError:
                errores.append("Ya existe una carrera con ese nombre.")
        mostrar_errores(errores)
    return render_template("carreras/form.html", carrera=datos, titulo="Editar carrera")


@app.route("/carreras/<int:id>/eliminar", methods=["POST"])
def eliminar_carrera(id):
    db.obtener_carrera(id) or abort(404)
    aviso = "No se puede eliminar: la carrera tiene estudiantes."
    if db.contar_estudiantes_de_carrera(id) > 0:
        flash(aviso, "warning")
    else:
        try:
            db.borrar_carrera(id)
            flash("Carrera eliminada correctamente.", "success")
        except IntegrityError:
            flash(aviso, "warning")
    return redirect(url_for("listar_carreras"))


# ---------- Estudiantes ----------

@app.route("/estudiantes")
def listar_estudiantes():
    texto = request.args.get("q", "").strip()
    carrera_id = request.args.get("carrera_id", type=int)
    total = db.contar_estudiantes(texto, carrera_id)
    paginas = max(1, math.ceil(total / POR_PAGINA))
    pagina = min(max(request.args.get("pagina", 1, type=int), 1), paginas)
    estudiantes = db.obtener_estudiantes(
        texto, carrera_id, POR_PAGINA, (pagina - 1) * POR_PAGINA
    )
    return render_template(
        "estudiantes/lista.html",
        estudiantes=estudiantes,
        carreras=db.obtener_carreras(),
        q=texto,
        carrera_id=carrera_id,
        pagina=pagina,
        paginas=paginas,
        total=total,
    )


def formulario_estudiante(datos, titulo):
    return render_template(
        "estudiantes/form.html",
        estudiante=datos,
        carreras=db.obtener_carreras(),
        titulo=titulo,
    )


@app.route("/estudiantes/nuevo", methods=["GET", "POST"])
def crear_estudiante():
    datos = {}
    if request.method == "POST":
        datos, errores = leer_estudiante()
        if not errores:
            try:
                db.insertar_estudiante(**datos)
                flash("Estudiante creado correctamente.", "success")
                return redirect(url_for("listar_estudiantes"))
            except IntegrityError:
                errores.append("Ya existe un estudiante con ese correo.")
        mostrar_errores(errores)
    return formulario_estudiante(datos, "Nuevo estudiante")


@app.route("/estudiantes/<int:id>/editar", methods=["GET", "POST"])
def editar_estudiante(id):
    datos = db.obtener_estudiante(id) or abort(404)
    if request.method == "POST":
        datos, errores = leer_estudiante()
        if not errores:
            try:
                db.actualizar_estudiante(id, **datos)
                flash("Estudiante actualizado correctamente.", "success")
                return redirect(url_for("listar_estudiantes"))
            except IntegrityError:
                errores.append("Ya existe un estudiante con ese correo.")
        mostrar_errores(errores)
    return formulario_estudiante(datos, "Editar estudiante")


@app.route("/estudiantes/<int:id>/eliminar", methods=["POST"])
def eliminar_estudiante(id):
    db.obtener_estudiante(id) or abort(404)
    db.borrar_estudiante(id)
    flash("Estudiante eliminado correctamente.", "success")
    return redirect(url_for("listar_estudiantes"))


@app.errorhandler(404)
def pagina_no_encontrada(error):
    return render_template("404.html"), 404


if __name__ == "__main__":
    app.run(debug=True)
