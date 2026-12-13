#!/usr/bin/env python3
"""Especificación fonética de Owee: UNA sola fuente para cualquier motor de voz (Piper, grabaciones humanas, otro).

REGLA DE ORO: cada letra suena como en ESPAÑOL, tal como se pronuncia una letra del español. Nada de sonidos del inglés.

  Vocales   a e o u   las cinco vocales puras del español (sin la i): cortas, tensas, SIN diptongar ni reducir, nunca «schwa»
            ni «uh» inglesa. Alargamiento opcional (aa ee oo uu): el doble de duración, la misma calidad.
  p t k     sordas SIN aspiración (como «pino», «toro», «casa»; no como «pie», «tie», «key» del inglés). t y d son dentales.
  b d g     oclusivas /b d ɡ/ al empezar y tras pausa; entre vocales el español las relaja ([β ð ɣ]) y eso es normal.
            g es SIEMPRE /ɡ/ (ge, gi no existen; nunca /x/).
  f s       /f/ /s/; la s es SIEMPRE sorda /s/ (nunca [z]: «rosa», «casa»).
  m n       /m/ /n/ siempre ante vocal (Owee no tiene consonantes finales).
  l         /l/ clara, como en español («lana»), nunca la «l oscura» inglesa.
  r         UNA sola r simple /ɾ/ como en «pero» (no existe rr; nunca la r inglesa [ɹ]).
  sh        /ʃ/ (un solo sonido, como la «sh» de «show» o la «ch» suave del español andino/chileno); NO es s+h.
  ch        /tʃ/ como la «ch» de «chico».
  acento    siempre en la PRIMERA sílaba de cada palabra o elemento de un compuesto (`kuna-bore` = KU-na-BO-re).
  ritmo     las sílabas duran más o menos lo mismo (ritmo silábico del español), sin comerse las átonas.
  sílabas   solo V o CV; ninguna consonante final, ningún grupo consonántico.

Este módulo: (1) genera especificacion_fonetica.json con las 60 sílabas; (2) calcula lo ESPERADO de un texto Owee y
(3) puntúa lo que reconoció un reconocedor de fonemas, tolerando solo los alófonos normales del español.
    python3 fonetica_owee.py            escribe especificacion_fonetica.json"""
import json, pathlib, re

CONS = ["p", "b", "t", "d", "k", "g", "f", "s", "m", "n", "l", "r", "sh", "ch"]
VOC = ["a", "e", "o", "u"]
IPA_C = {"": "", "p": "p", "b": "b", "t": "t", "d": "d", "k": "k", "g": "ɡ", "f": "f", "s": "s", "m": "m", "n": "n", "l": "l", "r": "ɾ", "sh": "ʃ", "ch": "tʃ"}
# lo que se acepta como el mismo fonema (alófonos normales del español y variantes de transcripción); lo demás es error
ACEPTA = {"p": {"p"}, "b": {"b", "β", "v"}, "t": {"t", "t̪"}, "d": {"d", "ð", "d̪"}, "k": {"k"}, "ɡ": {"ɡ", "g", "ɣ"}, "f": {"f"}, "s": {"s"},
          "m": {"m"}, "n": {"n", "ŋ"}, "l": {"l"}, "ɾ": {"ɾ", "r"}, "ʃ": {"ʃ"}, "tʃ": {"tʃ", "t͡ʃ", "ʧ"},
          "a": {"a", "ɑ", "ä"}, "e": {"e", "ɛ"}, "o": {"o", "ɔ"}, "u": {"u", "ʊ"}}
SIL = re.compile(r"(sh|ch|[pbtdkgfsmnlr])?([aeou])")
MARCAS = "ːˈˌʲ̃ʔ̪͡ ̩"


def silabas(palabra):
    s = SIL.findall(palabra)
    if "".join(c + v for c, v in s) != palabra: raise ValueError(f"no es Owee válido: {palabra}")
    return [c + v for c, v in s]


def esperado(texto):
    """Lista de fonemas IPA esperados (sin acento ni longitud) de un texto Owee: «me suna-nume» -> m e s u n a n u m e."""
    out = []
    for palabra in re.findall(r"[a-z]+(?:-[a-z]+)*", texto.lower()):
        for parte in palabra.split("-"):
            for sil in silabas(parte):
                c, v = (sil[:-1], sil[-1])
                if c: out.append(IPA_C[c])
                out.append(v)
    return out


def normalizar(transcripcion):
    """Cadena de fonemas del reconocedor -> lista de fonemas sin marcas, sin vocales repetidas (la longitud no cuenta)."""
    t = transcripcion.replace("t͡ʃ", "tʃ").replace("ʧ", "tʃ")
    out = []
    for tok in t.split():
        tok = "".join(ch for ch in tok if ch not in MARCAS)
        i = 0
        while i < len(tok):
            if tok[i:i + 2] == "tʃ": out.append("tʃ"); i += 2
            else: out.append(tok[i]); i += 1
    comp = []
    for f in out:
        if comp and f == comp[-1] and f in "aeouɑɛɔʊä": continue
        comp.append(f)
    return comp


def _igual(esp, oido):
    return oido in ACEPTA.get(esp, {esp})


def alinear(esp, oido):
    """Distancia de edición ponderada entre lo esperado y lo oído (acepta alófonos) + operaciones, para ver QUÉ falló."""
    n, m = len(esp), len(oido)
    d = [[0] * (m + 1) for _ in range(n + 1)]
    for i in range(1, n + 1): d[i][0] = i
    for j in range(1, m + 1): d[0][j] = j
    for i in range(1, n + 1):
        for j in range(1, m + 1):
            d[i][j] = min(d[i - 1][j] + 1, d[i][j - 1] + 1, d[i - 1][j - 1] + (0 if _igual(esp[i - 1], oido[j - 1]) else 1))
    ops, i, j = [], n, m
    while i or j:
        if i and j and d[i][j] == d[i - 1][j - 1] + (0 if _igual(esp[i - 1], oido[j - 1]) else 1):
            if not _igual(esp[i - 1], oido[j - 1]): ops.append((esp[i - 1], oido[j - 1]))
            i -= 1; j -= 1
        elif i and d[i][j] == d[i - 1][j] + 1: ops.append((esp[i - 1], "∅")); i -= 1
        else: ops.append(("∅", oido[j - 1])); j -= 1
    return d[n][m], ops[::-1]


def puntuar(texto, transcripcion):
    """(puntaje 0..1, errores [(esperado, oído)]). 1.0 = suena exactamente lo esperado."""
    esp, oido = esperado(texto), normalizar(transcripcion)
    dist, ops = alinear(esp, oido)
    return max(0.0, 1 - dist / max(1, len(esp))), ops


def generar_json():
    sil = {}
    for v in VOC: sil[v] = IPA_C[""] + v
    for c in CONS:
        for v in VOC: sil[c + v] = IPA_C[c] + v
    spec = {"regla": "Cada letra suena como en español; nada de sonidos del inglés.", "acento": "primera sílaba de cada palabra o elemento de un compuesto",
            "estructura": "solo V o CV; sin consonantes finales ni grupos", "r": "simple /ɾ/ (no existe rr)", "g": "siempre /ɡ/", "s": "siempre sorda /s/",
            "vocales_largas": "aa ee oo uu = doble duración, misma calidad", "silabas": sil, "alofonos_aceptados": {k: sorted(v) for k, v in ACEPTA.items()}}
    p = pathlib.Path(__file__).resolve().parent.parent / "especificacion_fonetica.json"
    p.write_text(json.dumps(spec, ensure_ascii=False, indent=1), encoding="utf8")
    print(f"escrito {p} ({len(sil)} sílabas)")


if __name__ == "__main__":
    generar_json()
