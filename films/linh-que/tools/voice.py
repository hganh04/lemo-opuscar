"""picks.json + out/takes -> voice/<id>.wav (48 kHz mono), voice/dur.json, voice/lips.json (24 per second: o openness, b brightness).
voice.py [picks.json] [r1,r2]: only these lines; the others keep the wav, length and lips they have (the takes are not in git).
A pick is a take name; "a6.0-1#2" is the third utterance in it, "#2-3" the third and fourth, "x~0.3" shortens inner pauses to 0.3 s, a number is a pause in seconds."""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, stft
import os; B = Path(__file__).resolve().parents[1]; H = Path(os.environ["FILM"]).resolve(); SR = 48000; (H/"voice").mkdir(exist_ok=True)
hp = lambda x, f: sosfilt(butter(2, f, "high", fs=SR, output="sos"), x)
bp = lambda x, a, b: sosfilt(butter(2, [a, b], "band", fs=SR, output="sos"), x)
def utt(x, gap=.12):
    hop = SR//100; r = np.sqrt(np.mean(x[:len(x)//hop*hop].reshape(-1, hop)**2, axis=1)); on = np.flatnonzero(r > .02*r.max()); c = np.flatnonzero(np.diff(on) > gap*100)
    return [(on[a]*hop, (on[b]+1)*hop) for a, b in zip(np.r_[0, c+1], np.r_[c, len(on)-1])]
def fade(x, n=SR//100): x = x.copy(); n = min(n, len(x)//4); x[:n] *= np.linspace(0, 1, n); x[-n:] *= np.linspace(1, 0, n); return x
def clip(name):
    name, _, long = name.partition("~"); take, _, nth = name.partition("#")
    x, sr = sf.read(H/"out/takes"/f"{take}.wav", dtype="float64"); assert sr == SR; u = utt(x)
    if nth: i, _, j = nth.partition("-"); u = u[int(i):int(j or i)+1]
    if long:
        k = int(float(long)*SR); y = []; 
        for i, (a, b) in enumerate(u):
            y.append(fade(x[max(0, a-SR//50):b+SR//30]));
            if i+1 < len(u): y.append(np.zeros(max(0, min(k, u[i+1][0]-b)-SR//50-SR//30)))
        x = np.concatenate(y)
    else: x = fade(x[max(0, u[0][0]-SR//50):u[-1][1]+SR//25])
    v = np.abs(x) > .05*np.abs(x).max(); return x*(.1/np.sqrt(np.mean(x[v]**2)+1e-12))
TEMPO = {"linh": 1.12, "khoa": 1.1, "minh": 1.1, "thay": 1.08, "narrator": 1.08, "ship": 1.1, "vy": 1.1, "sep": 1.12, "khach": 1.1, "tam": 1.1, "bv": 1.08, "doi": 1.08, "thu": 1.06, "ben": 1.04, "carter": 1.06, "be": 1.05, "app": 1.1, "trum": 1.0, "xuong": 1.1, "tu": 1.08, "dau": 1.1, "bup": 1.0, "mat": 1.05, "me": 1.08, "ghiam": 1.0, "xba": 1.06, "ba": 1.06, "me2": 1.06, "nam": 1.08, "co": 1.06, "bn": 1.06, "can": 1.08, "dn": 1.12, "dn2": 1.12, "dn3": 1.14, "toa": 1.06, "doi": 1.08, "bhn": 1.06, "kieu": 1.08, "bong": 1.08, "ti": 1.1, "kid": 1.06, "phu": 1.06, "ghe": 1.1, "chu": 1.08, "sau": 1.1}
LT = {**{}, **(json.loads((H/"tempo.json").read_text()) if (H/"tempo.json").exists() else {})}   # per line, when one take drags
def tempo(x, k): p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={k}", "-f", "f64le", "-"], input=x.astype("<f8").tobytes(), capture_output=True, check=True); return np.frombuffer(p.stdout, "<f8").copy()
def giant(y, k=.84, low=.28):   # a chest the size of a hill: three semitones down with its formants, a doubled octave below, a little stone around it
    P = lambda x, k: subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"asetrate={int(SR*k)},aresample={SR},atempo={1/k:.5f}", "-f", "f64le", "-"], input=x.astype("<f8").tobytes(), capture_output=True, check=True).stdout
    a = np.frombuffer(P(y, k), "<f8"); b = np.frombuffer(P(y, .5), "<f8"); n = min(len(a), len(b)); a, b = a[:n], b[:n]; return a + low*bp(b, 40, 700)
def cold(y):   # the same girl a shade lower, with a second voice just behind her
    P = lambda x, k: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"asetrate={int(SR*k)},aresample={SR},atempo={1/k:.5f}", "-f", "f64le", "-"], input=x.astype("<f8").tobytes(), capture_output=True, check=True).stdout, "<f8")
    a = P(y, .93); b = P(y, .8); d = int(.022*SR); n = min(len(a), len(b)); a, b = a[:n].copy(), b[:n]; a[d:] += .22*bp(b, 120, 2600)[:n-d]; return a
shift = lambda x, k, f="": np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"rubberband=pitch={k}{f}", "-f", "f64le", "-"], input=np.asarray(x).astype("<f8").tobytes(), capture_output=True, check=True).stdout, "<f8").copy()
def mask(y):   # the narrator behind the mask of the Boss: lower, darker, an octave of breath under it, close walls. Tune it so that a sharp ear can still know him
    a = shift(y, .86); b = shift(y, .5); n = min(len(a), len(b)); a, b = a[:n], b[:n]; a = a*.72+.42*bp(a, 90, 900)+.2*bp(b, 40, 420); z = np.concatenate([a, np.zeros(SR//8)]); w = z.copy()
    for ms, g in ((7, .16), (13, .1), (23, .07)): d = int(ms*SR/1000); w[d:] += g*bp(z, 150, 2400)[:-d]
    return w
def fx(y, k):
    if k == "old": return shift(y, .93, ":formant=preserved")*.8+.2*bp(shift(y, .93), 90, 700)[:len(y)] if len(shift(y, .93)) == len(y) else shift(y, .93, ":formant=preserved")   # three years older: a semitone and more down, the same mouth
    if k == "bone":   # a voice with no flesh round it: two short hollow echoes, a little wood
        z = np.concatenate([y, np.zeros(SR//6)]); w = .82*z
        for ms, g in ((9, .34), (17, .2), (41, .12), (83, .07)): d = int(ms*SR/1000); w[d:] += g*bp(z, 380, 2600)[:-d]
        return w
    if k == "phone": z = bp(np.tanh(2.2*bp(y, 330, 3100)/(np.abs(y).max()+1e-9)), 330, 3100); return z
    if k == "radio": z = bp(np.tanh(2.6*bp(y, 420, 2900)/(np.abs(y).max()+1e-9)), 420, 2900); return z+.012*np.random.default_rng(4).standard_normal(len(z))*np.abs(z).max()
    if k == "horn":   # a loudspeaker on a pole over an empty field: narrow, a little broken, its echo comes back twice
        z = bp(np.tanh(2.0*bp(y, 300, 3600)/(np.abs(y).max()+1e-9)), 260, 3600); z = np.concatenate([z, np.zeros(int(.42*SR))]); w = z.copy()
        for ms, g in ((165, .2), (330, .09)): d = int(ms*SR/1000); w[d:] += g*bp(z, 400, 2200)[:-d]
        return w
    return y
lines = {l["id"]: l for l in json.loads((H/"lines.json").read_text("utf-8"))}; only = set(filter(None, (sys.argv[2] if len(sys.argv) > 2 else "").split(","))); keep = lambda f: json.loads((H/"voice"/f).read_text("utf-8")) if only else {}; dur, lips = keep("dur.json"), keep("lips.json")
PK = json.loads((H/(sys.argv[1] if len(sys.argv) > 1 else "picks.json")).read_text("utf-8"))
for lid, picks in PK.items():
    if only and lid not in only: continue
    y = np.concatenate([np.zeros(int(p*SR)) if not isinstance(p, str) else clip(p) for p in picks]); w = lines[lid]["who"]; src = lines[lid].get("copy"); w0 = lines.get(src, lines[lid])["who"]; y = tempo(hp(y, 75), LT.get(lid, TEMPO.get(w0, 1.05)))
    if w == "dn2": y = shift(y, 1.1, ":formant=preserved")   # three women, one reading voice: the second higher, the third higher and thinner
    if w == "dn3": y = shift(y, 1.17)
    if w == "me2": y = shift(y, .94, ":formant=preserved")
    if w == "kid": y = shift(y, 1.04)
    if w == "phu": y = shift(y, 1.5, ":formant=preserved")
    y = fx(y, lines[lid].get("fx"))
    if w == "troi": y = giant(y)
    if w == "ben": y = giant(y, .93, .12)   # a tower, but every word must be heard
    if w == "yen": d = int(.031*SR); z = hp(y, 700); y = y.copy(); y[d:] += .2*z[:-d]; y[2*d:] += .1*z[:-2*d]   # a voice with a little room left in it
    y /= (np.abs(y).max()+1e-9)/.92; sf.write(H/"voice"/f"{lid}.wav", y, SR, subtype="PCM_16"); dur[lid] = round(len(y)/SR, 3)
    f, _, Z = stft(y, SR, nperseg=2400, noverlap=400, nfft=4096); m = np.abs(Z); r = np.sqrt((m**2).sum(0)); p = np.percentile(r, 93)+1e-9; c = (m*f[:, None]).sum(0)/(m.sum(0)+1e-9)
    lips[lid] = {"o": [round(float(np.clip((v/p-.1)/.8, 0, 1)), 2) for v in r], "b": [round(float(np.clip((v-900)/2600, 0, 1)), 2) for v in c]}
json.dump(dur, open(H/"voice/dur.json", "w"), indent=0); json.dump(lips, open(H/"voice/lips.json", "w")); print(len(dur), "lines", round(sum(dur.values()), 1), "s")
