#!/usr/bin/env python3
"""Genera el audio de Owee (sílabas, cifras, palabras, nombres, frases) con tomas verificadas por un reconocedor de fonemas.

  ~/.duno-tts/venv/bin/python generar_audio_verificado.py --salida DIR [--voz es_MX-claude-high] [--tomas 4] [--solo palabras,frases]
                                                          [--lista textos.txt] [--m4a] [--limite N]

Reanuda: salta lo que ya está en DIR/indice.json. Escribe DIR/<texto>.ogg (y .m4a con --m4a), DIR/indice.json,
DIR/informe_voz.tsv (texto, toma elegida, puntaje, errores) y DIR/revisar.txt (lo que ninguna toma logró: candidatas a grabación humana).
--lista: un texto Owee por línea (para audios sueltos: poemas, relatos…). Por defecto usa todo lo del repo (como sintetizar_audio.py)."""
import argparse, json, pathlib, sys
aqui = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(aqui))
import voz_owee as V
S = V.S

def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--salida", required=True); ap.add_argument("--voz", default="es_MX-claude-high")
    ap.add_argument("--tomas", type=int, default=4); ap.add_argument("--solo", default="silabas,cifras,palabras,nombres,frases")
    ap.add_argument("--lista"); ap.add_argument("--m4a", action="store_true"); ap.add_argument("--limite", type=int, default=0)
    ap.add_argument("--lote", type=int, default=120); ap.add_argument("--hilos", type=int, default=4)
    a = ap.parse_args()
    sal = pathlib.Path(a.salida); sal.mkdir(parents=True, exist_ok=True)
    idx = json.loads((sal / "indice.json").read_text(encoding="utf8")) if (sal / "indice.json").exists() else {}
    if a.lista: u = {l.strip(): ("frase" if " " in l.strip() else "palabra") for l in open(a.lista, encoding="utf8") if l.strip() and not l.startswith("#")}
    else: u = S.unidades(set(a.solo.split(",")))
    pend = [(t, tp) for t, tp in u.items() if t not in idx]
    if a.limite: pend = pend[:a.limite]
    print(f"{len(u)} textos, {len(idx)} ya hechos, {len(pend)} por hacer; voz {a.voz}, {a.tomas} tomas", flush=True)
    loc = V.Locutor(a.voz); inf = sal / "informe_voz.tsv"
    if not inf.exists(): inf.write_text("texto\ttoma\tpuntaje\terrores\n", encoding="utf8")
    for k in range(0, len(pend), a.lote):
        for tipo in ("silaba", "cifra", "palabra", "frase"):
            tx = [t for t, tp in pend[k:k + a.lote] if tp == tipo]
            if not tx: continue
            res = V.elegir(loc, tx, a.tomas, tipo, a.hilos)
            for t, m in res.items():
                f = sal / S.nombre(t); V.guardar_ogg(m["audio"], loc.sr, f)
                if a.m4a: V.guardar_m4a(m["audio"], loc.sr, f.with_suffix(".m4a"))
                idx[t] = f.name
                with open(inf, "a", encoding="utf8") as o: o.write(f"{t}\t{m['variante']}\t{m['puntaje']:.2f}\t{' '.join(x + '→' + y for x, y in m['errores'])}\n")
                if m["puntaje"] < 1:
                    with open(sal / "revisar.txt", "a", encoding="utf8") as o: o.write(f"{t}\n")
        (sal / "indice.json").write_text(json.dumps(dict(sorted(idx.items())), ensure_ascii=False, indent=0), encoding="utf8")
        print(f"  {min(k + a.lote, len(pend))}/{len(pend)}", flush=True)
    print("listo ->", sal)

if __name__ == "__main__":
    main()
