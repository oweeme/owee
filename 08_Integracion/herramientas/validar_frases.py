#!/usr/bin/env python3
"""Valida 08_Integracion/datos/ui_frases.tsv: cada palabra de la columna `owee` debe existir completa
en el lexico (lexico.tsv o lexico_ciencias.tsv); los compuestos no existentes se avisan (no se inventan en las frases).
Uso: python3 08_Integracion/herramientas/validar_frases.py"""
import pathlib, re, sys
R = pathlib.Path(__file__).resolve().parents[2]
LEX = set()
for n in ("lexico.tsv", "lexico_ciencias.tsv"):
    LEX |= {l.split("\t")[0] for l in (R / "02_Diccionario/datos" / n).read_text(encoding="utf8").splitlines()[1:]}
mal = 0
filas = (R / "08_Integracion/datos/ui_frases.tsv").read_text(encoding="utf8").splitlines()[1:]
vistas = {}
for i, l in enumerate(filas, 2):
    c = l.split("\t")
    es, ow = c[0], c[1]
    if ow in vistas and vistas[ow] != es:
        print(f"aviso, linea {i}: «{ow}» tambien traduce «{vistas[ow]}» (el contexto decide)")
    vistas[ow] = es
    for tok in ow.split():
        if tok not in LEX:
            print(f"linea {i}: «{es}»: palabra no existente: {tok}"); mal += 1
print(f"{len(filas)} frases, {mal} problemas")
sys.exit(1 if mal else 0)
