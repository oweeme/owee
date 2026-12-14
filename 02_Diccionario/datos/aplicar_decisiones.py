#!/usr/bin/env python3
"""Aplica las decisiones del autor tomadas en la página de revisión (decisiones_autor.tsv) al léxico.

Cada línea de decisiones_autor.tsv: fecha, forma, accion (aprobar|cambiar|rechazar), forma_nueva, glosa_nueva, nota. Vale la ÚLTIMA decisión de cada forma.
  aprobar   -> añade la forma a aprobadas.txt (pasa de VERIFICADA a APROBADA)
  cambiar   -> cambia la glosa (y/o la forma, si ninguna otra palabra la usa como parte); queda VERIFICADA para volver a revisarla
  rechazar  -> quita la forma de ciencias_fuente.py
SOLO se tocan formas VERIFICADAS: las APROBADAS y las raíces estables (la base) no se modifican nunca desde aquí.
Uso: python3 aplicar_decisiones.py [--simular]"""
import csv, pathlib, re, sys
aqui = pathlib.Path(__file__).resolve().parent
FUENTE, APROB, DEC = aqui / "ciencias_fuente.py", aqui / "aprobadas.txt", aqui / "decisiones_autor.tsv"
FON = re.compile(r"(?:(?:sh|ch|[pbtdkgfsmnlr])?[aeou])+")


def verificadas():
    return {r[0]: r for r in csv.reader((aqui / "lexico_ciencias.tsv").open(encoding="utf8"), delimiter="\t") if len(r) > 4 and r[4] == "VERIFICADA"}


def partes_usadas():
    usadas = {}
    for f in ("lexico.tsv", "lexico_ciencias.tsv"):
        for r in csv.reader((aqui / f).open(encoding="utf8"), delimiter="\t"):
            if r and "-" in r[0]:
                for p in r[0].split("-"): usadas.setdefault(p, set()).add(r[0])
    return usadas


def main():
    simular = "--simular" in sys.argv
    if not DEC.exists(): print("sin decisiones"); return
    ult = {}
    for r in csv.reader(DEC.open(encoding="utf8"), delimiter="\t"):
        if len(r) >= 3 and r[1]: ult[r[1]] = (r + [""] * 6)[:6]
    ver, usadas = verificadas(), partes_usadas()
    src = FUENTE.read_text(encoding="utf8")
    aprob = [l.strip() for l in APROB.read_text(encoding="utf8").splitlines()]
    res = {"aprobadas": [], "cambiadas": [], "rechazadas": [], "omitidas": []}
    for forma, (fecha, _, acc, nueva, glosa, nota) in ult.items():
        if forma not in ver: res["omitidas"].append((forma, "no está VERIFICADA (ya aprobada, ya cambiada o no existe)")); continue
        pat = re.compile(r'\("' + re.escape(forma) + r'","[^"]*",[A-Za-z_0-9]+(?:,"[^"]*")?\),?')
        if acc == "aprobar":
            if forma not in aprob: aprob.append(forma)
            res["aprobadas"].append(forma)
        elif acc == "rechazar":
            otros = usadas.get(forma, set()) - {forma}
            if otros: res["omitidas"].append((forma, f"la usan como parte: {', '.join(sorted(otros)[:4])}")); continue
            if not pat.search(src): res["omitidas"].append((forma, "no se encontró en ciencias_fuente.py")); continue
            src = pat.sub("", src, count=1); res["rechazadas"].append(forma)
        elif acc == "cambiar":
            m = pat.search(src)
            if not m: res["omitidas"].append((forma, "no se encontró en ciencias_fuente.py")); continue
            t = m.group(0)
            if glosa: t = re.sub(r'^\("([^"]*)","[^"]*"', lambda x: f'("{x.group(1)}","{glosa}"', t)
            if nueva and nueva != forma:
                if not FON.fullmatch(nueva.replace("-", "")) or len(nueva.split("-")) > 3: res["omitidas"].append((forma, f"forma nueva inválida: {nueva}")); continue
                otros = usadas.get(forma, set()) - {forma}
                if otros: res["omitidas"].append((forma, f"no se puede renombrar: la usan {', '.join(sorted(otros)[:4])}")); continue
                if nueva in {r[0] for r in csv.reader((aqui / "lexico.tsv").open(encoding="utf8"), delimiter="\t")} | set(ver) | set(re.findall(r'\("([a-z-]+)",', src)):
                    res["omitidas"].append((forma, f"la forma {nueva} ya existe")); continue
                t = t.replace(f'("{forma}"', f'("{nueva}"', 1)
            src = src.replace(m.group(0), t, 1); res["cambiadas"].append((forma, nueva or forma, glosa))
    for k, v in res.items(): print(f"{k}: {len(v)}", *(f"\n  {x}" for x in v))
    if not simular:
        FUENTE.write_text(src, encoding="utf8"); APROB.write_text("\n".join(aprob) + "\n", encoding="utf8")
        hechas = {f for k in ("aprobadas", "rechazadas") for f in res[k]} | {x[0] for x in res["cambiadas"]}
        # las decisiones ya aplicadas pasan al historial
        hist = aqui / "decisiones_aplicadas.tsv"
        with hist.open("a", encoding="utf8") as h:
            for f in hechas: h.write("\t".join(ult[f]) + "\n")
        DEC.write_text("".join("\t".join(r) + "\n" for f, r in ult.items() if f not in hechas), encoding="utf8")


main()
