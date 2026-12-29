"""mus.py — shared by the seven scores: the timeline of the episode, a comping helper, chip voices, a mix-down. FILM=<episode folder>"""
import json, os
from band import *
from band import S as SAMP
FILM = Path(os.environ["FILM"]).resolve(); E = json.load(open(FILM/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2)); USEDI = set()
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(FILM/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
_note, _hit = note, hit
def kalim(m, d, v): t = T(max(d, .9)+.3); f = float(mf(m)); return (np.sin(2*np.pi*f*t)*np.exp(-t/.42)+.32*np.sin(2*np.pi*2.0*f*t)*np.exp(-t/.16)+.2*np.sin(2*np.pi*5.4*f*t)*np.exp(-t/.05)+.25*lp(rng.standard_normal(len(t)), 1800)*np.exp(-t/.006))*np.clip(t/.0015, 0, 1)*np.clip((t[-1]-t)/.05, 0, 1)*v*.62   # a tine, its thumb, its box
def tbell(m, d, v): t = T(d+.6); f = float(mf(m)); return sum(a*np.sin(2*np.pi*f*k*t)*np.exp(-t/tt) for k, a, tt in ((1, .5, 1.6), (2, .8, 1.2), (3, .45, .8), (4.2, .35, .5), (5.4, .2, .3), (.5, .4, 2.)))*np.clip((t[-1]-t)/.3, 0, 1)*v*.4
def mbox(m, d, v): t = T(d+.9); f = float(mf(m)); return (np.sin(2*np.pi*f*t)*np.exp(-t/.5)+.4*np.sin(2*np.pi*3.01*f*t)*np.exp(-t/.12)+.15*np.sin(2*np.pi*7.2*f*t)*np.exp(-t/.03))*np.clip((t[-1]-t)/.1, 0, 1)*v*.5
SUBST = {"kalimba": kalim, "tubular_bells": tbell, "music_box": mbox, "honky_tonk": lambda m, d, v: note("upright", m, d, v)+.5*np.roll(note("upright", m, d, v), 260), "banjo": lambda m, d, v: pl("banjo", m, d, v), "ukulele": lambda m, d, v: pl("nylon_guitar", m, d, v), "guitar_nylon": lambda m, d, v: pl("nylon_guitar", m, d, v)}   # what cannot be downloaded here is synthesised
def note(i, m, d, v=.8, a=0.):
    if i in SUBST: return SUBST[i](m, d, v)
    USEDI.add(i); return _note(i, m, d, v, a)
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
