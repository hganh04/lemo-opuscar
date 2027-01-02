"""Synthesised instruments for the film (numpy only)."""
import numpy as np
from scipy.signal import butter, sosfilt, lfilter, fftconvolve
SR = 48000; rng = np.random.default_rng(41)
def mf(m): return 440*2**((np.asarray(m, float)-69)/12)
def T(d): return np.arange(int(round(d*SR)))/SR
def lp(x, f, o=2): return sosfilt(butter(o, min(f, SR*.45), "low", fs=SR, output="sos"), x)
def hp(x, f, o=2): return sosfilt(butter(o, f, "high", fs=SR, output="sos"), x)
def bp(x, a, b, o=2): return sosfilt(butter(o, [a, b], "band", fs=SR, output="sos"), x)
def nz(n): return rng.standard_normal(n)
def env(n, d, a=.005, dc=.1, s=.6, r=.08):
    t = np.arange(n)/SR; e = np.where(t < a, t/max(a, 1e-4), s+(1-s)*np.exp(-(t-a)/max(dc, 1e-4))); return e*np.clip(1-(t-d)/r, 0, 1)
saw = lambda p: 2*(p % 1)-1
def osc(f, n): return np.cumsum(np.full(n, f) if np.isscalar(f) or np.ndim(f) == 0 else f)/SR
def sweeplp(x, f, seg=256):   # low-pass whose cutoff follows f
    y = np.zeros(len(x))
    for i in range(0, len(x), seg): y[i:i+seg] = lp(x[max(0, i-2048):i+seg], max(60, f[i]))[-len(x[i:i+seg]):]
    return y
def clar(d, m, v=1., vib=.12):   # hollow reed: odd harmonics, breath, a little scoop
    n = int((d+.12)*SR); t = np.arange(n)/SR; f = mf(m-.7*np.exp(-t/.025)+vib*np.clip((t-.18)/.2, 0, 1)*np.sin(2*np.pi*5.2*t)); p = np.cumsum(f)/SR
    x = sum(np.sin(2*np.pi*k*p)*a for k, a in ((1, 1), (2, .08), (3, .42), (5, .2), (7, .1), (9, .05)))+.03*bp(nz(n), 1500, 6000)
    return lp(x, 4200)*env(n, d, .018, .2, .8, .09)*v*.6
def bassoon(d, m, v=1.):
    n = int((d+.1)*SR); t = np.arange(n)/SR; p = np.cumsum(mf(m-.5*np.exp(-t/.03)))/SR
    return bp(saw(p)*.8+.3*np.sin(4*np.pi*p), 90, 1500)*env(n, d, .015, .1, .7, .08)*v
def ks(d, m, v=1., bright=.5, damp=.996):   # plucked string
    n = int(d*SR); f = float(mf(m)); L = max(4, int(SR/f-.5)); b = lp(nz(L), 1800+6000*bright); x = np.zeros(n); x[:L] = b/np.abs(b).max()
    a = np.zeros(L+2); a[0] = 1; a[L] = -.5*damp; a[L+1] = -.5*damp; y = lfilter([1], a, x); k = min(n, SR//40); y[-k:] *= np.linspace(1, 0, k); return y*v
def pizz(d, m, v=1.): return lp(ks(min(d+.25, .7), m, 1, .25, .982), 2200)*v*1.3+.25*np.sin(2*np.pi*float(mf(m))*T(min(d+.25, .7)))*np.exp(-T(min(d+.25, .7))/.12)*v
def vibes(d, m, v=1.):
    t = T(max(d, .4)+1.); f = float(mf(m)); return (np.sin(2*np.pi*f*t)*np.exp(-t/.8)+.28*np.sin(8*np.pi*f*t)*np.exp(-t/.18)+.08*np.sin(20*np.pi*f*t)*np.exp(-t/.04))*(1+.3*np.sin(2*np.pi*5.4*t))*v
def cel(d, m, v=1.):
    t = T(1.4); f = float(mf(m)); return (np.sin(2*np.pi*f*t)*np.exp(-t/.5)+.35*np.sin(2*np.pi*f*3.01*t)*np.exp(-t/.12)+.15*np.sin(2*np.pi*f*6.3*t)*np.exp(-t/.05))*v
def rhodes(d, m, v=1.):
    n = int((d+.7)*SR); t = np.arange(n)/SR; f = float(mf(m)); return (np.sin(2*np.pi*f*t)*np.exp(-t/1.5)+.3*np.sin(4*np.pi*f*t)*np.exp(-t/.3)+.1*np.sin(14.2*np.pi*f*t)*np.exp(-t/.04))*env(n, d, .003, .2, 1, .3)*v
def brass(d, ms, v=1., open_=3400):
    n = int((d+.16)*SR); t = np.arange(n)/SR; x = sum(saw(osc(float(mf(m+dt)), n)+rng.random()) for m in ms for dt in (-.07, .07)); return sweeplp(x, 350+open_*(1-np.exp(-t/.03))*np.exp(-t/.45))*env(n, d, .02, .25, .65, .12)*v/len(ms)
def bone(d, m0, m1, v=1.):   # trombone slide
    n = int((d+.15)*SR); t = np.arange(n)/SR; p = np.cumsum(mf(m0+(m1-m0)*np.clip(t/d, 0, 1)**1.4+.25*np.sin(2*np.pi*5*t)))/SR; return sweeplp(saw(p), 500+1100*np.exp(-t/.5))*env(n, d, .04, .3, .75, .14)*v
def tuba(d, m, v=1.):
    n = int((d+.08)*SR); t = np.arange(n)/SR; p = np.cumsum(mf(m-.8*np.exp(-t/.02)))/SR; return lp(saw(p)+.6*np.sin(2*np.pi*p), 620)*env(n, d, .018, .1, .65, .06)*v
def bass(d, m, v=1., cut=1000):
    n = int((d+.06)*SR); t = np.arange(n)/SR; p = osc(float(mf(m)), n); return sweeplp(.7*saw(p)+.6*np.sin(2*np.pi*p), cut*(.3+.7*np.exp(-t/.11)))*env(n, d, .004, .15, .55, .05)*v
def arp(d, m, v=1., w=.3, cut=3000):
    n = int((d+.1)*SR); p = osc(float(mf(m)), n); return lp(np.where(p % 1 < w, 1., -1.), cut)*env(n, d, .002, .08, .25, .08)*v
def pad(d, ms, v=1., cut=1500, att=.35):
    n = int((d+.6)*SR); x = sum(saw(osc(float(mf(m+dt)), n)+rng.random()) for m in ms for dt in (-.08, 0, .09)); t = np.arange(n)/SR; return lp(x/len(ms)/3, cut)*np.clip(t/att, 0, 1)*np.clip(1-(t-d)/.55, 0, 1)*v
def trem(d, ms, v=1., rise=0, cut=2600, rate=13):
    n = int(d*SR); t = np.arange(n)/SR; x = sum(saw(np.cumsum(mf(m+dt+rise*t/d))/SR+rng.random()) for m in ms for dt in (-.12, 0, .12)); return lp(x, cut)*(.55+.45*np.sin(2*np.pi*rate*t))*np.clip(t/.08, 0, 1)*np.clip((d-t)/.03, 0, 1)*v/len(ms)
def theremin(notes, v=1., glide=.06, vib=.3, rate=5.8, bright=.14):   # [(t, d, m)] legato -> (start, signal)
    t0 = notes[0][0]; n = int((max(t+d for t, d, _ in notes)+.25-t0)*SR); tgt = np.full(n, float(notes[0][2])); amp = np.zeros(n); vv = np.zeros(n)
    for t, d, m in notes:
        a = int((t-t0)*SR); L = min(n-a, int((d+.14)*SR)); tgt[a:] = m; q = np.arange(L)/SR; amp[a:a+L] = np.maximum(amp[a:a+L], np.clip(q/.035, 0, 1)*np.clip(1-(q-d)/.13, 0, 1)); vv[a:a+L] = np.clip((q-.14)/.22, 0, 1)
    k = 1-np.exp(-1/(glide*SR)); mid = lfilter([k], [1, -(1-k)], tgt, zi=[tgt[0]*(1-k)])[0]; p = np.cumsum(mf(mid+vib*vv*np.sin(2*np.pi*rate*np.arange(n)/SR)))/SR
    return t0, lp((np.sin(2*np.pi*p)+bright*np.sin(4*np.pi*p)+.05*np.sin(6*np.pi*p))*amp, 5000)*v
def recorder(d, m, v=1.):
    n = int((d+.08)*SR); t = np.arange(n)/SR; p = np.cumsum(mf(m-.4*np.exp(-t/.02)+.12*np.clip((t-.15)/.15, 0, 1)*np.sin(2*np.pi*5.5*t)))/SR; return (np.sin(2*np.pi*p)+.12*np.sin(4*np.pi*p)+.16*np.sin(6*np.pi*p)+.05*bp(nz(n), 2500, 7000))*env(n, d, .02, .1, .85, .06)*v
# drums
def kick(v=1.): t = T(.36); return (np.sin(2*np.pi*np.cumsum(46+95*np.exp(-t/.04))/SR)*np.exp(-t/.16)+.3*hp(nz(len(t)), 2000)*np.exp(-t/.003))*v
def snare(v=1.): t = T(.28); return (bp(nz(len(t)), 1200, 7000)*np.exp(-t/.07)*.8+np.sin(2*np.pi*190*t)*np.exp(-t/.04)*.6)*v
def hat(v=1., o=False): t = T(.25 if o else .06); return lp(hp(nz(len(t)), 6500), 12000)*np.exp(-t/(.08 if o else .012))*v
def clap(v=1.): t = T(.25); e = sum(np.exp(-np.maximum(t-k*.011, 0)/.006)*(t >= k*.011) for k in range(3))+.5*np.exp(-t/.08); return bp(nz(len(t)), 900, 5000)*e*v
def crash(v=1., d=2.): t = T(d); return hp(lp(hp(nz(len(t)), 3500), 11000)*np.exp(-t/.6), 2500)*v
def tom(m=45, v=1.): t = T(.5); return np.sin(2*np.pi*np.cumsum(mf(m)*(1+.5*np.exp(-t/.05)))/SR)*np.exp(-t/.2)*v
def timp(m=40, v=1., d=1.1): t = T(d); f = float(mf(m)); return (np.sin(2*np.pi*np.cumsum(f*(1+.08*np.exp(-t/.05)))/SR)*np.exp(-t/.45)+.4*np.sin(3*np.pi*f*t)*np.exp(-t/.25)+.2*lp(nz(len(t)), 900)*np.exp(-t/.02))*v
def brush(v=1., d=.16): t = T(d); return bp(nz(len(t)), 2500, 9000)*np.sin(np.pi*t/d)**1.5*v
def tamb(v=1.): t = T(.18); return (hp(nz(len(t)), 7000)*np.exp(-t/.035)+.3*sum(np.sin(2*np.pi*f*t) for f in (6100, 7900, 9300))/3*np.exp(-t/.07))*v
def wood(m=84, v=1.): t = T(.12); f = float(mf(m)); return (np.sin(2*np.pi*f*t)*np.exp(-t/.018)+.4*np.sin(2*np.pi*f*1.51*t)*np.exp(-t/.01))*v
class Bus:
    def __init__(s, N): s.N, s.b = N, np.zeros((N, 2))
    def add(s, x, at, g=1., pan=0.):
        st = int(round(at*SR)); l, r = np.cos((pan+1)*np.pi/4)*1.414, np.sin((pan+1)*np.pi/4)*1.414; x = np.stack([x*l, x*r], 1) if x.ndim == 1 else x
        if st < 0: x = x[-st:]; st = 0
        e = min(s.N, st+len(x));
        if e > st: s.b[st:e] += x[:e-st]*g
    def cut(s, a, b, f=.012):
        a, b, k = int(a*SR), min(s.N, int(b*SR)), int(f*SR)
        if b <= a: return
        s.b[a:b] = 0; s.b[max(0, a-k):a] *= np.linspace(1, 0, min(k, a))[:, None]
def reverb(x, d=1.2, tau=.35, pre=.012, col=4500):
    n = int(d*SR); t = np.arange(n)/SR; ir = np.stack([lp(nz(n), col)*np.exp(-t/tau) for _ in range(2)], 1); ir[:int(pre*SR)] = 0; ir /= np.sqrt((ir**2).sum(0)); return np.stack([fftconvolve(x[:, c], ir[:, c])[:len(x)] for c in range(2)], 1)
