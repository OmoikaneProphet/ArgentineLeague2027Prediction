#!/usr/bin/env python3
"""Fixture 2027: ejecutar con  python servidor.py  (solo usa la biblioteca estándar)."""
import json, os, re, shutil, webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer
from pathlib import Path

BASE = Path(__file__).resolve().parent
DATOS = BASE / "resultados.json"
RESPALDO = BASE / "resultados.respaldo.json"
PUERTO = 8027
VACIO = {"apertura": {}, "clausura": {}}


def leer_fixture(torneo):
    archivo = BASE / f"PROGRAMA_DE_PARTIDOS_{torneo.upper()}.md"
    fechas = []
    for linea in archivo.read_text(encoding="utf-8").splitlines():
        titulo = re.match(r"## Fecha \d+ - (\d\d/\d\d/\d{4})", linea)
        if titulo:
            fechas.append({"dia": titulo[1], "partidos": []})
        elif fechas and linea.startswith("- ") and " c. " in linea:
            partido = re.sub(r"\*\(.*?\)\*", "", linea[2:]).split(" c. ")
            fechas[-1]["partidos"].append([equipo.strip() for equipo in partido])
    return fechas


def leer_resultados():
    return json.loads(DATOS.read_text(encoding="utf-8")) if DATOS.exists() else VACIO


def escribir(datos):
    temporal = BASE / "resultados.tmp"
    temporal.write_text(json.dumps(datos, ensure_ascii=False, indent=2), encoding="utf-8")
    os.replace(temporal, DATOS)  # nunca deja el archivo a medio escribir


class Manejador(BaseHTTPRequestHandler):
    def responder(self, codigo, cuerpo, tipo="application/json"):
        self.send_response(codigo)
        self.send_header("Content-Type", tipo + "; charset=utf-8")
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(cuerpo)

    def do_GET(self):
        if self.path == "/":
            self.responder(200, (BASE / "index.html").read_bytes(), "text/html")
        elif self.path == "/datos":
            datos = {"fixture": {t: leer_fixture(t) for t in VACIO}, "resultados": leer_resultados()}
            self.responder(200, json.dumps(datos).encode())
        else:
            self.responder(404, b"{}")

    def do_POST(self):
        # Exigir JSON impide que otra página web escriba en el archivo
        if self.headers.get("Content-Type") != "application/json":
            return self.responder(400, b"{}")
        cuerpo = self.rfile.read(int(self.headers.get("Content-Length", 0)))
        if self.path == "/guardar":
            datos = json.loads(cuerpo)
            if set(datos) != set(VACIO):
                return self.responder(400, b"{}")
            escribir(datos)
        elif self.path == "/reiniciar":
            if DATOS.exists() and any(leer_resultados().values()):
                shutil.copy(DATOS, RESPALDO)
            escribir(VACIO)
        else:
            return self.responder(404, b"{}")
        self.responder(200, b"{}")

    def log_message(self, *args):
        pass


if __name__ == "__main__":
    servidor = ThreadingHTTPServer(("127.0.0.1", PUERTO), Manejador)
    url = f"http://127.0.0.1:{PUERTO}"
    print(f"Fixture 2027 abierto en {url}  (Ctrl+C para cerrar)")
    webbrowser.open(url)
    try:
        servidor.serve_forever()
    except KeyboardInterrupt:
        pass
