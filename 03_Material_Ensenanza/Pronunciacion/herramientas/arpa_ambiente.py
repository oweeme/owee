#!/usr/bin/env python3
"""Arpa ambiental para las narraciones de Owee (sin librerias externas: solo numpy + ffmpeg).

Sintetiza cuerdas pulsadas (Karplus-Strong) en escala pentatonica con arpegios lentos y reverberacion suave,
y la mezcla bajo una narracion para dar una lectura tranquila.

  ~/.duno-tts/venv/bin/python arpa_ambiente.py NARRACION.ogg [--volumen 0.22] [--semilla N]
Reescribe NARRACION.ogg (y .m4a si existe) con la narracion + arpa."""
import argparse, subprocess, pathlib, tempfile, wave
import numpy as np

SR = 22050
# escala pentatonica menor de La (A3..A5): calma, sin tension
NOTAS = [220.0, 261.63, 293.66, 329.63, 392.0, 440.0, 523.25, 587.33, 659.25, 783.99, 880.0]

def cuerda(f, dur, rng):
    n = int(SR * dur)
    N = int(SR / f)
    buf = rng.uniform(-1, 1, N)
    buf -= buf.mean()
    out = np.zeros(n)
    amort = 0.9965
    for i in range(n):
        j = i % N
        nuevo = amort * 0.5 * (buf[j] + buf[(j + 1) % N])
        out[i] = buf[j]
        buf[j] = nuevo
    env = np.exp(-np.arange(n) / (SR * dur * 0.45))
    return out * env

def pista(dur_s, semilla=1):
    rng = np.random.default_rng(semilla)
    total = int(SR * (dur_s + 4))
    y = np.zeros(total)
    t = 0.0
    idx = 4
    while t < dur_s + 2:
        # arpegio lento: sube o baja de uno a dos grados
        idx = int(np.clip(idx + rng.choice([-2, -1, -1, 1, 1, 2]), 0, len(NOTAS) - 1))
        f = NOTAS[idx]
        nota = cuerda(f, 3.2, rng)
        a = int(t * SR)
        b = min(total, a + len(nota))
        y[a:b] += nota[: b - a] * rng.uniform(0.6, 1.0)
        t += rng.choice([0.9, 1.2, 1.2, 1.8])
        if rng.random() < 0.25:  # acorde suave: quinta debajo
            g = cuerda(f / 1.5, 3.4, rng)
            b2 = min(total, a + len(g))
            y[a:b2] += g[: b2 - a] * 0.45
    # reverberacion simple con ecos amortiguados
    for ret, g in [(0.083, 0.35), (0.17, 0.25), (0.29, 0.18), (0.47, 0.12)]:
        d = int(ret * SR)
        y[d:] += y[:-d] * g
    y /= max(1e-9, np.abs(y).max())
    fade = int(SR * 2.5)
    y[:fade] *= np.linspace(0, 1, fade)
    y[-fade:] *= np.linspace(1, 0, fade)
    return y

def mezclar(narr, volumen, semilla):
    narr = pathlib.Path(narr)
    dur = float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(narr)]).decode().strip())
    y = pista(dur, semilla)
    with tempfile.TemporaryDirectory() as d:
        w = pathlib.Path(d) / "arpa.wav"
        with wave.open(str(w), "wb") as f:
            f.setnchannels(1); f.setsampwidth(2); f.setframerate(SR)
            f.writeframes((y * 32000).astype(np.int16).tobytes())
        salida = pathlib.Path(d) / "mezcla.ogg"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(narr), "-i", str(w), "-filter_complex",
            f"[1:a]volume={volumen},apad[a];[0:a][a]amix=inputs=2:duration=first:normalize=0[o]", "-map", "[o]", "-c:a", "libvorbis", "-q:a", "5", str(salida)], check=True)
        narr.write_bytes(salida.read_bytes())
        m4a = narr.with_suffix(".m4a")
        if m4a.exists():
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(narr), "-c:a", "aac", "-b:a", "96k", str(m4a)], check=True)
    print(f"arpa mezclada: {narr.name} ({dur:.1f} s)")

if __name__ == "__main__":
    ap = argparse.ArgumentParser()
    ap.add_argument("narracion")
    ap.add_argument("--volumen", type=float, default=0.22)
    ap.add_argument("--semilla", type=int, default=7)
    a = ap.parse_args()
    mezclar(a.narracion, a.volumen, a.semilla)
