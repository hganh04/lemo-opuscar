"""Foley (events.json) + class crowd + dialogue + score + room tone -> out/mix.wav. Everything is synthesised except the voices."""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import maximum_filter1d, uniform_filter1d
sys.path.insert(0, str(Path(__file__).resolve().parent)); import inst; from inst import SR, T, lp, hp, bp, mf, reverb, rng, ks, cel, brass, timp, wood, clap as hclap, crash, Bus
H = Path(__file__).resolve().parents[1]; E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR)
S = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}
nz = lambda d: rng.standard_normal(int(round(d*SR))); norm = lambda x: x/(np.abs(x).max()+1e-9); xp = lambda d, tau: np.exp(-T(d)/tau); hann = lambda d: np.sin(np.pi*T(d)/d)
def pad2(*xs): n = max(len(x) for x in xs); return sum(np.pad(x, (0, n-len(x))) for x in xs)
def dl(x, d): return np.pad(x, (int(d*SR), 0))
def swp(f0, f1, d, c=1.): t = T(d); return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**((t/d)**c))/SR)
def nswp(f0, f1, d, q=.4):   # noise through a moving band
    x, y = nz(d), None; y = np.zeros_like(x); n = len(x)
    for i in range(0, n, 480): f = f0*(f1/f0)**(i/n); s = bp(x[max(0, i-2400):i+480], max(30, f*(1-q)), min(f*(1+q), 20000)); y[i:i+480] = s[-len(y[i:i+480]):]
    return y
def fd(x, a=.004, r=.02): x = x.copy(); A, R = min(len(x), int(a*SR)+1), min(len(x), int(r*SR)+1); x[:A] *= np.linspace(0, 1, A); x[-R:] *= np.linspace(1, 0, R); return x
thump = lambda f=70, tau=.09, d=.35: np.sin(2*np.pi*np.cumsum(f*(1+1.4*np.exp(-T(d)/.018)))/SR)*xp(d, tau)
woodhit = lambda f=240, d=.25: norm(sum(np.sin(2*np.pi*f*k*T(d))*xp(d, tau)*a for k, tau, a in ((1, .05, 1), (2.7, .025, .6), (5.1, .012, .4)))+bp(nz(d), 800, 5000)*xp(d, .006))
def slurp(d): t = T(d); am = uniform_filter1d(maximum_filter1d((rng.random(len(t)) > .9990).astype(float), int(.014*SR)), int(.01*SR)); return fd(norm(bp(nz(d), 800, 3300)*(.2+am*2.2)*(.7+.3*np.sin(2*np.pi*23*t))*np.sin(np.pi*t/d)**.5), .02, .05)
def slurp_end(d): t = T(d); g = (np.sin(2*np.pi*(17+9*t/d)*t) > .1).astype(float); g = uniform_filter1d(g, int(.006*SR)); return fd(norm(bp(nz(d), 350, 2600)*g*(1+.6*np.sin(2*np.pi*90*t))), .02, .06)
def chalk(d):   # strokes of chalk on slate
    out = np.zeros(int(d*SR)); t = 0
    while t < d-.05: L = .05+rng.random()*.09; s = hp(bp(nz(L), 1600, 7500), 1200)*hann(L)**.5; s[:int(.004*SR)] += 1.5*hp(nz(.004), 1500)[:int(.004*SR)]; i = int(t*SR); out[i:i+len(s)] += s[:len(out)-i]*(.6+.4*rng.random()); t += L+.02+rng.random()*.05
    return norm(out)
def chalk_spiral(d): t = T(d); f = 900+1500*(t/d); return fd(norm(bp(nz(d), 1500, 8000)*(.6+.4*np.sin(2*np.pi*(6+9*t/d)*t))+.35*np.sin(2*np.pi*np.cumsum(f*(1+.02*np.sin(2*np.pi*7*t)))/SR)*(t/d)), .03, .05)
def portal_open(): d = 1.7; t = T(d); return norm(np.sin(2*np.pi*np.cumsum(38+70*np.exp(-t/.12))/SR)*xp(d, .5)+.7*nswp(6000, 260, d)*xp(d, .5)+.3*sum(np.sin(2*np.pi*np.cumsum(mf(m)*(1+.15*t/d+.01*np.sin(2*np.pi*6*t)))/SR) for m in (57, 64, 69))*hann(d)/3+.25*hp(nz(d), 6000)*(rng.random(len(t)) > .998)*4)
def windy(d, lo=250, hi=1100): t = T(d); return fd(norm(sum(bp(nz(d), lo*k, hi*k)*(.5+.5*np.sin(2*np.pi*(.5+.23*k)*t+k*2)) for k in (1, 1.6, 2.3))), .25, .35)
def paper(): d = .3; t = T(d); return norm(hp(nz(d), 2200)*(uniform_filter1d((rng.random(len(t)) > .985).astype(float), 160)*14+.12)*hann(d))
def gavel(): return norm(pad2(woodhit(310), thump(95, .08)*.9, dl(woodhit(290)*.35, .085)))
def stamp(ok): b = pad2(thump(60, .14)*1.1, woodhit(170)*.6, bp(nz(.12), 400, 3000)*xp(.12, .02)*.7); return norm(pad2(b, dl(pad2(cel(.4, 76), dl(cel(.6, 83), .08))*.55, .06)) if ok else pad2(b, dl(pad2(brass(.18, [50, 53], 1, 1600), dl(brass(.42, [45, 48], 1, 1300), .2))*.6, .08)))
def ding(m=88, tau=.6): t = T(1.4); f = float(mf(m)); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2.76*f*t)*np.exp(-t/.12)+.2*np.sin(2*np.pi*5.4*f*t)*np.exp(-t/.05))*np.exp(-t/tau)
def moth(d): t = T(d); return fd(norm(bp(nz(d), 200, 1400)*np.maximum(0, np.sin(2*np.pi*22*t))**2*(.6+.4*np.sin(2*np.pi*1.3*t))), .1, .25)
def sneeze(): return norm(pad2(nswp(900, 4500, .16)*np.linspace(.2, 1, int(.16*SR)), dl(nswp(5000, 500, .7, .6)*xp(.7, .2)*1.6, .14), dl(thump(80, .16), .14)))
def fly(d=.45): return norm(nswp(300, 2400, d)*hann(d)**1.5+.25*swp(300, 900, d)*hann(d))
def fly2(d): t = T(d); return fd(norm(nswp(400, 3500, d)*hann(d)+.5*np.sin(2*np.pi*np.cumsum(500+900*(t/d)+60*np.sin(2*np.pi*11*t))/SR)*(1-t/d)), .02, .1)
def fire(d): t = T(d); return fd(norm(lp(nz(d), 500)*.7+hp(nz(d), 1500)*uniform_filter1d((rng.random(len(t)) > .9994).astype(float), 60)*30), .05, .1)
def scrub(d): t = T(d); return fd(norm(bp(nz(d), 1800, 6000)*np.maximum(0, np.sin(2*np.pi*5.4*t))**.7), .02, .05)
def wipeb(d): t = T(d); return fd(norm(bp(nz(d), 350, 2600)*np.abs(np.sin(2*np.pi*1.45*t))**.8), .05, .1)
def thunder(): d = 3.; t = T(d); return norm(hp(nz(d), 900)*np.exp(-t/.05)*1.4+lp(np.cumsum(nz(d))-0, 200)*0+lp(nz(d), 170)*3*(np.exp(-t/.7))*(1+.5*np.sin(2*np.pi*2.3*t+1)*np.sin(2*np.pi*.9*t)))
def swirl(d): t = T(d); return fd(norm(nswp(300, 5000, d)*hann(d)**1.4+.35*swp(180, 1100, d)*hann(d)), .02, .05)
def squeak(): d = .11; t = T(d); return norm(np.sin(2*np.pi*(1700*t+30*np.sin(2*np.pi*22*t)/22))*hann(d)+.3*bp(nz(d), 2000, 6000)*hann(d))
def zipp(): d = .32; t = T(d); return norm(bp(nz(d), 2500, 9000)*(np.sin(2*np.pi*(70+140*t/d)*t) > 0)*hann(d))
def creak(): d = .55; t = T(d); return norm(bp(np.sign(np.sin(2*np.pi*np.cumsum(62+38*np.sin(2*np.pi*2.1*t))/SR)), 500, 2600)*hann(d))
def trumpet(): return norm(np.concatenate([brass(.13, [64, 69], 1, 5200), brass(.13, [64, 69], 1, 5200), brass(.5, [69, 73, 76], 1, 5200)]))
def fall(d): return norm(swp(1500, 220, d)*np.linspace(.4, 1, int(d*SR)))
def buzz(): d = .5; t = T(d); return norm(lp(np.sign(np.sin(2*np.pi*165*t)), 900)*(np.sin(2*np.pi*2*t) > -2)*fd(np.ones(len(t)), .02, .05))
def gulp(): return norm(swp(420, 110, .22, .6)*xp(.22, .07)+lp(nz(.22), 1200)*xp(.22, .02)*.5)
def popp(f=1.): return norm(swp(260*f, 900*f, .07, .7)*hann(.07)+0)
def rain(d): return fd(norm(bp(nz(d), 700, 9000)*.6+lp(nz(d), 500)*.5+hp(nz(d), 4000)*uniform_filter1d((rng.random(int(round(d*SR))) > .9985).astype(float), 40)*10), .8, .3)
FX = {"slam": (lambda: pad2(gavel()*.6, thump(62, .16), bp(nz(.3), 300, 2500)*xp(.3, .03), dl(paper()*.25, .05)), .95), "whoosh": (lambda: nswp(500, 3200, .28)*hann(.28), .32), "chalkTap": (lambda: norm(woodhit(900, .1)+hp(nz(.1), 2500)*xp(.1, .006)), .35), "pullback": (lambda: nswp(1800, 300, .7)*hann(.7), .22), "ding": (lambda: ding(88), .3),
  "titleHit": (lambda: pad2(thump(48, .3, .9), crash(.5), woodhit(150)*.5), .75), "titleHit2": (lambda: pad2(thump(70, .12), ding(84, .4)*.4, popp()*.5), .5), "portalOpen": (portal_open, .8), "paper": (paper, .3), "fly": (fly, .38), "gulpPortal": (lambda: pad2(nswp(3000, 200, .5)*np.linspace(.2, 1, int(.5*SR)), dl(gulp(), .42), dl(popp(.6), .56)), .7), "trumpet": (trumpet, .34), "cloth": (lambda: lp(nz(.3), 1500)*hann(.3)**2, .22), "sparkle": (lambda: pad2(*[dl(cel(.4, m), i*.06) for i, m in enumerate((88, 91, 95, 100))]), .28),
  "snapz": (lambda: pad2(nswp(600, 5000, .16)*hann(.16), dl(thump(90, .05), .12)), .42), "sneakstep": (lambda: pad2(*[dl(wood(m), i*.13)*.8 for i, m in enumerate((72, 74, 76, 77))]), .3), "gavel": (gavel, .95), "stampBad": (lambda: stamp(False), .75), "stampGood": (lambda: stamp(True), .75), "freeze": (lambda: pad2(swp(900, 60, .5, .5)*xp(.5, .2), nswp(5000, 300, .5)*xp(.5, .15)), .5), "slipper": (lambda: norm(lp(nz(.09), 1800)*xp(.09, .015)+.6*thump(150, .02, .09)), .4), "pop": (popp, .42),
  "timeup": (lambda: pad2(ding(81), dl(ding(81), .16), dl(ding(81), .32)), .34), "emptyWhoosh": (lambda: nswp(1400, 250, .8)*hann(.8), .35), "tiltUp": (lambda: swp(300, 1300, .8, .8)*hann(.8), .16), "dingSmall": (lambda: ding(96, .35), .28), "key": (lambda: pad2(*[dl(ding(m, .12), i*.045) for i, m in enumerate((99, 103, 97, 101))]), .26), "strike": (lambda: nswp(1200, 5200, .22)*hann(.22), .34), "creak": (creak, .28), "sneeze": (sneeze, .95), "good": (lambda: pad2(cel(.3, 81), dl(cel(.5, 88), .07)), .36),
  "beep": (lambda: pad2(swp(1200, 1200, .08), dl(swp(1600, 1600, .08), .11)), .14), "pinky": (lambda: pad2(popp(1.6), dl(ding(93, .3)*.5, .04)), .32), "thud": (lambda: pad2(thump(68, .1), lp(nz(.2), 900)*xp(.2, .03)), .7), "click": (lambda: norm(hp(nz(.03), 1500)*xp(.03, .004)), .3), "deskSoft": (lambda: pad2(thump(120, .05), lp(nz(.2), 1200)*xp(.2, .02)), .45), "ideaTing": (lambda: ding(93, .8), .4), "glint": (lambda: pad2(ding(100, .5), dl(ding(104, .5)*.6, .05)), .22), "squeak": (squeak, .14), "gulp": (gulp, .75), "zip": (zipp, .3),
  "clap": (lambda: pad2(lp(hclap(), 2500), thump(110, .03, .2)), .4), "flick": (lambda: pad2(*[dl(norm(hp(nz(.03), 2500)*xp(.03, .005)), x) for x in (0, .09, .15, .31)]), .28), "thunder": (thunder, .95), "buzz": (buzz, .3), "blip": (lambda: swp(700, 1100, .09)*hann(.09), .3)}
LONG = {"slurp": (slurp, .34), "slurpEnd": (slurp_end, .5), "chalk": (chalk, .3), "chalkSpiral": (chalk_spiral, .3), "wind": (lambda d: windy(d, 300, 1500), .5), "moth": (moth, .32), "fly2": (fly2, .4), "fire": (fire, .22), "scrub": (scrub, .24), "fall": (fall, .3), "wipeBoard": (wipeb, .4), "swirl": (swirl, .55), "rain": (rain, .1), "gust": (lambda d: windy(d, 200, 900), .26)}
sfx, room, vo, amb = Bus(N), Bus(N), Bus(N), Bus(N)
def quackS(f=300, d=.21): t = T(d); return np.sin(np.pi*np.minimum(1, t/d))**.4*bp(inst.saw(np.cumsum(f*(1.18-.4*t/d))/SR)+.35*rng.standard_normal(len(t)), 500, 2600)
FX["vitQuac"] = (lambda: np.concatenate([quackS(330), np.zeros(int(.05*SR)), quackS(290, .16)*.7]), .55)   # the duck at the end
for e in E["ev"]:
    ty, t, v = e["type"], e["t"], e.get("v", 1.); pan = float(rng.uniform(-.2, .2))
    if ty == "tick": sfx.add(norm(wood(79 if e["n"] % 2 == 0 else 74)+.4*thump(300, .02, .12)), t, .5+.07*e["n"])
    elif ty == "blip": sfx.add(norm(swp(600*1.19**e["p"], 950*1.19**e["p"], .1)*hann(.1)), t, .28)
    elif ty in FX: f, g = FX[ty]; x = norm(f()); (room if ty in ("gavel", "stampBad", "stampGood", "trumpet", "slam", "thunder", "thud") else sfx).add(x, t, g*v, pan)
    elif ty in LONG: f, g = LONG[ty]; sfx.add(norm(f(e["d"])), t, g*v, pan if e["d"] < 3 else 0)
# the class: a few recorded shouts, spread over many seats by pitch, delay and pan
def take(n):
    x, sr = sf.read(H/"crowd"/f"{n}.flac"); r = np.flatnonzero(np.abs(x) > .03*np.abs(x).max()); return norm(x[r[0]:r[-1]])
def crowd(names, n, spread, st=(-3.5, 3.5)):
    out = Bus(int(6*SR)); src = [take(k) for k in names]
    for i in range(n): x = src[i % len(src)]; k = 2**(rng.uniform(*st)/12); y = soxr.resample(x, SR*k, SR); out.add(hp(lp(y, 6500), 160), abs(rng.normal(0, spread)), .5+.5*rng.random(), rng.uniform(-.85, .85))
    return out.b/np.abs(out.b).max()
CR = {"laugh": (["x1-1", "x2-1", "x3-1", "x1-2", "x2-2"], 16, .35, .5), "gasp": (["x4-1", "x5-1", "x4-2", "x5-2"], 14, .05, .55), "cheer": (["x6-1", "x7-1", "x8-1", "x6-2", "x7-2"], 18, .22, .6), "scream": (["x9-1", "x10-1"], 5, .25, .4)}
for e in E["ev"]:
    if e["type"] in CR:
        names, n, sp, g = CR[e["type"]]; names = [k for k in names if (H/"crowd"/f"{k}.flac").exists()]
        if not names: raise SystemExit(f"no crowd recordings for {e['type']}: crowd/ is empty (tools/takes.py --lines crowd.json)")
        b = crowd(names, n, sp); k = min(len(b), int(e.get("d", 1.4)*SR)); b = b[:k].copy(); q = min(k, int(.5*SR)); b[-q:] *= np.linspace(1, 0, q)[:, None]
        if e["type"] == "scream": b *= np.linspace(1, .1, k)[:, None]
        room.add(b, e["t"], g)
    if e["type"] == "cough" and (H/"crowd/x11-1.flac").exists(): room.add(take("x11-1")[:int(.8*SR)], e["t"], .16*e.get("v", 1.), .5)
# room tone per world; nothing but the tubes when they land back in A203
def bed(w, d):
    t = T(d)
    if w in ("class", "home", "storm"):
        hum = (np.sin(2*np.pi*100*t)+.5*np.sin(2*np.pi*200*t)+.3*np.sin(2*np.pi*300*t))*.006; x = hum+lp(nz(d), 300)*.012
        if w == "class": x += sum(bp(nz(d), 300+90*k, 900+140*k)*np.clip(uniform_filter1d((rng.random(len(t)) > .9996).astype(float), int(.22*SR))*70, 0, 1) for k in range(4))*.012
        return x
    if w == "palace": return lp(nz(d), 250)*.03
    if w == "castle": x = bp(nz(d), 250, 900)*.012*(1+.5*np.sin(2*np.pi*.4*t)); [x.__setitem__(slice(i, i+len(b)), x[i:i+len(b)]+b[:len(x)-i]) for i, b in ((int(rng.random()*(d-.5)*SR), swp(3200, 4300, .09)*hann(.09)*.03) for _ in range(int(d*1.6))) if d > .6]; return x
    if w == "sea": return lp(nz(d), 420)*.06
    if w == "orbit": return (np.sin(2*np.pi*70*t)+.4*np.sin(2*np.pi*141*t))*.015
    if w == "stone": return lp(nz(d), 200)*.05
    return bp(nz(d), 200, 900)*.02*(1+.6*np.sin(2*np.pi*.8*t))
runs = []
for s in S.values():
    if runs and runs[-1][0] == s["world"]: runs[-1][2] = s["t"]+s["d"]
    else: runs.append([s["world"], s["t"], s["t"]+s["d"]])
for w, a, b in runs: amb.add(fd(bed(w, b-a), .04, .04), a)
# dialogue
def comp(x, thr=.22, ratio=3.2):
    e = np.sqrt(uniform_filter1d(x**2, int(.012*SR))+1e-12); g = np.where(e > thr, (thr+(e-thr)/ratio)/e, 1.); return x*uniform_filter1d(g, int(.02*SR))
hall = Bus(N); PAN = {"linh": -.06, "khoa": -.14, "thay": .08, "vua": .06, "app": 0, "narrator": 0}
for e in E["ev"]:
    if e["type"] != "vo": continue
    y, _ = sf.read(H/"voice"/f"{e['id']}.wav"); y = comp(norm(y)); v = np.abs(y) > .05; y = y/np.sqrt((y[v]**2).mean())*.155
    g = {"app": .8, "narrator": 1.05}.get(e["who"], 1.); vo.add(y, e["t"], g, PAN[e["who"]]); w = [s for s in S.values() if s["t"] <= e["t"]+.01][-1]["world"]
    hall.add(y, e["t"], {"palace": .3, "spiral": .34, "class": .1, "home": .1, "storm": .1, "sea": .16}.get(w, .04)*g)
vox = vo.b+reverb(hall.b, 1.1, .3)
sfxb = sfx.b+room.b+reverb(room.b, 1., .25)*.28
sc, _ = sf.read(H/"out/score.wav"); sc = np.pad(sc, ((0, max(0, N-len(sc))), (0, 0)))[:N]
act = (np.abs(vo.b).max(1) > .012).astype(float); d = np.clip(uniform_filter1d(maximum_filter1d(act, int(.34*SR)), int(.16*SR)), 0, 1)[:, None]
MUS, SF = .8, .62; mus = sc*MUS*(1-.5*d); fx = sfxb*SF*(1-.32*d); mix = mus+fx+vox+amb.b
def limit(x, c=.93): p = maximum_filter1d(np.abs(x).max(1), int(.006*SR)); g = np.minimum(1, c/np.maximum(p, 1e-9)); return x*uniform_filter1d(g, int(.006*SR))[:, None]
mix = limit(mix*1.15); sf.write(H/"out/mix.wav", mix.astype(np.float32), SR)
db = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9); print("mix %.1f voice %.1f music %.1f fx %.1f amb %.1f dB" % tuple(map(db, (mix, vox, mus, fx, amb.b))))
if "-v" in sys.argv:   # voice against everything else, line by line
    for e in E["ev"]:
        if e["type"] == "vo": a = int(e["t"]*SR); L = len(sf.read(H/"voice"/f"{e['id']}.wav")[0]); s = slice(a, a+L); print(e["id"], "voice-music %.0f  voice-fx %.0f" % (db(vox[s])-db(mus[s]), db(vox[s])-db(fx[s])), end=" | ")
