"""putenglish.py [tNN …]: last clean utterance of every native English term -> the character's voice -> take <id>.<part>-en.wav, and picks.json points to it."""
import json, os, re, sys, numpy as np, soundfile as sf
from pathlib import Path
sys.argv, A = sys.argv[:1], sys.argv[1:]; sys.path.insert(0, str(Path(__file__).parent)); from timbre import convert
B = Path(__file__).resolve().parents[1]; O = Path(os.environ["WORK"])/"en"; K = {"linh": "f", "thay": "m", "minh": "y", "vy": "v"}
for f in A:
    P = B/f/"picks.json"; pk = json.load(open(P))
    for l in json.load(open(B/f/"lines.json")):
        for i, p in enumerate(l.get("parts", [])):
            if not p.startswith("en3"): continue
            t = p[4:].lower().strip(" .").replace(" ", "-"); s = O/f"{t}-{K[l['who']]}-1.wav"; y, sr = sf.read(s); n = sr//50
            e = np.array([np.sqrt((y[j:j+n]**2).mean()) for j in range(0, len(y)-n, n)]); on = np.flatnonzero(e > .012); g = np.flatnonzero(np.diff(on) > 11); a = on[g[-1]+1] if len(g) else on[0]
            c = y[max(0, (a-3)*n):(on[-1]+5)*n]; tmp = O/"cut.wav"; sf.write(tmp, c, sr); out = B/f/f"out/takes/{l['id']}.{i}-en.wav"; full = O/"full.wav"; convert(str(s), str(B/f"cast/{l['who']}.flac"), str(full))
            z, r2 = sf.read(full); z = z[int(max(0, (a-3)*n)/sr*r2):int((on[-1]+5)*n/sr*r2)]; k = r2//100; z[:k] *= np.linspace(0, 1, k); z[-k:] *= np.linspace(1, 0, k); sf.write(out, z, r2, subtype="PCM_24")
            q = pk[l["id"]]; j = [x for x, v in enumerate(q) if isinstance(v, str) and v.startswith(f"{l['id']}.{i}-")][0]; q[j] = f"{l['id']}.{i}-en"; print(f, l["who"], t, f"{len(z)/r2:.2f}s")
    json.dump(pk, open(P, "w"), ensure_ascii=False)
