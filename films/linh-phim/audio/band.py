"""band.py — cues on a beat grid, played by sampled instruments (core/audio/sampler) and synthesised low end. Shared by the episodes."""
import sys, functools
from pathlib import Path
import numpy as np
H = Path(__file__).resolve().parents[1]; LIB = H.parents[1]; sys.path.insert(0, str(LIB)); sys.path.insert(0, str(H/"audio"))
from core.audio import sampler as S
from core.audio import pluck as P
import inst as I
from inst import SR, T, lp, hp, bp, mf, reverb, crash as xcrash
rng = np.random.default_rng(5)
@functools.lru_cache(None)
def note(i, m, d, v=.8, a=0.): return np.asarray(S.note(i, m, d, vel=v, attack=a), float)
@functools.lru_cache(None)
def hit(i, n=None, v=.8, d=None): return np.asarray(S.hit(i, n, vel=v, dur=d), float)
@functools.lru_cache(None)
def pl(p, m, d, v=.8, trem=0): return np.asarray(P.pluck(p, m, d, vel=v, **({"trem": trem} if trem else {})), float)
def sub(d, m, v=1., slide=0, drive=2.2, tau=.55):   # 808: a sine that lands on its note, bent into a few harmonics so that a phone can hear it
    t = T(d+.05); f = mf(m+slide*np.clip(t/d, 0, 1)**2)*(1+1.6*np.exp(-t/.018)); x = np.tanh(drive*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/tau)); return x*np.clip((d+.05-t)/.05, 0, 1)*np.clip(t/.002, 0, 1)*v*.8
def hat(v=1., o=False): return I.hat(v, o)
def riser(d, a=300, b=6000, v=1.):
    n = int(d*SR); x = rng.standard_normal(n); y = np.zeros(n)
    for i in range(0, n, 960): f = a*(b/a)**((i/n)**1.5); s = bp(x[max(0, i-2400):i+960], f*.7, min(f*1.5, 20000)); y[i:i+960] = s[-len(y[i:i+960]):]
    t = np.linspace(0, 1, n); return (y/np.abs(y).max()*t**1.8+.35*np.sin(2*np.pi*np.cumsum(110*(1+3*t**2))/SR)*t**2)*v
def braam(d, ms, v=1.):   # the big low brass chord of a trailer
    n = int((d+.5)*SR); t = np.arange(n)/SR; x = sum(I.saw(I.osc(float(mf(m+dt)), n)+rng.random()) for m in ms for dt in (-.11, 0, .1)); return np.tanh(1.6*I.sweeplp(x/len(ms), 180+2600*np.clip(t/.06, 0, 1)*np.exp(-t/(d*.55))))*np.clip(t/.02, 0, 1)*np.clip((d+.5-t)/.5, 0, 1)*v*.7
rev = lambda x: x[::-1].copy()
class Cue:
    """beats count from t0; .p puts a sound on a beat, .at in seconds after t0"""
    def __init__(s, N, t0, t1, bpm, wet=.18, tau=.4): s.t0, s.t1, s.b, s.N, s.wet, s.tau = t0, t1, 60/bpm, N, wet, tau; s.off = int(max(0, t0-1.)*SR); s.bus = I.Bus(int((t1-t0+4.)*SR)); s.o = t0-s.off/SR; s.n = (t1-t0)/s.b
    def at(s, x, sec, g=1., pan=0.):
        if sec < s.t1-s.t0+.5: s.bus.add(x, s.o+sec, g, pan)
    def p(s, x, beat, g=1., pan=0.): s.at(x, beat*s.b, g, pan)
    def out(s, master, lv=-22., tail=.12, cut=None):   # lv: loudness over the cue; tail: seconds of ring after the cut
        y = s.bus.b; y = y+(reverb(y, 1.6, s.tau)*s.wet if s.wet else 0); k = int((s.o+s.t1-s.t0)*SR); a = int(s.o*SR); r = np.sqrt((y[a:k]**2).mean())+1e-9; y = y*10**(lv/20)/r; e = k+int(tail*SR); f = max(1, int(tail*SR)); y = y[:e].copy(); y[-f:] *= np.linspace(1, 0, min(f, len(y)))[:, None]**1.5; e2 = min(len(master), s.off+len(y)); master[s.off:e2] += y[:e2-s.off]
def groove(c, a, b, kick=(0,), clap=(2,), hats=.5, roll=(), kv=1., cv=.8, hv=.3, per=4, k=None):   # a..b in beats
    x = a
    while x < b-1e-6:
        for q in kick:
            if x+q < b: c.p(k if k is not None else I.kick(1), x+q, kv)
        for q in clap:
            if x+q < b: c.p(I.clap(1), x+q, cv); c.p(hit("claps", None, .7), x+q, cv*.5)
        q = 0
        while hats and q < per-1e-6:
            if x+q < b: c.p(hat(1), x+q, hv*(1 if q % 1 == 0 else .6), .15)
            q += hats
        for (q, n, d) in roll:
            for i in range(n):
                if x+q+i*d < b: c.p(hat(1), x+q+i*d, hv*(.5+.6*i/n), .15)
        x += per
