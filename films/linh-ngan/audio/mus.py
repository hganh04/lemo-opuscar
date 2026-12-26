"""mus.py — shared by the seven scores: the timeline of the episode, a comping helper, chip voices, a mix-down. FILM=<episode folder>"""
import json, os
from band import *
from band import S as SAMP
FILM = Path(os.environ["FILM"]).resolve(); E = json.load(open(FILM/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2)); USEDI = set()
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(FILM/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
_note, _hit = note, hit
def note(i, m, d, v=.8, a=0.): USEDI.add(i); return _note(i, m, d, v, a)
def hit(i, n=None, v=.8, d=None): USEDI.add(i); return _hit(i, n, v, d)
def seq(c, f, notes, g=.5, pan=0., t0=0., per=None, end=None, sw=0.):   # notes: (beat, pitch, beats); f(pitch, seconds) -> sound; per: length of the loop; sw: swing of the off-beat eighths
    end = c.n if end is None else end; x = t0
    while x < end-1e-6:
        for q, m, d in notes:
            qq = q+(sw if abs((q % 1)-.5) < .01 else 0)
            if x+qq < end-.05:
                for mm in (m if isinstance(m, (tuple, list)) else (m,)): c.p(f(mm, min(d, end-x-qq)*c.b), x+qq, g, pan)
        if not per: break
        x += per
def pulse(d, m, v=1., w=.5, vib=0., dc=.25, s=.5):   # a chip voice
    n = int((d+.03)*SR); t = np.arange(n)/SR; f = mf(m+vib*np.clip((t-.15)/.1, 0, 1)*np.sin(2*np.pi*6*t)); p = np.cumsum(f*np.ones(n))/SR; return lp(np.where(p % 1 < w, 1., -1.), 9000)*(s+(1-s)*np.exp(-t/dc))*np.clip((d+.02-t)/.02, 0, 1)*np.clip(t/.002, 0, 1)*v*.5
def tri(d, m, v=1.): n = int((d+.03)*SR); t = np.arange(n)/SR; p = float(mf(m))*t % 1; return np.round((4*np.abs(p-.5)-1)*7)/7*np.clip((d+.02-t)/.02, 0, 1)*v
def nois(d=.08, v=1., f=9000): n = int(d*SR); k = max(1, int(SR/f/1.0)); x = np.repeat(rng.standard_normal(n//k+2), k)[:n]; return np.sign(x)*np.exp(-np.arange(n)/SR/(d*.3))*v*.6
def done(M):
    import soundfile as sf
    k = int(.12*SR); M[-k:] *= np.linspace(1, 0, k)[:, None]; M = M/max(1, np.abs(M).max()/.97); (FILM/"out").mkdir(exist_ok=True); sf.write(FILM/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB"); (FILM/"out/instr_credits.txt").write_text("\n".join(SAMP.credits(sorted(USEDI))) if USEDI else "Nhạc tổng hợp hoàn toàn bằng mã, không dùng mẫu. / Fully synthesised, no samples.")
