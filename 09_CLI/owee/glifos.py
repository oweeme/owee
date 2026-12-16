"""Owee romano <-> Owee Script y vista en glifos de cualquier texto.

to_script / to_roman: mismas reglas que owee.js, el IME y owee_script.py (U+E000..E049, nexo U+E03C, nombre U+E03D).
mostrar(texto): lleva CUALQUIER texto a glifos: palabras Owee validas tal cual; el resto se adapta por el sonido
(Gramatica 1.1 §14: i->e, v->b, z/c->s...); los digitos pasan a digitos de Owee; la puntuacion se conserva."""
import re, unicodedata

VOCALES = "aeou"
CONS = ["p", "b", "t", "d", "k", "g", "f", "s", "m", "n", "l", "r", "sh", "ch"]
JOIN, NAME = chr(0xE03C), chr(0xE03D)
_POR_ROMANO, _cp = {}, 0xE000
for _v in VOCALES:
    _POR_ROMANO[_v] = chr(_cp); _cp += 1
for _c in CONS:
    for _v in VOCALES:
        _POR_ROMANO[_c + _v] = chr(_cp); _cp += 1
_POR_CHAR = {v: k for k, v in _POR_ROMANO.items()}
_POR_CHAR[JOIN] = "-"
for _d in range(10):
    _POR_CHAR[chr(0xE040 + _d)] = str(_d)
_SIL = re.compile(r"(sh|ch|[pbtdkgfsmnlr])?([aeou])")
PUA = re.compile("[-]")


def silabas(palabra):
    w = palabra.lower()
    out = [(m.group(1) or "") + m.group(2) for m in _SIL.finditer(w)]
    return out if out and "".join(out) == w else None


def valida(palabra):
    return silabas(palabra) is not None


def _palabra(p):
    s = silabas(p)
    return "".join(_POR_ROMANO[x] for x in s) if s else None


def to_script(texto, digitos=True):
    def tok(m):
        t = m.group(0)
        if t.isdigit():
            return chr(0xE040 + int(t)) if digitos else t
        partes = t.split("-")
        conv = [_palabra(p) for p in partes]
        nombre = bool(re.fullmatch(r"[A-Z][a-z]*", partes[0]))
        out = JOIN.join(conv) if all(c is not None for c in conv) else "-".join(c if c is not None else p for c, p in zip(conv, partes))
        return (NAME if nombre and conv[0] is not None else "") + out
    return re.sub(r"[A-Za-z]+(?:-[A-Za-z]+)*|[0-9]", tok, texto)


def to_roman(texto):
    out, may = "", False
    for ch in texto:
        if ch == NAME:
            may = True; continue
        r = _POR_CHAR.get(ch, ch)
        if may and ch in _POR_CHAR:
            r = r[:1].upper() + r[1:]; may = False
        out += r
    return out


# ---------------------------------------------------------------- adaptacion por el sonido (de adaptar_nombre.py)
_V = "aeou"
_C = set("pbtdkgfsmnlr")


def _sonidos(n):
    n = unicodedata.normalize("NFD", n.lower().replace("ñ", "\x01"))
    n = "".join(c for c in n if unicodedata.category(c) != "Mn").replace("\x01", "ñ")
    out, i = [], 0
    while i < len(n):
        c, s = n[i], n[i + 1:i + 2]
        if c in "aou": out.append(c)
        elif c in "eiy": out.append("e")
        elif c == "h" and s != "": pass
        elif c == "h": pass
        elif c == "c" and s == "h": out.append("ch"); i += 1
        elif c == "s" and s == "h": out.append("sh"); i += 1
        elif c == "c": out.append("s" if s in ("e", "i", "y") else "k")
        elif c == "q": out.append("k"); i += 1 if s == "u" else 0
        elif c == "g" and s in ("e", "i"): out.append("k")
        elif c == "g" and s == "u" and n[i + 2:i + 3] in ("e", "i"): out.append("g"); i += 1
        elif c == "l" and s == "l": out.append("e"); i += 1
        elif c == "r" and s == "r": out.append("r"); i += 1
        elif c in "vb": out.append("b")
        elif c in "zs": out.append("s")
        elif c == "j": out.append("k")
        elif c == "w": out.append("u")
        elif c == "ñ": out += ["n", "e"]
        elif c == "x": out += ["k", "e", "s"]
        elif c in "pdtfgklmnr": out.append(c)
        else: pass                                    # simbolo desconocido: se omite
        i += 1
    return out


def adaptar(palabra):
    """Cualquier palabra -> palabra Owee valida por el sonido (minusculas)."""
    p = _sonidos(palabra)
    if not p:
        return ""
    o, ultima = [], None
    for j, s in enumerate(p):
        if s in _V:
            o.append(s); ultima = s
        else:
            if o and o[-1] not in _V:
                o.append(ultima if ultima else next((x for x in p[j:] if x in _V), "e"))
            o.append(s)
    if o and o[-1] not in _V:
        o.append(ultima if ultima else "e")
    w = "".join(o)
    return w if valida(w) else ""


_TOK = re.compile(r"[A-Za-zÀ-ÿñÑ]+(?:-[A-Za-zÀ-ÿñÑ]+)*|[0-9]")


def a_owee(palabra):
    """Palabra (o compuesto con guion) -> forma Owee valida (la misma si ya lo es)."""
    partes = palabra.split("-")
    return "-".join(p.lower() if valida(p) else (adaptar(p) or "") for p in partes if p) if palabra else ""


def mostrar(texto, nombres=False):
    """Texto cualquiera -> glifos. Lo que ya es Owee valido se respeta; lo demas se adapta por el sonido."""
    def tok(m):
        t = m.group(0)
        if t.isdigit():
            return chr(0xE040 + int(t))
        if all(valida(p) for p in t.split("-")):
            return to_script(t.lower() if not re.fullmatch(r"[A-Z][a-z]*(?:-[a-z]+)*", t) else t)
        r = a_owee(t)
        return to_script(r) if r else ""
    return _TOK.sub(tok, texto)


def vista_edicion(buf):
    """Como se ve lo que se esta escribiendo: igual que mostrar, pero una consonante pendiente (sin vocal aun) sale como punto."""
    m = re.search(r"([A-Za-z]+)$", buf)
    pendiente = ""
    if m:
        w = m.group(1)
        k = len(w)
        while k > 0 and w[k - 1].lower() not in "aeou":
            k -= 1
        resto = w[k:]
        if resto and len(resto) <= 2 and (k == 0 or valida(w[:k]) or True):
            pendiente = resto
            buf = buf[: len(buf) - len(resto)]
    return mostrar(buf) + "·" * len(pendiente)
