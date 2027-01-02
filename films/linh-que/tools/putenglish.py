"""putenglish.py tN …: every English part of a line is replaced by the native reading in the character's own voice: take <id>.<part>-en.wav, and picks.json points to it. Whole English lines (t1.b2 …) likewise.
  putenglish.py t1 t2 t3 [name=seed[:utterance] …], e.g. minh-due-date=2 or linh-execute=1:-2"""
import json, os, sys, numpy as np, soundfile as sf
from pathlib import Path
A = sys.argv[1:]; sys.argv = sys.argv[:1]; sys.path.insert(0, str(Path(__file__).parent)); from timbre import convert
B = Path(__file__).resolve().parents[1]; O = Path(os.environ["WORK"])/"en"; CH = dict(a.split("=") for a in A if "=" in a); VOICE = {"sep": "boss"}
def cut(src, voice, out, nth=-1, whole=False):
    y, sr = sf.read(src); n = sr//50; e = np.array([np.sqrt((y[j:j+n]**2).mean()) for j in range(0, len(y)-n, n)]); on = np.flatnonzero(e > max(.012, .04*e.max())); g = np.flatnonzero(np.diff(on) > 11); st = [on[0]]+[on[i+1] for i in g]; en = [on[i] for i in g]+[on[-1]]
    a, b = (st[0], en[-1]) if whole else (st[nth], en[nth]); full = O/f"full-{out.stem}.wav"; convert(str(src), str(B/f"cast/{voice}.flac"), str(full)); z, r2 = sf.read(full); z = z[int(max(0, (a-3)*n)/sr*r2):int((b+6)*n/sr*r2)]; k = r2//100; z[:k] *= np.linspace(0, 1, k); z[-k:] *= np.linspace(1, 0, k); sf.write(out, z, r2, subtype="PCM_24"); return len(z)/r2
for f in [a for a in A if "=" not in a]:
    P = B/f/"picks.json"; pk = json.load(open(P))
    for l in json.load(open(B/f/"lines.json")):
        w = l["who"]; vo = VOICE.get(w, w)
        def src(name): s, _, u = CH.get(name, "1").partition(":"); return O/f"{name}-{s}.wav", int(u or -1)
        line = {"t4.a5": "thay-t3.h3"}.get(f"{f}.{l['id']}", f"{w}-{f}.{l['id']}")
        if (O/f"{line}-1.wav").exists():
            s, _ = src(line); d = cut(s, vo, B/f/f"out/takes/{l['id']}-en.wav", whole=True); pk[l["id"]] = [f"{l['id']}-en~0.35"]; print(f, l["id"], w, f"{d:.2f}s"); continue
        for i, p in enumerate(l.get("parts", [])):
            if not p.startswith("en3"): continue
            name = f"{w}-{p[4:].lower().strip(' .').replace(' ', '-')}"; s, u = src(name); d = cut(s, vo, B/f/f"out/takes/{l['id']}.{i}-en.wav", u); q = pk[l["id"]]; j = [x for x, v in enumerate(q) if isinstance(v, str) and v.startswith(f"{l['id']}.{i}-")][0]; q[j] = f"{l['id']}.{i}-en"; print(f, l["id"], name, f"{d:.2f}s")
    json.dump(pk, open(P, "w"), ensure_ascii=False, indent=0)
# a native reading that sits higher than the character speaks is brought down with its formants kept: name -> semitones
PITCH = {"t4/out/takes/a6.0-en.wav": 0, "t1/out/takes/q1.1-en.wav": -1.3, "t1/out/takes/q2.0-en.wav": -2.5, "t1/out/takes/q2.2-en.wav": -3, "t3/out/takes/q2.0-en.wav": -1.5, "t1/out/takes/b2-en.wav": -1.8, "t1/out/takes/j1-en.wav": -1.2, "t1/out/takes/b3.1-en.wav": -.8, "t1/out/takes/c1.0-en.wav": -.8, "t1/out/takes/h2.1-en.wav": -.8, "t1/out/takes/j2.0-en.wav": -.8, "t2/out/takes/c3.0-en.wav": -.8}
import subprocess
for k, st in PITCH.items():
    if k.split("/")[0] in A and (B/k).exists(): t = str(B/k)+".tmp.wav"; subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", str(B/k), "-af", f"rubberband=pitch={2**(st/12):.5f}:formant=preserved:pitchq=quality", "-ar", "48000", "-c:a", "pcm_s24le", t], check=True); os.replace(t, B/k)
