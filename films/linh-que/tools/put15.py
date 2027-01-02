"""put15.py t15 … [name=seed[:utterance] …]: every en3 part of a line becomes the native reading in the character's own voice: take <id>.<part>-en.wav; picks.json points to it.
  put15.py t15 t16 linh-red-herring=2 vy-under-duress=1:-2 linh-time-bar=1:4+5   (4+5: from the fifth utterance to the sixth)"""
import json, os, sys, subprocess, numpy as np, soundfile as sf
from pathlib import Path
A = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path.insert(0, str(Path(__file__).parent)); from timbre import convert
B = Path(__file__).resolve().parents[1]; O = Path(os.environ["WORK"])/"en15"; CH = dict(a.split("=") for a in A if "=" in a); P0 = json.loads((B/"audio/en15.json").read_text()) if (B/"audio/en15.json").exists() else {}; P0.update(CH); (B/"audio/en15.json").write_text(json.dumps(P0, indent=0))
def cut(src, voice, out, nth=(-1, -1)):
    y, sr = sf.read(src); n = sr//50; e = np.array([np.sqrt((y[j:j+n]**2).mean()) for j in range(0, len(y)-n, n)]); on = np.flatnonzero(e > max(.012, .04*e.max())); g = np.flatnonzero(np.diff(on) > 11); st = [on[0]]+[on[i+1] for i in g]; en = [on[i] for i in g]+[on[-1]]
    i, j = nth; a, b = st[i], en[j]; full = O/f"full-{src.stem}-{voice}.wav"; full.exists() or convert(str(src), str(B/f"cast/{voice}.flac"), str(full)); z, r = sf.read(full); z = z[int(max(0, (a-3)*n)/sr*r):int((b+6)*n/sr*r)].copy(); k = r//100; z[:k] *= np.linspace(0, 1, k); z[-k:] *= np.linspace(1, 0, k); sf.write(out, z, r, subtype="PCM_24"); return len(z)/r, len(st)
for f in [a for a in A if "=" not in a]:
    P = B/f/"picks.json"; pk = json.load(open(P)) if P.exists() else {}
    for l in json.load(open(B/f/"lines.json")):
        w = l["who"]; ps = l.get("parts", [])
        for i, p in enumerate(ps):
            if not p.startswith("en3"): continue
            name = "linh-shout" if len(ps) == 1 else f"{w}-{p[4:].lower().strip(' .!').replace(' ', '-')}"; s, _, u = P0.get(name, "1").partition(":"); d = cut(O/f"{name}-{s}.wav", w, B/f/f"out/takes/{l['id']}.{i}-en.wav", tuple(int(x) for x in u.split('+')) if '+' in u else (int(u or -1),)*2); print(f, l["id"], name, "%.2fs of %d" % d)
