"""hear.py <whisper model> <film dir> [take names…]: what a machine hears in every take, next to what was meant. English for the English parts"""
import sys, json, numpy as np, soundfile as sf, librosa; from pathlib import Path
from faster_whisper import WhisperModel
m = WhisperModel(sys.argv[1], device="cpu", compute_type="int8", cpu_threads=2); H = Path(sys.argv[2]); only = sys.argv[3:]; W = {}
for l in json.load(open(H/"lines.json")):
    for i, p in enumerate(l.get("parts", [("en:" if l.get("en") else "vi:")+l.get("say", "")])): W[f"{l['id']}.{i}" if "parts" in l else l["id"]] = p.split(":", 1)
for f in sorted((H/"out/takes").glob("*.wav")):
    n = f.stem; k = n.rsplit("-", 1)[0]
    if only and not any(n.startswith(o) for o in only): continue
    y, sr = sf.read(f, dtype="float32"); z = librosa.resample(y, orig_sr=sr, target_sr=16000); lg, tx = W.get(k, ("vi", "?")); s, _ = m.transcribe(np.pad(z, 4800), language=lg[:2], beam_size=3, condition_on_previous_text=False)
    print(f"{n} {len(y)/sr:.1f}s | {tx} | {' '.join(x.text.strip() for x in s)}", flush=True)
