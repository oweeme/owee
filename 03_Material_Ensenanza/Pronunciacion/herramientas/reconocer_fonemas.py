#!/usr/bin/env python3
"""Reconocedor de fonemas (wav2vec2-xlsr-53-espeak-cv-ft, de Meta; sin ningún servicio externo, corre en tu máquina).
Se ejecuta con el entorno aparte ~/.owee-asr (torch + transformers): ~/.owee-asr/bin/python reconocer_fonemas.py lista.txt salida.json
lista.txt: una ruta de audio por línea (.wav .ogg .m4a). salida.json: {ruta: "fonemas IPA separados por espacios"}."""
import json, subprocess, sys
import numpy as np, torch
from transformers import Wav2Vec2ForCTC, Wav2Vec2Processor
NOMBRE = "facebook/wav2vec2-xlsr-53-espeak-cv-ft"

def leer16k(ruta):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", ruta, "-f", "f32le", "-ac", "1", "-ar", "16000", "-"], capture_output=True, check=True).stdout
    a = np.frombuffer(raw, dtype=np.float32).copy()
    return np.concatenate([np.zeros(4800, np.float32), a / (np.max(np.abs(a)) + 1e-9) * 0.9, np.zeros(4800, np.float32)])

def main():
    rutas = [l.strip() for l in open(sys.argv[1], encoding="utf8") if l.strip()]
    torch.set_num_threads(int(sys.argv[3]) if len(sys.argv) > 3 else 4)
    p = Wav2Vec2Processor.from_pretrained(NOMBRE); m = Wav2Vec2ForCTC.from_pretrained(NOMBRE).eval()
    out = {}
    for i, r in enumerate(rutas, 1):
        try:
            with torch.no_grad():
                out[r] = p.batch_decode(torch.argmax(m(torch.tensor(leer16k(r))[None]).logits, dim=-1))[0]
        except Exception as e:
            out[r] = f"ERROR {e}"
        if i % 200 == 0: print(f"{i}/{len(rutas)}", file=sys.stderr, flush=True)
    json.dump(out, open(sys.argv[2], "w", encoding="utf8"), ensure_ascii=False)

if __name__ == "__main__":
    main()
