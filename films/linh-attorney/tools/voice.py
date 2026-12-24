"""picks.json + out/takes -> voice/<id>.wav (48 kHz mono), voice/dur.json, voice/lips.json (24 per second: o openness, b brightness).
A pick is a take name; "a6.0-1#2" is the third utterance in it, "#2-3" the third and fourth, "x~0.3" shortens inner pauses to 0.3 s, a number is a pause in seconds."""
import json, subprocess, sys
from pathlib import Path
import numpy as np, soundfile as sf
from scipy.signal import butter, sosfilt, stft
H = Path(__file__).resolve().parents[1]; SR = 48000; (H/"voice").mkdir(exist_ok=True)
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
TEMPO = {"linh": 1.10, "khoa": 1.08, "minh": 1.08, "thay": 1.08, "narrator": 1.06, "app": 1.03, "troi": 1.0, "ship": 1.06}   # a sitcom talks fast
LT = {**{}, **(json.loads((H/"tempo.json").read_text()) if (H/"tempo.json").exists() else {})}   # per line, when one take drags
def tempo(x, k): p = subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"atempo={k}", "-f", "f64le", "-"], input=x.astype("<f8").tobytes(), capture_output=True, check=True); return np.frombuffer(p.stdout, "<f8").copy()
def giant(y):   # a chest the size of a hill: three semitones down with its formants, a doubled octave below, a little stone around it
    P = lambda x, k: subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"asetrate={int(SR*k)},aresample={SR},atempo={1/k:.5f}", "-f", "f64le", "-"], input=x.astype("<f8").tobytes(), capture_output=True, check=True).stdout
    a = np.frombuffer(P(y, .84), "<f8"); b = np.frombuffer(P(y, .5), "<f8"); n = min(len(a), len(b)); a, b = a[:n], b[:n]; return a + .28*bp(b, 40, 700)
def cold(y):   # the same girl a shade lower, with a second voice just behind her
    P = lambda x, k: np.frombuffer(subprocess.run(["ffmpeg", "-v", "error", "-f", "f64le", "-ar", str(SR), "-ac", "1", "-i", "-", "-af", f"asetrate={int(SR*k)},aresample={SR},atempo={1/k:.5f}", "-f", "f64le", "-"], input=x.astype("<f8").tobytes(), capture_output=True, check=True).stdout, "<f8")
    a = P(y, .93); b = P(y, .8); d = int(.022*SR); n = min(len(a), len(b)); a, b = a[:n].copy(), b[:n]; a[d:] += .22*bp(b, 120, 2600)[:n-d]; return a
lines = {l["id"]: l for l in json.loads((H/"lines.json").read_text("utf-8"))}; dur, lips = {}, {}
for lid, picks in json.loads((H/(sys.argv[1] if len(sys.argv) > 1 else "picks.json")).read_text("utf-8")).items():
    y = np.concatenate([np.zeros(int(p*SR)) if not isinstance(p, str) else clip(p) for p in picks]); w = lines[lid]["who"]; y = tempo(hp(y, 75), LT.get(lid, TEMPO.get(w, 1.05)))
    if w == "troi": y = giant(y)
    if w == "linh2": y = cold(y)
    if lid == "a1": y = .35*y + 1.1*sosfilt(butter(2, 1900, "low", fs=SR, output="sos"), y)   # heard through a door
    if lid == "e3": z = bp(y/(np.abs(y).max()+1e-9), 480, 4200); y = .75*np.tanh(3.2*z) + .3*y   # through a loudhailer
    if lines[lid]["who"] == "app": y = bp(y, 320, 5200)
    y /= (np.abs(y).max()+1e-9)/.92; sf.write(H/"voice"/f"{lid}.wav", y, SR, subtype="PCM_16"); dur[lid] = round(len(y)/SR, 3)
    f, _, Z = stft(y, SR, nperseg=2400, noverlap=400, nfft=4096); m = np.abs(Z); r = np.sqrt((m**2).sum(0)); p = np.percentile(r, 93)+1e-9; c = (m*f[:, None]).sum(0)/(m.sum(0)+1e-9)
    lips[lid] = {"o": [round(float(np.clip((v/p-.1)/.8, 0, 1)), 2) for v in r], "b": [round(float(np.clip((v-900)/2600, 0, 1)), 2) for v in c]}
json.dump(dur, open(H/"voice/dur.json", "w"), indent=0); json.dump(lips, open(H/"voice/lips.json", "w")); print(len(dur), "lines", round(sum(dur.values()), 1), "s")
