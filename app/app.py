"""Escenario 6 - Agenda de citas (Flask + MariaDB)."""
import os
import time

import pymysql
from flask import Flask, redirect, render_template, request, url_for

app = Flask(__name__)

# Los datos de conexión llegan por VARIABLES DE ENTORNO (archivo .env).
# DB_HOST vale "db": el nombre del servicio en compose.yaml, NO localhost.
DB_CONFIG = {
    "host": os.environ["DB_HOST"],
    "port": int(os.environ["DB_PORT"]),
    "user": os.environ["DB_USER"],
    "password": os.environ["DB_PASSWORD"],
    "database": os.environ["DB_NAME"],
    "charset": "utf8mb4",
    "cursorclass": pymysql.cursors.DictCursor,
    "autocommit": True,
}


def conectar(reintentos=5, espera=2):
    """Abre la conexión a MariaDB; reintenta por si la base aún está arrancando."""
    for intento in range(1, reintentos + 1):
        try:
            return pymysql.connect(**DB_CONFIG)
        except pymysql.err.OperationalError as error:
            print(f"[conexion] intento {intento}/{reintentos} fallido: {error}", flush=True)
            if intento == reintentos:
                raise
            time.sleep(espera)


@app.route("/")
def listar():
    """CONSULTAR: muestra todas las citas ordenadas por fecha y hora."""
    con = conectar()
    with con.cursor() as cur:
        cur.execute(
            "SELECT id, solicitante, motivo, "
            "DATE_FORMAT(fecha, '%d/%m/%Y') AS fecha, "
            "TIME_FORMAT(hora, '%H:%i') AS hora "
            "FROM citas ORDER BY citas.fecha, citas.hora"
        )
        citas = cur.fetchall()
    con.close()
    return render_template("index.html", citas=citas, error=request.args.get("error"))


@app.route("/crear", methods=["POST"])
def crear():
    """CREAR: inserta una nueva cita desde el formulario."""
    datos = (
        request.form["solicitante"].strip(),
        request.form["motivo"].strip(),
        request.form["fecha"],
        request.form["hora"],
    )
    con = conectar()
    try:
        with con.cursor() as cur:
            cur.execute(
                "INSERT INTO citas (solicitante, motivo, fecha, hora) VALUES (%s, %s, %s, %s)",
                datos,
            )
    except pymysql.err.IntegrityError:
        return redirect(url_for("listar", error="Ya hay una cita en esa fecha y hora."))
    finally:
        con.close()
    return redirect(url_for("listar"))


@app.route("/salud")
def salud():
    """Prueba rápida desde la terminal: curl http://localhost:8080/salud"""
    con = conectar(reintentos=1)
    with con.cursor() as cur:
        cur.execute("SELECT COUNT(*) AS total FROM citas")
        total = cur.fetchone()["total"]
    con.close()
    return {"estado": "ok", "base_de_datos": DB_CONFIG["host"], "citas": total}
