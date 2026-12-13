#!/usr/bin/env python3
"""Analizador de propuestas de vocabulario (informática, interfaz, ciencia…) para Owee.

Parte de la base del idioma: una palabra nueva se FORMA con raíces que ya existen (compuesto de 2–3 elementos); una raíz nueva
es el último recurso. Cada propuesta se comprueba contra TODO el léxico antes de entrar. «Una forma = un significado»: dos
conceptos distintos nunca comparten forma (el ratón-animal es `batupu`; el ratón-puntero es `pose-feke`). El contexto
(dominio) decide qué compuesto se elige en cada caso, no reutiliza una palabra.

Formato de la tabla de propuestas (TSV con cabecera):  owee  espanol  ingles  contexto  seccion
  owee      forma propuesta (compuesto con guiones o raíz)
  espanol   significado (como en el léxico; alias dentro de «a / b»; aclaración entre paréntesis)
  ingles    glosa en inglés (para ingles.tsv)
  contexto  dominio en el que se usa (Informática, Interfaz, Red…): orienta la elección del compuesto y, si el mismo texto inglés tiene otro sentido, va como msgctxt en 08_Integracion/datos/ui_glosario.tsv
  seccion   sección del léxico

Comprobaciones: fonología V/CV sin «i»; partes existentes; ≤ 3 elementos; ≤ 6 sílabas; forma repetida; mismo significado que
otra forma (sinónimo); vecinos acústicos (distancia 1 con las mismas sílabas) y metátesis; glosa en inglés presente.

    python3 analizar_it.py --partes archivo oculto       qué raíces/formas significan cada palabra (para componer)
    python3 analizar_it.py propuestas_it.tsv             analiza la tabla (no escribe nada)
    python3 analizar_it.py propuestas_it.tsv --aplicar   si no hay errores, escribe el lote en ciencias_fuente.py y diccionario_es_en.tsv"""
import pathlib, re, sys, csv
aqui = pathlib.Path(__file__).resolve().parent
SIL = re.compile(r"(?:sh|ch|[pbtdkgfsmnlr])?[aeou]")


def sil(w):
    s = SIL.findall(w)
    return s if "".join(s) == w else None


def lev(a, b):
    d = list(range(len(b) + 1))
    for i, x in enumerate(a, 1):
        p, d[0] = d[0], i
        for j, y in enumerate(b, 1):
            p, d[j] = d[j], min(d[j] + 1, d[j - 1] + 1, p + (x != y))
    return d[-1]


def norm(m): return re.sub(r"\s*\(.*?\)", "", m).strip().lower()


def alternativas(m): return [re.sub(r"/a\b", "", x.strip()) for x in norm(m).split(" / ")]


LEX = {}   # forma -> (glosa, estado)
for f in ("lexico.tsv", "lexico_ciencias.tsv"):
    for l in (aqui / f).read_text(encoding="utf8").splitlines()[1:]:
        c = l.split("\t"); LEX[c[0]] = (c[3], c[4])
SENT = {}  # alternativa de significado -> forma
for w, (m, _) in LEX.items():
    for a in alternativas(m): SENT.setdefault(a, []).append(w)
ES_EN = {l.split("\t")[0] for l in (aqui / "diccionario_es_en.tsv").read_text(encoding="utf8").splitlines()[1:]}
SINSEP = {w.replace("-", ""): w for w in LEX}


def partes_de(palabra):
    """Formas cuya glosa contiene la palabra: primero las raíces (sin guion), luego los compuestos."""
    p = palabra.lower(); raices, comp = [], []
    for w, (m, e) in LEX.items():
        base = norm(m)
        if p in alternativas(m) or re.search(rf"\b{re.escape(p)}\b", base):
            (comp if "-" in w else raices).append(f"{w} = {m}")
    return raices, comp


def analizar(filas):
    errores, avisos = [], []
    vistas, nuevos = set(), {}
    for n, (w, es, en, ctx, sec) in enumerate(filas, 1):
        e, a = [], []
        s = sil(w.replace("-", ""))
        if not s: e.append("fonología inválida (V/CV, sin i)")
        partes = w.split("-")
        if len(partes) > 3: e.append("más de 3 elementos")
        if s and len(s) > 6: e.append(f"{len(s)} sílabas (máximo 6)")
        for p in partes:
            if p not in LEX and p not in nuevos and sil(p) is None: e.append(f"parte «{p}» inválida")
            elif p not in LEX and p not in nuevos and len(partes) > 1: e.append(f"parte «{p}» no existe en el léxico")
        if w in LEX and LEX[w][0] != es: e.append(f"forma repetida: ya es «{LEX[w][0]}»")   # misma glosa = lote ya aplicado
        if w in vistas: e.append("forma repetida dentro del lote")
        for alt in alternativas(es):
            otros = [x for x in SENT.get(alt, []) if x != w]
            if otros: e.append(f"mismo significado «{alt}» que {', '.join(otros)} (amplía la glosa existente en lugar de crear un sinónimo)")
        for alt in alternativas(es):
            if alt not in ES_EN and not en: e.append(f"falta inglés para «{alt}»")
        if s:
            plano = w.replace("-", "")
            for x, (m, _) in list(LEX.items()) + [(k, (v, "")) for k, v in nuevos.items()]:
                px = x.replace("-", "")
                if px == plano or len(px) < 4 or len(plano) < 4: continue
                sx = sil(px)
                if sx and len(sx) == len(s) and lev(plano, px) == 1: a.append(f"suena casi igual que «{x}» ({m[:30]})")
                if len(s) == 2 and sx and len(sx) == 2 and s[0][:-1] + s[1][-1] + s[1][:-1] + s[0][-1] == px: a.append(f"metátesis de «{x}»")
        vistas.add(w); nuevos[w] = es
        for m in e: errores.append(f"  fila {n} {w}: ERROR {m}")
        for m in a[:3]: avisos.append(f"  fila {n} {w}: AVISO {m}")
    return errores, avisos


def leer(ruta):
    filas = []
    for r in csv.reader(open(ruta, encoding="utf8"), delimiter="\t"):
        if not r or r[0].startswith("#") or r[0] == "owee": continue
        r += [""] * (5 - len(r)); filas.append([x.strip() for x in r[:5]])
    return filas


def aplicar(filas, etiqueta):
    fuente = aqui / "ciencias_fuente.py"
    bloque = [f"\n# {etiqueta}: generado con analizar_it.py desde propuestas (contexto = dominio en que se usa). Compuestos de 2-3 elementos con raíces existentes.",
              f'L_IT = "{etiqueta}"', "COMPUESTOS += ["]
    for w, es, en, ctx, sec in filas: bloque.append(f' ({w!r},{es!r},L_IT,{sec!r}),'.replace("'", '"'))
    bloque.append("]\n")
    fuente.write_text(fuente.read_text(encoding="utf8").rstrip("\n") + "\n" + "\n".join(bloque), encoding="utf8")
    nuevas = []
    for w, es, en, ctx, sec in filas:
        alts = alternativas(es); ens = [x.strip() for x in en.split(" / ")]
        for i, a in enumerate(alts):
            if a not in ES_EN: nuevas.append(f"{a}\t{ens[i] if i < len(ens) else ens[0]}")
    if nuevas:
        d = aqui / "diccionario_es_en.tsv"
        d.write_text(d.read_text(encoding="utf8").rstrip("\n") + "\n" + "\n".join(dict.fromkeys(nuevas)) + "\n", encoding="utf8")
    return len(nuevas)


def main():
    a = sys.argv[1:]
    if a and a[0] == "--partes":
        for p in a[1:]:
            r, c = partes_de(p)
            print(f"«{p}»\n  raíces:      " + ("; ".join(r) or "—") + "\n  compuestos:  " + ("; ".join(c[:12]) or "—"))
        return
    if not a: print(__doc__); return
    filas = leer(a[0]); errores, avisos = analizar(filas)
    print(f"{len(filas)} propuestas · {len(errores)} errores · {len(avisos)} avisos")
    for m in errores + avisos: print(m)
    if "--aplicar" in a:
        if errores: print("NO se aplica: corrige los errores."); sys.exit(1)
        etiqueta = a[a.index("--etiqueta") + 1] if "--etiqueta" in a else "Informática y sistema (lote 24)"
        n = aplicar(filas, etiqueta)
        print(f"aplicado: {len(filas)} compuestos en ciencias_fuente.py y {n} entradas en diccionario_es_en.tsv.")
        print("siguiente: python3 generar_ciencias.py && python3 generar_ingles.py && python3 ../../verificar_todo.py")
    elif errores: sys.exit(1)


main()
