#!/usr/bin/env python3
"""Cobertura REAL del léxico Owee sobre los textos de interfaz que ya existen en este sistema.

Lee los catálogos .mo del español (/usr/share/locale/es), toma los textos cortos de interfaz (≤ 40 letras: menús, botones,
etiquetas) y mide qué parte de sus PALABRAS DE CONTENIDO tiene ya forma en el léxico Owee. Cuenta apariciones (una palabra
que sale en 50 programas pesa 50), así que el resultado responde a «¿qué fracción de lo que se ve en pantalla podría decirse
con el vocabulario actual?». Complementa a 02_Diccionario/datos/cobertura_it.py (que mide una lista de conceptos).

La palabra se reduce a su lema probable (plural, femenino, participio, gerundio, formas verbales frecuentes) antes de buscarla.
Es una medida aproximada y optimista en lo morfológico (no distingue sentidos); sirve para priorizar, no para certificar.

    python3 cobertura_interfaz.py              resumen y las 150 palabras sin forma más usadas
    python3 cobertura_interfaz.py -n 400       más palabras en la lista
    python3 cobertura_interfaz.py --tsv        escribe palabras_sin_forma.tsv (palabra, apariciones, programas)"""
import collections, gettext, glob, pathlib, re, sys
aqui = pathlib.Path(__file__).resolve().parent
DATOS = aqui.parents[1] / "02_Diccionario/datos"
N = int(sys.argv[sys.argv.index("-n") + 1]) if "-n" in sys.argv else 150

# palabras gramaticales: en Owee las cubren operadores y partículas, no raíces de contenido
FUNC = set("""a al ante bajo con contra de del desde durante en entre hacia hasta mediante para por según sin sobre tras el la los las un una unos unas lo
y e o u ni que como cuando donde si no ni pero sino más menos muy ya aún este esta estos estas ese esa esos esas aquel mi tu su mis tus sus
se me te nos le les es son ser fue está están hay del al ha han he sea sean puede pueden""".split())


def glosas(m):
    base = re.sub(r"\s*\(.*?\)", "", m)
    out = {x.strip().lower().replace("/a", "") for x in base.split(" / ")}
    for par in re.findall(r"\((.*?)\)", m):
        if len(par.split()) <= 2 and not par.startswith(("de ", "del ")): out.add(par.strip().lower())
    out |= {x.split()[0] for x in list(out) if len(x.split()) > 1 and x.split()[1] in ("de", "del", "web", "conectada", "según")}
    return out


L = set()
for f in ("lexico.tsv", "lexico_ciencias.tsv"):
    for l in (DATOS / f).read_text(encoding="utf8").splitlines()[1:]:
        for g in glosas(l.split("\t")[3]): L.add(g); L.update(g.split())   # también cada palabra suelta de una glosa compuesta
for l in (aqui.parent / "datos/ui_glosario.tsv").read_text(encoding="utf8").splitlines()[1:]:
    c = l.split("\t")
    if len(c) > 1: L.add(c[1].lower())


def lemas(w):
    """Formas candidatas de una palabra española: ella misma y su probable forma de diccionario."""
    c = [w]
    if w.endswith("ones"): c += [w[:-2], w[:-4] + "ón"]
    if w.endswith("ces"): c.append(w[:-3] + "z")
    if w.endswith("es"): c.append(w[:-2])
    if w.endswith("s"): c.append(w[:-1])
    for b in list(c):
        if b.endswith("a") and len(b) > 3: c.append(b[:-1] + "o")
        if b.endswith("as") and len(b) > 4: c.append(b[:-2] + "o")
        for suf, inf in (("ado", "ar"), ("ada", "ar"), ("ido", "er"), ("ida", "ir"), ("ando", "ar"), ("iendo", "er"), ("ar", "ar"), ("er", "er"), ("ir", "ir")):
            if b.endswith(suf) and len(b) > len(suf) + 2:
                r = b[:-len(suf)]; c += [r + "ar", r + "er", r + "ir"]
        for suf in ("able", "ible"):
            if b.endswith(suf): c.append(b[:-4] + "ar")
        if b.endswith("mente"): c.append(b[:-5]); c.append(b[:-5] + "o")
    return c


def cubierta(w): return any(x in L for x in lemas(w))


def main():
    cnt, progs = collections.Counter(), collections.defaultdict(set); dominios = 0
    for p in glob.glob("/usr/share/locale/es/LC_MESSAGES/*.mo"):
        try: t = gettext.GNUTranslations(open(p, "rb"))
        except Exception: continue
        dominios += 1
        for k, v in t._catalog.items():
            if not (isinstance(k, str) and isinstance(v, str) and k and v): continue
            s = v.replace("&", "").replace("_", "").strip()
            if not (1 < len(s) <= 40) or "%" in s or "\n" in s: continue
            for w in re.findall(r"[a-záéíóúüñ]{3,}", s.lower()):
                if w not in FUNC: cnt[w] += 1; progs[w].add(p)
    total = sum(cnt.values()); ok = sum(n for w, n in cnt.items() if cubierta(w))
    tipos = len(cnt); tipos_ok = sum(1 for w in cnt if cubierta(w))
    print(f"{dominios} programas con traducción al español; palabras de contenido en textos cortos: {total} apariciones, {tipos} palabras distintas")
    print(f"con forma en el léxico: {ok} apariciones = {100 * ok / total:.1f} %  ({tipos_ok} de {tipos} palabras distintas = {100 * tipos_ok / tipos:.1f} %)")
    falta = [(w, n) for w, n in cnt.most_common() if not cubierta(w)]
    acum, meta = 0, 0.8 * total - ok
    n80 = 0
    for w, n in falta:
        acum += n; n80 += 1
        if acum >= meta: break
    print(f"para llegar al 80 % de las apariciones faltan ≈ {n80} palabras (las más usadas sin forma)")
    print("\nlas más usadas sin forma:\n" + ", ".join(f"{w} ({n})" for w, n in falta[:N]))
    if "--tsv" in sys.argv:
        with open(aqui / "palabras_sin_forma.tsv", "w", encoding="utf8") as f:
            f.write("palabra\tapariciones\tprogramas\n")
            for w, n in falta: f.write(f"{w}\t{n}\t{len(progs[w])}\n")
        print(f"\nescrito palabras_sin_forma.tsv ({len(falta)} filas)")


main()
