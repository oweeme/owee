#!/usr/bin/env python3
"""Narrador de Owee: convierte POEMAS, CANCIONES, RELATOS e HISTORIAS escritos en Owee en audio, con la voz y las tomas
verificadas de voz_owee.py. Sirve para todo el universo literario de Owee.

Entrada: un .md o .txt con bloques  ```owee ... ```  (como Literatura y Poesía) o un texto plano.
  - cada línea = un verso (o una frase de la historia); línea en blanco dentro del bloque = fin de estrofa/párrafo
  - las líneas que empiezan con # son comentarios (no se leen)
  - puntuación: la coma, el punto y coma y los dos puntos hacen una pausa corta; el punto, ¿? y ¡! una pausa larga
Salida (en --salida): <obra>.ogg (y .m4a con --m4a), <obra>.json (tiempos de cada verso, para subtítulos o karaoke) y <obra>.txt.
Avisa de las palabras que no están en el léxico (palabras nuevas o erratas) y de las que no cumplen la fonología.

  ~/.duno-tts/venv/bin/python narrar.py Owee_Literatura_y_Poesia_0.5.md --obra "4.4" --salida audio_obras
  ~/.duno-tts/venv/bin/python narrar.py mi_relato.md --salida audio_obras --velocidad 1.15 --m4a
  --obra TEXTO   solo la sección cuyo título contiene TEXTO (por defecto, cada sección con bloques owee es una obra)
  --velocidad X  1.0 normal; >1 más lento (útil para aprender o para canciones)   --tomas N  tomas por frase (3 por defecto)"""
import argparse, json, pathlib, re, sys
aqui = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(aqui))
import numpy as np
import voz_owee as V
F = V.F
RAIZ = aqui.parents[2]
PAUSA = {",": 0.28, ";": 0.35, ":": 0.35, ".": 0.6, "?": 0.65, "!": 0.65, "verso": 0.45, "estrofa": 1.0, "bloque": 1.3}


def lexico():
    f = set()
    for n in ("lexico.tsv", "lexico_ciencias.tsv", "nombres_propios.tsv"):
        p = RAIZ / "02_Diccionario/datos" / n
        if p.exists(): f |= {l.split("\t")[0].lower() for l in p.read_text(encoding="utf8").splitlines()[1:]}
        if n == "nombres_propios.tsv" and p.exists(): f |= {l.split("\t")[1].lower() for l in p.read_text(encoding="utf8").splitlines()[1:] if "\t" in l}
    return f


def obras(ruta, filtro):
    """[(título, [bloque, ...])]; cada bloque = lista de estrofas; estrofa = lista de versos."""
    txt = pathlib.Path(ruta).read_text(encoding="utf8"); out = []
    if "```owee" not in txt:
        return [(pathlib.Path(ruta).stem, [[[l.strip() for l in e.splitlines() if l.strip() and not l.startswith("#")] for e in txt.split("\n\n") if e.strip()]])]
    titulo, bloques = pathlib.Path(ruta).stem, []
    for parte in re.split(r"(?m)^(#{2,4} .*)$", txt):
        if re.match(r"^#{2,4} ", parte):
            if bloques: out.append((titulo, bloques))
            titulo, bloques = parte.lstrip("# ").strip(), []
        else:
            for b in re.findall(r"```owee\n(.*?)```", parte, re.S):
                est = [[l.strip() for l in e.splitlines() if l.strip() and not l.strip().startswith("#")] for e in b.split("\n\n")]
                est = [e for e in est if e]
                if est: bloques.append(est)
    if bloques: out.append((titulo, bloques))
    return [(t, b) for t, b in out if not filtro or filtro.lower() in t.lower()]


def frases(verso):
    """Parte un verso en (texto, pausa_después) por su puntuación."""
    out = []
    for m in re.finditer(r"([^,;:.?!¿¡]+)([,;:.?!]?)", verso):
        t = re.sub(r"[¿¡«»\"()]", "", m.group(1)).strip()
        if t: out.append((t, m.group(2)))
    return out


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("texto"); ap.add_argument("--salida", default="audio_obras"); ap.add_argument("--obra", default="")
    ap.add_argument("--voz", default="es_MX-claude-high"); ap.add_argument("--tomas", type=int, default=3)
    ap.add_argument("--velocidad", type=float, default=1.0); ap.add_argument("--m4a", action="store_true"); ap.add_argument("--hilos", type=int, default=4)
    a = ap.parse_args()
    lex = lexico(); loc = V.Locutor(a.voz); sal = pathlib.Path(a.salida); sal.mkdir(parents=True, exist_ok=True)
    for titulo, bloques in obras(a.texto, a.obra):
        todas = {}
        for b in bloques:
            for e in b:
                for v in e:
                    for t, _ in frases(v): todas[t] = None
        for t in todas:
            for w in re.findall(r"[A-Za-z]+(?:-[A-Za-z]+)*", t):
                try: F.silabas(w.lower().replace("-", ""))
                except ValueError: print(f"  AVISO fonología: «{w}» en «{t}»"); continue
                if w.lower() not in lex and not w[0].isupper() and not all(p in lex for p in w.lower().split("-")): print(f"  AVISO léxico: «{w}» no está en el léxico")
        res = V.elegir(loc, [t for t in todas if re.search(r"[a-z]", t.lower())], a.tomas, "frase", a.hilos, a.velocidad)
        sr = loc.sr; audio, tiempos, t0 = [], [], 0.0
        def sil(seg):
            nonlocal t0
            audio.append(np.zeros(int(seg * sr), np.float32)); t0 += seg
        for bi, b in enumerate(bloques):
            for ei, e in enumerate(b):
                for v in e:
                    ini = t0
                    for t, p in frases(v):
                        if t not in res: continue
                        audio.append(res[t]["audio"]); t0 += len(res[t]["audio"]) / sr
                        if p: sil(PAUSA[p])
                    tiempos.append(dict(verso=v, inicio=round(ini, 2), fin=round(t0, 2)))
                    sil(PAUSA["verso"])
                if ei < len(b) - 1: sil(PAUSA["estrofa"] - PAUSA["verso"])
            sil(PAUSA["bloque"] - PAUSA["verso"])
        if not audio: continue
        base = re.sub(r"[^a-z0-9]+", "_", titulo.lower()).strip("_")[:60] or "obra"
        x = np.concatenate(audio); V.guardar_ogg(x, sr, sal / f"{base}.ogg")
        if a.m4a: V.guardar_m4a(x, sr, sal / f"{base}.m4a")
        (sal / f"{base}.json").write_text(json.dumps(dict(titulo=titulo, voz=loc.nombre, duracion=round(t0, 1), versos=tiempos), ensure_ascii=False, indent=1), encoding="utf8")
        (sal / f"{base}.txt").write_text("\n\n".join("\n".join("\n".join(e) for e in b) for b in bloques), encoding="utf8")
        malos = [t for t, m in res.items() if m["puntaje"] < 1]
        print(f"{titulo}: {round(t0, 1)} s -> {sal / base}.ogg   (frases dudosas para oído humano: {len(malos)}/{len(res)})")

if __name__ == "__main__":
    main()
