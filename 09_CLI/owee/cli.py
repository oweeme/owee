import os, sys, readline  # noqa: F401 (readline no se usa para editar; solo evita avisos de terminal)
from . import glifos, shell, __version__
from .ordenes import ORDENES

REPO = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def _lexico():
    base = os.path.join(REPO, "02_Diccionario", "datos")
    filas = []
    for f in ("lexico.tsv", "lexico_ciencias.tsv"):
        try:
            with open(os.path.join(base, f), encoding="utf-8") as fh:
                next(fh)
                for l in fh:
                    c = l.rstrip("\n").split("\t")
                    if len(c) >= 4: filas.append((c[0], c[3]))
        except OSError:
            pass
    return filas


def dic(consulta):
    q = consulta.lower()
    hay = [(o, s) for o, s in _lexico() if q == o or q in s.lower().split(" / ") or q in s.lower()]
    hay.sort(key=lambda x: (x[0] != q, q not in x[1].lower().split(" / "), len(x[0])))
    for o, s in hay[:15]:
        print(glifos.to_script(o) + "   " + s)
    return 0 if hay else 1


def completar_fn():
    nombres = list(ORDENES)
    def comp(prefijo):
        pal = prefijo.split(" ")[-1]
        base = prefijo[:len(prefijo) - len(pal)]
        cands = [n for n in nombres if n.startswith(pal.lower())]
        try:
            cands += [shell.nombre_owee(e) for e in os.listdir(".") if shell.nombre_owee(e).startswith(pal.lower())]
        except OSError:
            pass
        cands = sorted(set(cands))
        if not cands: return None
        comun = os.path.commonprefix(cands)
        return base + (comun if len(comun) >= len(pal) else pal)
    return comp


def bucle():
    from . import editor
    hist = []
    print(glifos.to_script("reme") + "  " + glifos.to_script("owee"))
    while True:
        if sys.stdin.isatty():
            linea = editor.leer_linea(shell.prompt(), hist, completar_fn())
        else:
            sys.stdout.write(shell.prompt()); sys.stdout.flush()
            linea = sys.stdin.readline()
            linea = linea.rstrip("\n") if linea else None
            if linea is not None: print(glifos.mostrar(linea))
        if linea is None: break
        if linea.strip(): hist.append(linea)
        txt, salir = shell.ejecutar(linea, None)
        if txt: print(txt)
        if salir: break
    return 0


def main(argv=None):
    a = sys.argv[1:] if argv is None else argv
    if a[:1] in (["--version"],):
        print(glifos.to_script("owee") + " " + __version__); return 0
    if a[:1] == ["dic"] and len(a) > 1: return dic(" ".join(a[1:]))
    if a[:1] == ["frase"] and len(a) > 1:
        print(glifos.mostrar(" ".join(a[1:]))); return 0
    if a[:1] == ["roman"] and len(a) > 1:
        print(glifos.to_roman(" ".join(a[1:]))); return 0
    if a[:1] == ["-c"] and len(a) > 1:
        txt, _ = shell.ejecutar(" ".join(a[1:]), None); print(txt); return 0
    return bucle()
