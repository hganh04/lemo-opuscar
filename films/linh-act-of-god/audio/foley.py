"""foley.py — sound effects for the episodes: recorded ones (CC0 / CC BY library, copied into sfx/ with credits) layered with synthesised sweeps and booms."""
import json, os, shutil
from pathlib import Path
import numpy as np, soundfile as sf, soxr
from scipy.ndimage import maximum_filter1d, uniform_filter1d
import inst as I
from inst import SR, T, lp, hp, bp, mf, rng, ks, cel, wood, crash, Bus
H = Path(__file__).resolve().parents[1]; SRC = Path(os.environ.get("SFXLIB", "/home/user/hganh04/stickman-video-director/skills/directing-stickman-videos/assets/b-audio-library")); USED = {}
CAT = {a["id"]: a for a in json.loads((SRC/"catalog.json").read_text("utf-8"))["assets"]} if (SRC/"catalog.json").exists() else {}
CAT = {**{p.stem: {} for p in (H/"sfx").glob("*.flac")}, **CAT}   # without the library: the recordings kept in sfx/
nz = lambda d: rng.standard_normal(int(round(d*SR))); norm = lambda x: x/(np.abs(x).max()+1e-9); xp = lambda d, tau: np.exp(-T(d)/tau); hann = lambda d: np.sin(np.pi*T(d)/d)
def pad2(*xs): n = max(len(x) for x in xs); return sum(np.pad(x, (0, n-len(x))) for x in xs)
def dl(x, d): return np.pad(x, (int(d*SR), 0))
def fd(x, a=.004, r=.02): x = x.copy(); A, R = min(len(x), int(a*SR)+1), min(len(x), int(r*SR)+1); x[:A] *= np.linspace(0, 1, A); x[-R:] *= np.linspace(1, 0, R); return x
def swp(f0, f1, d, c=1.): t = T(d); return np.sin(2*np.pi*np.cumsum(f0*(f1/f0)**((t/d)**c))/SR)
def nswp(f0, f1, d, q=.4):
    x = nz(d); y = np.zeros_like(x); n = len(x)
    for i in range(0, n, 480): f = f0*(f1/f0)**(i/n); s = bp(x[max(0, i-2400):i+480], max(30, f*(1-q)), min(f*(1+q), 20000)); y[i:i+480] = s[-len(y[i:i+480]):]
    return y
_c = {}
def rec(id, g=1., a=0., b=None, rate=1., lo=None, hi=None, r=.03):   # a recording: seconds a..b, played at `rate`, filtered
    k = (id, a, b, rate, lo, hi)
    if k not in _c:
        c = CAT.get(id); loc = H/"sfx"/f"{id}.flac"
        if not loc.exists():
            x, sr = sf.read(SRC/c["path"], dtype="float64"); x = x.mean(1) if x.ndim > 1 else x; x = soxr.resample(x, sr, SR) if sr != SR else x; loc.parent.mkdir(exist_ok=True); sf.write(loc, x/max(1, np.abs(x).max()/.98), SR, subtype="PCM_16"); (H/"sfx/used.json").write_text(json.dumps({**(json.loads((H/"sfx/used.json").read_text("utf-8")) if (H/"sfx/used.json").exists() else {}), id: {k2: c[k2] for k2 in ("title", "author", "source_url", "license")}}, ensure_ascii=False, indent=1), "utf-8")
        x, _ = sf.read(loc, dtype="float64"); q = np.flatnonzero(np.abs(x) > .02*np.abs(x).max()); x = x[max(0, q[0]-48):] if a == 0 and len(q) else x; x = x[int(a*SR):int(b*SR) if b else None]
        if rate != 1: x = soxr.resample(x, SR*rate, SR)
        if lo: x = hp(x, lo)
        if hi: x = lp(x, hi)
        _c[k] = fd(norm(x), .001 if a == 0 else .01, r)
    USED[id] = 1; return _c[k]*g
K = lambda s: "kenney-impact-impact-"+s; UI = lambda s: "kenney-interface-"+s; RB = lambda s: "rubberduck-general-100-2-sfx100v2-"+s; OW = lambda s: "owlish-home-202-"+s; WA = lambda s: "rubberduck-water-40-"+s; SW = lambda n: f"artisticdude-swishes-swish-{n}"
def loop(id, d, **k):   # long bed made of overlapping passes
    x = rec(id, **k); n = int(d*SR); q = int(.5*SR); out = np.zeros(n+len(x)); i = 0
    while i < n: y = x.copy(); y[:q] *= np.linspace(0, 1, q); y[-q:] *= np.linspace(1, 0, q); out[i:i+len(y)] += y; i += len(x)-q
    return fd(out[:n], .15, .3)
thump = lambda f=70, tau=.09, d=.35: np.sin(2*np.pi*np.cumsum(f*(1+1.4*np.exp(-T(d)/.018)))/SR)*xp(d, tau)
def boom(d=1.6, f=42): return np.tanh(2.2*np.sin(2*np.pi*np.cumsum(f*(1+2.2*np.exp(-T(d)/.03)))/SR)*xp(d, d*.3))*.9
def ding(m=88, tau=.6): t = T(1.4); f = float(mf(m)); return (np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*2.76*f*t)*np.exp(-t/.12)+.2*np.sin(2*np.pi*5.4*f*t)*np.exp(-t/.05))*np.exp(-t/tau)
def slurp(d): t = T(d); am = uniform_filter1d(maximum_filter1d((rng.random(len(t)) > .9990).astype(float), int(.014*SR)), int(.01*SR)); return fd(norm(bp(nz(d), 800, 3300)*(.2+am*2.2)*(.7+.3*np.sin(2*np.pi*23*t))*np.sin(np.pi*t/d)**.5), .02, .05)
def windy(d, lo=250, hi=1100): t = T(d); return fd(norm(sum(bp(nz(d), lo*k, hi*k)*(.5+.5*np.sin(2*np.pi*(.5+.23*k)*t+k*2)) for k in (1, 1.6, 2.3))), min(.25, d/4), min(.35, d/3))
def buzz(d=.5): t = T(d); return norm(lp(np.sign(np.sin(2*np.pi*165*t)), 900)*fd(np.ones(len(t)), .02, .05))
def gulp(): return norm(swp(420, 110, .22, .6)*xp(.22, .07)+lp(nz(.22), 1200)*xp(.22, .02)*.5)
def heart(): return pad2(thump(52, .09, .4), dl(thump(46, .11, .4)*.75, .19))
def zap(): d = .5; t = T(d); return norm(hp(nz(d), 1800)*(np.sin(2*np.pi*(58+30*np.sin(2*np.pi*9*t))*t) > .3)*xp(d, .13)+.8*hp(nz(d), 900)*xp(d, .03)+.5*thump(60, .15, d))
def tape(d, up=True): t = T(d); f = 500*(6 if up else 1/6)**(t/d); return fd(norm(np.sin(2*np.pi*np.cumsum(f*(1+.2*np.sign(np.sin(2*np.pi*17*t))))/SR)*.35+.8*bp(nz(d), 900, 6000)*(.4+.6*(np.sin(2*np.pi*21*t) > 0))), .02, .04)
def croak(f=88): d = .42; t = T(d); x = (np.sin(2*np.pi*38*t) > .1)*1.; x = uniform_filter1d(x, 60)*(I.saw(np.cumsum(f*(1+.5*t/d)*np.ones(len(t)))/SR)); return fd(norm(bp(x, 260, 900)+.7*bp(x, 1400, 2400)), .02, .08)*1.
def riserS(d, a=200, b=7000): return fd(norm(nswp(a, b, d, .35)*np.linspace(0, 1, int(round(d*SR)))**1.6+.4*swp(90, 420, d, 1.4)*np.linspace(0, 1, int(round(d*SR)))**2), .05, .01)
def engine(d, f0=62, f1=62): t = T(d); f = np.linspace(f0, f1, len(t)); p = np.cumsum(f*(1+.03*np.sin(2*np.pi*7*t)))/SR; return fd(norm(lp(I.saw(p)*.7+.5*np.sign(np.sin(2*np.pi*p*.5)), 900)+.12*bp(nz(d), 800, 3000)*(np.sin(2*np.pi*p) > 0)), .1, .15)
def doppler(d=1.3): t = T(d); u = (t-.5*d)/(.16*d); k = 1/(1+u**2); f = 150*(1.18-.36/(1+np.exp(-u*2))); p = np.cumsum(f)/SR; return fd(norm((lp(I.saw(p)+.6*np.sign(np.sin(np.pi*p)), 2200)+.3*bp(nz(d), 500, 4000))*(.06+k)), .05, .1)
def portal(): d = 1.7; t = T(d); return norm(boom(d, 38)+.7*nswp(6000, 260, d)*xp(d, .5)+.3*sum(np.sin(2*np.pi*np.cumsum(mf(m)*(1+.15*t/d+.01*np.sin(2*np.pi*6*t)))/SR) for m in (57, 64, 69))*hann(d)/3)
def scribble(d): t = T(d); return fd(norm(bp(nz(d), 1800, 7000)*np.abs(np.sin(2*np.pi*(6.5+2*np.sin(2*np.pi*1.7*t))*t))**.6+.3*bp(nz(d), 300, 900)*np.abs(np.sin(2*np.pi*6.5*t))), .01, .03)
def insect(d): t = T(d); return fd(norm(np.sin(2*np.pi*np.cumsum(230+22*np.sin(2*np.pi*3.1*t)+9*np.sin(2*np.pi*11*t))/SR)+.5*np.sin(4*np.pi*np.cumsum(230+22*np.sin(2*np.pi*3.1*t))/SR)), .15, .25)*(.4+.6*np.sin(np.pi*t/d))
def tone(d, f=52): t = T(d); return fd((np.sin(2*np.pi*f*t)+.4*np.sin(2*np.pi*f*1.5*t))*.5+.25*lp(nz(d), 200), .4, .5)
def hall(x, d=1.4, tau=.4): from inst import reverb; return reverb(np.stack([x, x], 1), d, tau)
popq = lambda: swp(260, 900, .07, .7)*hann(.07)
FX = {}
def fx(name, g, f, wet=False): FX[name] = (f, g, wet)
fx("crash", .9, lambda: pad2(boom(1.4, 40), crash(.5, 1.6), nswp(5000, 300, .5)*xp(.5, .15)*.6))
fx("thunder", .9, lambda: pad2(rec(RB("thunder-01"), 1, b=3.4), hp(nz(.4), 900)*xp(.4, .05)*.8, boom(1.6, 38)*.9)); fx("thunderFar", .55, lambda: rec(RB("thunder-01"), 1, b=4., rate=.82, hi=700))
fx("zap", .55, zap); fx("buzz", .3, lambda: pad2(buzz(.32), dl(buzz(.32), .45))); fx("errorUi", .4, lambda: rec(UI("error-005"))); fx("cloth", .3, lambda: rec(OW("cloth-cloth-04"))); fx("swish", .5, lambda: pad2(rec(SW(int(rng.integers(6, 10)))), nswp(700, 3800, .22)*hann(.22)*.5)); fx("swishBig", .55, lambda: pad2(nswp(300, 4200, .42)*hann(.42), rec(SW(7), .7), dl(thump(70, .1), .22)*.5))
fx("punch", .85, lambda: pad2(rec(K("punch-heavy-000")), boom(.7, 55)*.7)); fx("glint", .22, lambda: pad2(ding(100, .5), dl(ding(107, .5)*.6, .05))); fx("portal", .7, portal); fx("concrete", .8, lambda: pad2(rec(K("mining-003")), rec(RB("stones-02"), .7), boom(.8, 50)*.8)); fx("burst", .6, lambda: pad2(nswp(300, 9000, .5)*hann(.5), crash(.4, 1.8)))
fx("titleHit", .95, lambda: pad2(boom(1.5, 44), rec(K("plate-heavy-004"), .6), crash(.35, 1.4)), True); fx("titleHit2", .6, lambda: pad2(rec(K("wood-heavy-002")), thump(70, .12), ding(84, .4)*.35)); fx("thud", .7, lambda: pad2(rec(K("soft-heavy-002")), thump(68, .1)*.8)); fx("ribbit", .5, lambda: pad2(croak(86), dl(croak(80)*.8, .5)))
fx("step", .35, lambda: rec(f"kenney-impact-footstep-concrete-00{int(rng.integers(0, 5))}")); fx("stepSoft", .4, lambda: rec(RB(f"footstep-0{int(rng.integers(1, 3))}"), hi=2600), True); fx("run", .55, lambda: pad2(rec(f"kenney-impact-footstep-concrete-00{int(rng.integers(0, 5))}"), lp(nz(.07), 1800)*xp(.07, .012)*.5), True)
fx("boomLow", .7, lambda: boom(2.2, 34), True); fx("stampS", .7, lambda: pad2(rec(K("wood-heavy-000")), rec(K("plate-medium-002"), .4), thump(80, .08)*.8)); fx("stampBad", .8, lambda: pad2(rec(K("plate-heavy-000")), thump(56, .16)*1.1, rec(K("wood-heavy-003"), .7))); fx("pop", .42, lambda: pad2(rec(WA("bubble-02")), swp(320, 950, .07, .7)*hann(.07)*.5)); fx("ding", .32, lambda: ding(88)); fx("whip", .6, lambda: pad2(nswp(900, 7000, .2)*hann(.2), dl(rec(SW(12)), .1), dl(hp(nz(.05), 2500)*xp(.05, .008), .17))); fx("whooshLow", .5, lambda: nswp(180, 900, 1.)*hann(1.)); fx("tap", .5, lambda: pad2(rec(UI("click-001")), rec(UI("select-003"), .5))); fx("scrollOpen", .55, lambda: pad2(rec(OW("paper-stationery-stationery-07")), rec("kenney-rpg-book-flip1", .6)))
fx("heart", .8, heart); fx("camera", .65, lambda: rec(OW("camera-camera-01"))); fx("shutter", .7, lambda: pad2(rec(OW("camera-camera-02")), rec(K("wood-light-001"), .5))); fx("timeup", .45, lambda: pad2(rec(K("bell-heavy-003")), dl(rec(K("bell-heavy-003"), .7), .18))); fx("splash", .35, lambda: rec(RB(f"footstep-wet-0{int(rng.integers(1, 4))}"))); fx("rack", .3, lambda: pad2(rec(UI("switch-003"), .5), nswp(500, 1500, .4)*hann(.4)*.4)); fx("subdrop", .9, lambda: np.tanh(1.8*swp(110, 28, 1.4, .5)*xp(1.4, .55))); fx("zoomTick", .5, lambda: pad2(rec(UI("click-003")), nswp(400, 2500, .12)*hann(.12)*.6)); fx("fallCup", .4, lambda: nswp(1800, 500, .3)*hann(.3)); fx("freeze", .6, lambda: pad2(rec(UI("minimize-005"), .6), nswp(6000, 250, .5)*xp(.5, .16), boom(.9, 46)*.7))
fx("splashCup", .95, lambda: pad2(rec(WA("splash-05")), rec(K("glass-heavy-001"), .5), rec(OW("plastic-plastic-05"), .6), thump(75, .08)*.7)); fx("slurpStop", .5, lambda: pad2(slurp(.12), dl(popq(), .11))); fx("click", .5, lambda: rec(UI("click-002"))); fx("glitch", .45, lambda: pad2(*[dl(rec(UI(f"glitch-00{1+i % 4}")), i*.045) for i in range(5)])); fx("gulp", .6, gulp); fx("doorsOpen", .8, lambda: pad2(rec("kenney-rpg-door-open-2", rate=.7), boom(1.6, 36), nswp(200, 1200, .9)*hann(.9)*.4), True); fx("lampOn", .6, lambda: pad2(rec(UI("switch-002")), thump(110, .06)*.6, swp(420, 440, .3)*xp(.3, .1)*.15), True); fx("lampOff", .7, lambda: pad2(rec(UI("switch-006")), dl(swp(300, 60, .6, .6)*xp(.6, .2)*.6, .03)), True); fx("spotOn", .6, lambda: pad2(rec(UI("switch-005")), thump(90, .08)), True)
fx("slamDoor", 1., lambda: pad2(rec(K("metal-heavy-001"), .7, rate=.6), rec("kenney-rpg-door-close-1", .8, rate=.75), rec(K("plate-heavy-002"), .8, rate=.7), boom(1.3, 40)), True); fx("ouch", .3, lambda: rec("bart-squeak-toys-squeak-toy-squeak-toy-squeak2")); fx("tvOn", .4, lambda: pad2(rec(UI("open-004")), hp(nz(.25), 3000)*xp(.25, .06)*.4)); fx("scooterPass", .7, doppler); fx("knock", .8, lambda: pad2(*[dl(rec(RB("wood-hit-01")), x) for x in (0, .13, .26)]), True); fx("doorOpen", .7, lambda: rec("kenney-rpg-door-open-1")); fx("paper", .45, lambda: rec(f"kenney-rpg-book-flip{int(rng.integers(1, 4))}")); fx("recordStop", .75, lambda: fd(norm(bp(nz(.42), 500, 5200)*np.abs(np.sin(2*np.pi*(9-14*T(.42))*T(.42)))+.8*np.sin(2*np.pi*np.cumsum(900*np.exp(-T(.42)/.13)*(1+.6*np.sin(2*np.pi*13*T(.42))))/SR)), .003, .06)); fx("crack", .6, lambda: rec(K("glass-medium-002"))); fx("snapz", .5, lambda: pad2(nswp(600, 5000, .16)*hann(.16), dl(thump(90, .05), .12)))
LONG = {}
def lg(name, g, f): LONG[name] = (f, g)
lg("rewind", .5, lambda d: tape(d)); lg("wind", .32, lambda d: windy(d, 260, 1300)); lg("windStrong", .55, lambda d: windy(d, 300, 2200)); lg("windSoft", .1, lambda d: windy(d, 200, 700)); lg("rainGlass", .22, lambda d: loop("ylmir-rain-1", d, hi=2600)); lg("rain", .4, lambda d: loop("ylmir-rain-3", d)); lg("slurp", .34, slurp); lg("rise", .5, riserS); lg("tornado", .38, lambda d: windy(d, 220, 900)*(.6+.4*np.sin(2*np.pi*3.2*T(d)))); lg("vertigo", .3, lambda d: fd(nswp(2500, 200, d, .2)*np.linspace(.2, 1, int(round(d*SR))), .1, .1)*.7); lg("neon", .09, lambda d: fd(bp(np.sign(np.sin(2*np.pi*100*T(d))), 90, 3000)*(hashy(d)), .1, .2)); lg("scooterIdle", .13, lambda d: engine(d, 48, 50)); lg("orbitAir", .3, lambda d: fd(norm(hp(nz(d), 5000)*.25+sum(np.sin(2*np.pi*float(mf(m))*T(d)+3*np.sin(2*np.pi*.6*T(d))) for m in (86, 93, 98))*.3), .4, .1)); lg("roomDark", .12, tone); lg("birds", .13, lambda d: loop("isaiah-birds-birds-isaiah658-0", d)); lg("pen", .5, scribble); lg("fly1", .16, insect); lg("crane", .3, lambda d: riserS(d, 150, 2500)); lg("coins", .35, lambda d: pad2(*[dl(rec(UI("tick-004"), .6), i*.045) for i in range(int(d/.045))]))
def hashy(d): n = int(round(d*SR)); k = 4800; return np.repeat(.6+.4*(rng.random(n//k+1) > .12), k)[:n]
def credits():
    u = json.loads((H/"sfx/used.json").read_text("utf-8")) if (H/"sfx/used.json").exists() else {}; g = {}
    for i, a in u.items(): g.setdefault((a["author"], a["license"]["id"], a["source_url"]), []).append(a["title"])
    return [f"- {a} · {l} · {s} · {len(t)} sounds: {', '.join(t[:8])}{' …' if len(t) > 8 else ''}" for (a, l, s), t in sorted(g.items(), key=lambda x: str(x[0]))]
def quackS(f=300, d=.21): t = T(d); return np.sin(np.pi*np.minimum(1, t/d))**.4*bp(I.saw(np.cumsum(f*(1.18-.4*t/d))/SR)+.35*rng.standard_normal(len(t)), 500, 2600)
fx("vitQuac", .55, lambda: norm(np.concatenate([quackS(330), np.zeros(int(.05*SR)), quackS(290, .16)*.7])))   # the duck at the end of every film
# the toad's scenes: a cricket for the silence, the tiger and the bear he took with him
def cricket(): d = .62; t = T(d); return fd(norm(np.sin(2*np.pi*4300*t)*(np.sin(2*np.pi*31*t) > .1)*((t % .3) < .17)), .01, .05)
def roar(f=92, d=.75): t = T(d); e = np.minimum(1, t/.07)*np.exp(-np.maximum(0, t-.22)/.2); x = I.saw(np.cumsum(f*(1+.55*np.sin(np.pi*np.minimum(1, t/.5)))*(1+.05*rng.standard_normal(len(t))))/SR)*(.55+.45*np.sin(2*np.pi*31*t))+.5*nz(d); return fd(norm((bp(x, 180, 700)+.7*bp(x, 900, 1900)+.5*lp(x, 160))*e), .004, .06)
fx("cricket", .1, cricket); fx("roar", .5, lambda: pad2(roar(), thump(64, .12)*.7)); fx("roarLow", .55, lambda: pad2(roar(58, .85), thump(48, .16)*.8))
