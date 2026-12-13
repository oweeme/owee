#!/usr/bin/env python3
"""Verifica OBJETIVAMENTE qué suena en los audios de Owee: reconoce los fonemas de cada archivo y los compara con lo que
dice la especificación fonética (cada letra como en español; ver fonetica_owee.py).

    python3 verificar_audio.py CARPETA_AUDIO            usa CARPETA/indice.json ({texto: archivo}); escribe informe_audio.tsv
    python3 verificar_audio.py CARPETA --solo 200       solo los primeros N (prueba rápida)
    python3 verificar_audio.py CARPETA --reusar         reutiliza el reconocimiento anterior (reconocido.json) y solo puntúa

Salida: informe_audio.tsv (texto, archivo, puntaje, oído, errores) y un resumen con los errores más frecuentes (esperado→oído)."""
import collections, json, pathlib, subprocess, sys
aqui = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(aqui))
import fonetica_owee as F
ASR_PY = pathlib.Path.home() / ".owee-asr/bin/python"

def main():
    a = [x for x in sys.argv[1:] if not x.startswith("--")]
    carpeta = pathlib.Path(a[0]).resolve()
    indice = json.loads((carpeta / "indice.json").read_text(encoding="utf8"))
    items = [(t, f) for t, f in indice.items()]
    if "--solo" in sys.argv: items = items[: int(sys.argv[sys.argv.index("--solo") + 1])]
    sal = pathlib.Path.cwd()
    rec = sal / "reconocido.json"
    if "--reusar" in sys.argv and rec.exists():
        res = json.loads(rec.read_text(encoding="utf8"))
    else:
        lista = sal / "lista_audio.txt"; lista.write_text("\n".join(str(carpeta / f) for _, f in items), encoding="utf8")
        r = subprocess.run([str(ASR_PY), str(aqui / "reconocer_fonemas.py"), str(lista), str(rec)])
        if r.returncode: sys.exit("falló el reconocedor (¿existe ~/.owee-asr?)")
        res = json.loads(rec.read_text(encoding="utf8"))
    filas, conf, malos = [], collections.Counter(), 0
    for t, f in items:
        oido = res.get(str(carpeta / f), "")
        try: p, ops = F.puntuar(t, oido)
        except ValueError: continue
        for e in ops: conf[e] += 1
        if p < 1: malos += 1
        filas.append((t, f, p, oido, " ".join(f"{x}→{y}" for x, y in ops)))
    with open(sal / "informe_audio.tsv", "w", encoding="utf8") as o:
        o.write("texto\tarchivo\tpuntaje\toido\terrores\n")
        for t, f, p, oi, er in sorted(filas, key=lambda x: x[2]): o.write(f"{t}\t{f}\t{p:.2f}\t{oi}\t{er}\n")
    n = len(filas)
    print(f"{n} audios; exactos: {n - malos} ({100 * (n - malos) // max(1, n)} %); con algún fallo: {malos}")
    print("errores más frecuentes (esperado→oído):", ", ".join(f"{e}→{o} ×{c}" for (e, o), c in conf.most_common(15)))
    print("informe_audio.tsv escrito en", sal)

if __name__ == "__main__":
    main()
