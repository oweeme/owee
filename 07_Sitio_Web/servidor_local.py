#!/usr/bin/env python3
"""Servidor local del sitio con la página de REVISIÓN DE PALABRAS (solo para el autor, solo en tu equipo).

  python3 servidor_local.py [--puerto 8765]      ->  http://127.0.0.1:8765/revision-palabras.html

Sirve docs/ y guarda tus decisiones (aprobar / cambiar / rechazar) en 02_Diccionario/datos/decisiones_autor.tsv.
«Aplicar decisiones» ejecuta aplicar_decisiones.py y regenera léxico, inglés y sitio. Solo escucha en 127.0.0.1 y exige una cabecera propia
(X-Owee) en cada escritura, de modo que otra página web abierta en tu navegador no pueda enviarle órdenes."""
import csv, datetime, http.server, json, pathlib, re, subprocess, sys
aqui = pathlib.Path(__file__).resolve().parent
RAIZ = aqui.parent
DATOS = RAIZ / "02_Diccionario/datos"
DEC = DATOS / "decisiones_autor.tsv"
PUERTO = int(sys.argv[sys.argv.index("--puerto") + 1]) if "--puerto" in sys.argv else 8765
FON = re.compile(r"(?:(?:sh|ch|[pbtdkgfsmnlr])?[aeou])+")


def verificadas():
    return {r[0] for r in csv.reader((DATOS / "lexico_ciencias.tsv").open(encoding="utf8"), delimiter="\t") if len(r) > 4 and r[4] == "VERIFICADA"}


def leer_decisiones():
    ult = {}
    if DEC.exists():
        for r in csv.reader(DEC.open(encoding="utf8"), delimiter="\t"):
            if len(r) >= 3 and r[1]: ult[r[1]] = dict(forma=r[1], accion=r[2], nueva=(r + [""] * 6)[3], glosa=(r + [""] * 6)[4], nota=(r + [""] * 6)[5])
    return ult


def correr(cmd):
    p = subprocess.run(cmd, cwd=str(DATOS), capture_output=True, text=True, timeout=900)
    return (p.stdout + p.stderr).strip()


class H(http.server.SimpleHTTPRequestHandler):
    def __init__(self, *a, **k): super().__init__(*a, directory=str(aqui / "docs"), **k)
    def log_message(self, *a): pass

    def _json(self, obj, code=200):
        b = json.dumps(obj, ensure_ascii=False).encode("utf8")
        self.send_response(code); self.send_header("Content-Type", "application/json; charset=utf-8"); self.send_header("Content-Length", str(len(b))); self.end_headers(); self.wfile.write(b)

    def do_GET(self):
        if self.path == "/api/decisiones": return self._json(list(leer_decisiones().values()))
        if self.path == "/api/estado": return self._json({"servidor": True, "verificadas": len(verificadas())})
        super().do_GET()

    def do_POST(self):
        if self.headers.get("X-Owee") != "1" or not (self.headers.get("Host", "").startswith(("127.0.0.1", "localhost"))):
            return self._json({"error": "origen no permitido"}, 403)
        n = int(self.headers.get("Content-Length", 0) or 0)
        if n > 20000: return self._json({"error": "demasiado grande"}, 413)
        try: d = json.loads(self.rfile.read(n) or b"{}")
        except Exception: return self._json({"error": "JSON inválido"}, 400)
        if self.path == "/api/decision":
            forma, acc = str(d.get("forma", "")), str(d.get("accion", ""))
            nueva, glosa, nota = (str(d.get(k, "")).replace("\t", " ").replace("\n", " ").replace('"', "'")[:200] for k in ("nueva", "glosa", "nota"))
            if forma not in verificadas(): return self._json({"error": "solo se pueden decidir palabras VERIFICADAS"}, 400)
            if acc not in ("aprobar", "cambiar", "rechazar", "deshacer"): return self._json({"error": "acción desconocida"}, 400)
            if nueva and not (FON.fullmatch(nueva.replace("-", "")) and len(nueva.split("-")) <= 3): return self._json({"error": "forma nueva no válida (solo a e o u, sílabas V/CV, hasta 3 partes)"}, 400)
            with DEC.open("a", encoding="utf8") as f: f.write("\t".join([datetime.date.today().isoformat(), forma, acc, nueva, glosa, nota]) + "\n")
            return self._json({"ok": True})
        if self.path == "/api/aplicar":
            sal = [correr([sys.executable, "aplicar_decisiones.py"]), correr([sys.executable, "generar_ciencias.py"]), correr([sys.executable, "generar_ingles.py"])]
            sal.append(correr([sys.executable, str(aqui / "build_site.py")]))
            return self._json({"ok": True, "salida": "\n".join(sal)})
        self._json({"error": "no existe"}, 404)


if __name__ == "__main__":
    print(f"http://127.0.0.1:{PUERTO}/revision-palabras.html   (Ctrl+C para parar)")
    http.server.ThreadingHTTPServer(("127.0.0.1", PUERTO), H).serve_forever()
