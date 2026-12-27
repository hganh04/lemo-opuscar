"""enhead.py <film> <id>:<take>:<seconds> …: a new English term in front of an old Vietnamese line whose takes are gone. The take goes through the film's voice.py, the old recording is kept from <seconds> on; dur, lips and words follow."""
import json, os, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import stft
F = Path(__file__).resolve().parents[2]; H = F/sys.argv[1]; V = H/"voice"; T = H/"tools"; J = [a.split(":") for a in sys.argv[2:]]; old = {i: sf.read(V/f"{i}.wav") for i, _, _ in J}; js = {k: json.loads((V/f"{k}.json").read_text("utf-8")) for k in ("dur", "lips", "words")}
(H/"out").mkdir(exist_ok=True); (H/"out/new.json").write_text(json.dumps({i: [t] for i, t, _ in J})); subprocess.run([str(F.parent/".venv/bin/python"), str(T/"voice.py"), "out/new.json"], check=True)
P = json.loads((H/"picks.json").read_text("utf-8")); lev = lambda x: np.sqrt((x[np.abs(x) > .05*np.abs(x).max()]**2).mean())
for i, t, a in J:
    e, sr = sf.read(V/f"{i}.wav"); o, _ = old[i]; o = o[int(float(a)*sr):].copy(); k = sr//100; o[:k] *= np.linspace(0, 1, k); y = np.concatenate([e*lev(o)/lev(e), np.zeros(int(.05*sr)), o]); y /= np.abs(y).max()/.92; sf.write(V/f"{i}.wav", y, sr, subtype="PCM_16")
    f, _, Z = stft(y, sr, nperseg=2400, noverlap=400, nfft=4096); m = np.abs(Z); r = np.sqrt((m**2).sum(0)); p = np.percentile(r, 93)+1e-9; c = (m*f[:, None]).sum(0)/(m.sum(0)+1e-9)
    js["dur"][i] = round(len(y)/sr, 3); js["lips"][i] = {"o": [round(float(np.clip((v/p-.1)/.8, 0, 1)), 2) for v in r], "b": [round(float(np.clip((v-900)/2600, 0, 1)), 2) for v in c]}; js["words"].pop(i, None); q = P[i]; q[0] = t; print(i, js["dur"][i], "s, English", round(len(e)/sr, 2))
for k in js: (V/f"{k}.json").write_text(json.dumps(js[k], ensure_ascii=False, **({"indent": 0} if k == "dur" else {})), "utf-8")
(H/"picks.json").write_text(json.dumps(P, ensure_ascii=False, indent=1), "utf-8"); subprocess.run([os.environ["TTSPY"], str(T/"words.py"), os.environ["WORK"]+"/tts/wm", *[j[0] for j in J]], check=True, stderr=subprocess.DEVNULL)
