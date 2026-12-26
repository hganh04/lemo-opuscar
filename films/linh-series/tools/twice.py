"""twice.py <film dir> …: does a line say its English term twice in a row? Compares the sound with itself (MFCC), because a speech recogniser quietly drops a repeated phrase: it did not see the known fault.
Prints every line with English in it whose best repeat is close; 0 is the same sound. The known fault gives .33, sound lines .6 and more. Listen to what it prints.
Two readings of one term less than .2 s apart pass putenglish.py as one (episode 1, "execute the agreement", 26 December 2026)."""
import json, sys; from pathlib import Path
import librosa, numpy as np, soundfile as sf
LIM = .45; R = []
for H in map(Path, sys.argv[1:]):
    for l in json.loads((H/"lines.json").read_text("utf-8")):
        f = H/"voice"/f"{l['id']}.wav"
        if not f.exists() or not (l.get("en") or any(p.startswith("en") for p in l.get("parts", []))): continue
        y, sr = sf.read(f, dtype="float32"); y = librosa.resample(y, orig_sr=sr, target_sr=16000); M = librosa.feature.mfcc(y=y, sr=16000, n_mfcc=14, hop_length=160, n_fft=512)[1:]; e = librosa.feature.rms(y=y, hop_length=160, frame_length=512)[0]; v = e > .04*e.max()
        M = (M-M[:, v].mean(1, keepdims=True))/(M[:, v].std(1, keepdims=True)+1e-6); n = min(M.shape[1], len(v)); best = (9., 0, 0)
        for L in range(35, 170, 5):              # length of the phrase, 10 ms a step
            for lag in range(L, min(n-L, L+45)+1, 5):   # the second reading starts right after the first, or up to .45 s later
                for a in range(0, n-lag-L+1, 5):
                    if v[a:a+L].mean() < .8 or v[a+lag:a+lag+L].mean() < .8: continue
                    A, B = M[:, a:a+L], M[:, a+lag:a+lag+L]; d = 1-float((A*B).sum()/np.sqrt((A*A).sum()*(B*B).sum()))
                    if d < best[0]: best = (d, a/100, L/100, lag/100)
        R.append((best[0], H.name, l["id"], best[1:], " ".join(p.split(":", 1)[1] for p in l.get("parts", [])) or l["say"]))
R.sort(); [print(f"{'TWICE?' if d < LIM else '      '} {d:.2f} {h} {i} {b} {t[:70]}") for d, h, i, b, t in R if d < LIM or "-v" in sys.argv or (d, h) in [(x[0], x[1]) for x in R[:6]]]; print(len(R), "lines with English,", sum(d < LIM for d, *_ in R), "to listen to")
