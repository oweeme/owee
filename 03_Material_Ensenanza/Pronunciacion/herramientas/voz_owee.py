#!/usr/bin/env python3
"""Voz de Owee: de TEXTO Owee a AUDIO verificado. Biblioteca común para las palabras del diccionario, las frases del curso y,
más adelante, la poesía, los relatos y las historias del universo de Owee (ver narrar.py).

Cómo funciona (todo local, sin servicios externos, sin IA generativa de texto):
  1. Una voz neuronal española (Piper, .onnx) recibe FONEMAS en IPA de Owee, no ortografía: cada letra suena como en
     español (ver fonetica_owee.py). El acento va en la primera sílaba de cada elemento.
  2. De cada texto se generan VARIAS TOMAS (variantes de r, de ruido y de velocidad).
  3. Un reconocedor de fonemas (reconocer_fonemas.py) dice qué suena de verdad en cada toma.
  4. Se conserva la toma que más se parece a lo esperado. Lo que ninguna toma logra se marca para grabación humana.

Se ejecuta con un Python que tenga numpy y onnxruntime (p. ej. ~/.duno-tts/venv/bin/python). El reconocedor usa ~/.owee-asr."""
import json, pathlib, re, subprocess, sys, tempfile, wave
aqui = pathlib.Path(__file__).resolve().parent
sys.path.insert(0, str(aqui))
import numpy as np
import sintetizar_audio as S
import fonetica_owee as F

ASR_PY = pathlib.Path.home() / ".owee-asr/bin/python"
MODELOS = pathlib.Path.home() / ".owee-tts"
# variantes de toma: r (simple /ɾ/ como «pero», o vibrante marcada para que no suene a d), ruido del modelo y velocidad relativa
VARIANTES = [dict(r="simple", ns=None, nw=None, len=1.0), dict(r="vibrante", ns=None, nw=None, len=1.0),
             dict(r="simple", ns=0.3, nw=0.4, len=1.15), dict(r="vibrante", ns=0.3, nw=0.4, len=1.15),
             dict(r="simple", ns=0.9, nw=0.9, len=1.0), dict(r="vibrante", ns=0.5, nw=0.6, len=1.3)]
LENTO = {"silaba": 1.25, "cifra": 1.25, "palabra": 1.1, "frase": 1.0}


def reforzar_fricativas(a, sr, objetivo=0.12, max_ganancia=10.0):
    """La voz española produce /ʃ/ y /f/ muy débiles; sin esto el recorte de silencios las borra («sha» sonaba «ta»)."""
    n = int(0.010 * sr); k = len(a) // n; g = np.ones(k); fr = np.fft.rfftfreq(n, 1 / sr)
    for i in range(k):
        x = a[i * n:(i + 1) * n]; rms = float(np.sqrt(np.mean(x ** 2)))
        if rms < 0.004: continue
        sp = np.abs(np.fft.rfft(x * np.hanning(n))) ** 2
        if sp[fr > 3000].sum() / (sp.sum() + 1e-12) > 0.6 and rms < objetivo: g[i] = min(max_ganancia, objetivo / rms)
    g = np.convolve(np.pad(g, 2, mode="edge"), np.ones(5) / 5, mode="valid"); out = a.copy()
    for i in range(k): out[i * n:(i + 1) * n] *= g[i]
    return np.clip(out, -1, 1)


def recortar(a, sr, umbral=0.004, pad=0.05):
    if a.size == 0: return a
    a = a / max(1e-6, np.max(np.abs(a))); a = reforzar_fricativas(a, sr); a = a / max(1e-6, np.max(np.abs(a))) * 0.9
    idx = np.where(np.abs(a) > umbral)[0]
    return a if idx.size == 0 else a[max(0, idx[0] - int(pad * sr)):min(a.size, idx[-1] + int(pad * sr))]


class Locutor:
    def __init__(self, voz="es_MX-claude-high"):
        ruta = pathlib.Path(voz) if voz.endswith(".onnx") else MODELOS / f"{voz}.onnx"
        self.nombre = ruta.stem; self.v = S.Voz(ruta); self.sr = self.v.sr

    def toma(self, texto, variante, lento=1.0):
        S.IPA["r"] = ["ɾ"] if variante["r"] == "simple" else ["r"]
        v = self.v; ids = list(v.m["^"])
        for f in S.fonemas(texto):
            if f in v.m: ids += v.m[f] + v.m["_"]
        ids += v.m["$"]; inf = v.cfg["inference"]
        esc = [variante["ns"] if variante["ns"] is not None else inf["noise_scale"], inf["length_scale"] * lento * variante["len"],
               variante["nw"] if variante["nw"] is not None else inf["noise_w"]]
        r = v.sess.run(None, {"input": np.array([ids], dtype=np.int64), "input_lengths": np.array([len(ids)], dtype=np.int64),
                              "scales": np.array(esc, dtype=np.float32)})
        return recortar(np.squeeze(r[0]).astype(np.float32), self.sr)


def escribir_wav(a, sr, ruta):
    with wave.open(str(ruta), "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((np.clip(a, -1, 1) * 32767).astype(np.int16).tobytes())


def guardar_ogg(a, sr, ruta): S.guardar(a, sr, ruta)


def guardar_m4a(a, sr, ruta):
    with tempfile.NamedTemporaryFile(suffix=".wav") as t:
        escribir_wav(a, sr, t.name)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", t.name, "-ac", "1", "-c:a", "aac", "-b:a", "48k", "-movflags", "+faststart", str(ruta)], check=True)


def reconocer(rutas, hilos=4):
    """{ruta: fonemas IPA} con el reconocedor local (proceso aparte con ~/.owee-asr)."""
    with tempfile.TemporaryDirectory() as d:
        lista, sal = pathlib.Path(d) / "l.txt", pathlib.Path(d) / "s.json"
        lista.write_text("\n".join(map(str, rutas)), encoding="utf8")
        r = subprocess.run([str(ASR_PY), str(aqui / "reconocer_fonemas.py"), str(lista), str(sal), str(hilos)], capture_output=True, text=True,
                           env={**__import__("os").environ, "HF_HUB_OFFLINE": "1"})
        if r.returncode: raise RuntimeError("falló el reconocedor: " + r.stderr[-300:])
        return json.loads(sal.read_text(encoding="utf8"))


def elegir(loc, textos, tomas=4, tipo="palabra", hilos=4, factor=1.0):
    """Para cada texto genera `tomas` variantes, las reconoce y devuelve {texto: dict(audio, puntaje, errores, variante)} con la mejor.
    La primera variante gana los empates (es la más natural)."""
    vs = VARIANTES[:max(1, min(tomas, len(VARIANTES)))]; lento = LENTO.get(tipo, 1.0) * factor
    with tempfile.TemporaryDirectory() as d:
        d = pathlib.Path(d); cand = {}
        for i, t in enumerate(textos):
            for j, v in enumerate(vs):
                try: a = loc.toma(t, v, lento)
                except ValueError: continue
                ruta = d / f"{i}_{j}.wav"; escribir_wav(a, loc.sr, ruta); cand[(i, j)] = (ruta, a)
        oido = reconocer([c[0] for c in cand.values()], hilos) if cand else {}
        mejor = {}
        for (i, j), (ruta, a) in cand.items():
            p, ops = F.puntuar(textos[i], oido.get(str(ruta), ""))
            if i not in mejor or p > mejor[i]["puntaje"] + 1e-9:
                mejor[i] = dict(audio=a, puntaje=p, errores=ops, variante=j)
    return {textos[i]: m for i, m in mejor.items()}
