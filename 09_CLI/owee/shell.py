"""Interprete: edita la linea en glifos, traduce la orden Owee a orden real y devuelve la salida en glifos."""
import os, re, shlex, subprocess, sys
from . import glifos, salida
from .ordenes import ORDENES

SEPARADORES = {"|", "||", "&&", ";", "&"}
REDIR = {">", ">>", "<", "2>", "2>>"}


def nombre_owee(nombre):
    """Nombre real de archivo -> como se ve en Owee (palabras adaptadas, unidas con guion)."""
    ps = re.findall(r"[A-Za-zÀ-ÿñÑ]+|[0-9]+", nombre)
    return "-".join((glifos.a_owee(p) or p) if not p.isdigit() else p for p in ps) if ps else nombre


def resolver(arg, cwd="."):
    """Si el argumento no existe tal cual, busca el archivo cuyo nombre se ve igual en Owee (README.md <-> readame-mede)."""
    ruta = os.path.expanduser(arg)
    if os.path.exists(ruta) or not arg or arg.startswith("-"):
        return ruta
    carpeta, base = os.path.split(ruta)
    try:
        entradas = os.listdir(carpeta or cwd)
    except OSError:
        return ruta
    objetivo = base.lower()
    for e in sorted(entradas):
        if nombre_owee(e).lower() == objetivo or glifos.a_owee(e).lower() == objetivo:
            return os.path.join(carpeta, e)
    return ruta


def _segmentos(tokens):
    seg, out = [], []
    for t in tokens:
        if t in SEPARADORES:
            out.append((seg, t)); seg = []
        else:
            seg.append(t)
    out.append((seg, None))
    return out


def traducir(linea):
    """Linea Owee -> (lista de piezas, interno). Devuelve una orden bash lista, o ('@x', args) para ordenes internas."""
    lex = shlex.shlex(linea.strip(), posix=True, punctuation_chars="|&;<>")
    lex.whitespace_split = True
    try:
        tokens = list(lex)
    except ValueError as e:
        return None, str(e)
    partes, interno = [], None
    for seg, sep in _segmentos(tokens):
        if not seg:
            continue
        # la orden va al final (SOV) o al principio (imperativo)
        def es_orden(x):
            return x.lower() in ORDENES or glifos.a_owee(x).lower() in ORDENES
        def clave(x):
            return x.lower() if x.lower() in ORDENES else glifos.a_owee(x).lower()
        idx = None
        cands = [i for i in range(len(seg)) if es_orden(seg[i]) and seg[i] not in REDIR]
        if cands:
            idx = cands[-1] if es_orden(seg[-1]) else cands[0]
        if idx is None:
            return None, "orden desconocida: " + seg[0]
        real, _ = ORDENES[clave(seg[idx])]
        args = seg[:idx] + seg[idx + 1:]
        if real.startswith("@"):
            interno = (real, [a for a in args])
            partes = None
            break
        out_args, es_redir = [], False
        for a in args:
            if a in REDIR:
                es_redir = True; out_args.append(a)
            elif es_redir:
                out_args.append(a); es_redir = False
            else:
                out_args.append(shlex.quote(resolver(a)) if not a.startswith("-") else a)
        partes.append(" ".join([real] + out_args))
        if sep:
            partes.append(sep)
    if interno:
        return interno, None
    return " ".join(partes), None


AYUDA = ["galo", "luma-salo", "duma", "ka-kore", "lodu"]


def ejecutar(linea, cwd_estado):
    """Ejecuta una linea. Devuelve el texto (ya en glifos) y si hay que salir."""
    if not linea.strip():
        return "", False
    cmd, err = traducir(linea)
    if cmd is None:
        return glifos.to_script("galo pode no") + (" " + glifos.mostrar(err.split(": ")[-1]) if err else ""), False
    if isinstance(cmd, tuple):
        real, args = cmd
        if real == "@salir":
            return "", True
        if real == "@cd":
            dest = resolver(args[0]) if args else os.path.expanduser("~")
            try:
                os.chdir(dest)
            except OSError as e:
                return salida.linea(f"cd: {e.strerror}"), False
            return "", False
        if real == "@ayuda":
            filas = []
            for k, (r, desc) in ORDENES.items():
                filas.append(glifos.to_script(k))
            return "\n".join(filas), False
    p = subprocess.run(["bash", "-c", cmd], capture_output=True, text=True, cwd=os.getcwd(), stdin=subprocess.DEVNULL)
    # ls: mostrar los nombres como se ven en Owee
    txt = p.stdout
    if re.match(r"\s*ls\b", cmd):
        txt = "\n".join(nombre_owee(l) if re.fullmatch(r"[^\s]+", l) else l for l in txt.split("\n"))
        txt = "\n".join(glifos.to_script(l) if all(glifos.valida(x) for x in l.split("-")) else glifos.mostrar(l) for l in txt.split("\n"))
    else:
        txt = salida.texto(txt)
    err_txt = salida.texto(p.stderr)
    return "\n".join(x for x in (txt.rstrip("\n"), err_txt.rstrip("\n")) if x), False


def prompt():
    d = os.getcwd()
    base = os.path.basename(d) or "/"
    marca = nombre_owee(base) if base != "/" else "kore"
    return glifos.to_script(marca) + " ❯ "
