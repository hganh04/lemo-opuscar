"""foley21.py — the New Year film (t21): shells, a dragon of steel, a very large bell, clocks, a counting crowd. Imported at the end of foley.py, which hands over its own names."""
import numpy as np, soundfile as sf, soxr
def install(G):
    fx, lg, rec, norm, pad2, dl, fd, swp, nswp, boom, ding, rng, T, SR, bp, lp, hp, xp, nz, I, H, FX, K, OW, hann, windy, hash1 = (G[k] for k in "fx lg rec norm pad2 dl fd swp nswp boom ding rng T SR bp lp hp xp nz I H FX K OW hann windy hash1".split())
    F = lambda n: FX[n][0]()
    fx("fwUp", .28, lambda: fd(norm(swp(700, 2600, .62, .7)*np.linspace(.2, 1, int(round(.62*SR)))+.5*nswp(1500, 5200, .62, .3)), .05, .06), True); fx("fwBoom", .8, lambda: F("fwNear"), True); fx("fwCrack", .55, lambda: pad2(F("fwNear")*.6, dl(norm(F("fwCrackle")), .22)), True)
    fx("boomBig", .95, lambda: pad2(boom(2.0, 42), F("crash")*.45, dl(F("fwNear")*.6, .05)), True); fx("boing", .4, lambda: fd(norm(np.sin(2*np.pi*np.cumsum(210*(1+.5*np.sin(2*np.pi*13*T(.5))*np.exp(-T(.5)/.16))+160*np.exp(-T(.5)/.05))/SR)*np.exp(-T(.5)/.16)), .003, .05)); fx("whoosh", .5, lambda: F("swishBig"))
    fx("drumHit", .8, lambda: pad2(boom(.9, 58), rec(K("soft-heavy-001"), .7), F("warDrum")*.6), True)
    def bell(f=98., d=5.): t = T(d); return norm(sum(a*np.sin(2*np.pi*f*k*t+i)*np.exp(-t/tt) for i, (k, a, tt) in enumerate(((.5, .7, 3.2), (1, 1, 2.6), (1.19, .55, 1.9), (1.5, .4, 1.5), (2, .7, 1.4), (2.52, .3, .9), (2.66, .28, .8), (3.01, .25, .6), (4.2, .2, .35), (5.4, .12, .2))))+.35*bp(nz(d), 700, 3200)*np.exp(-t/.02))
    fx("bigBell", 1.0, lambda: pad2(bell(), rec(K("bell-heavy-000"), .5, rate=.5), boom(1.2, 50)*.4), True)
    def roar(d=1.2, f=74): t = T(d); w = f*(1+.35*np.sin(np.pi*t/d))*(1+.05*np.sin(2*np.pi*27*t)); x = np.tanh(2.2*(I.saw(np.cumsum(w)/SR)+.7*I.saw(np.cumsum(w*1.51)/SR)+.5*nz(d))); return fd(norm(bp(x, 120, 900)+.6*bp(x, 1100, 2600)*(.5+.5*np.sin(2*np.pi*31*t))), .06, .4)
    fx("rongS", .6, lambda: pad2(roar(), rec("kenney-rpg-creak2", .4, rate=.5), F("clang")*.18), True); fx("biteS", .8, lambda: pad2(F("clang"), rec(K("metal-heavy-001"), .8), boom(.5, 70)*.5), True)
    fx("creakS", .5, lambda: rec("kenney-rpg-creak3", rate=.7)); fx("grabS", .55, lambda: pad2(F("whooshLow")*.4, dl(rec(OW("cloth-cloth-05"), 1.), .06))); fx("newsS", .5, lambda: pad2(*[dl(ding(m, .16)*.7, i*.11) for i, m in enumerate((79, 79, 84, 91))], F("swish")*.5)); fx("spitS", .6, lambda: fd(norm(bp(nz(.34), 900, 6500)*np.exp(-T(.34)/.1)*(.6+.4*np.sin(2*np.pi*47*T(.34)))), .004, .05)); fx("splat", .55, lambda: pad2(rec("rubberduck-general-100-2-sfx100v2-footstep-wet-02"), dl(F("dripBig")*.4, .12)))
    fx("gavelS", .95, lambda: F("gavel"), True); fx("scratchS", .7, lambda: F("scratch")); fx("cricketS", .3, lambda: fd(norm(sum(dl(fd(np.sin(2*np.pi*4300*T(.045))*np.sign(np.sin(2*np.pi*60*T(.045))+.3), .004, .01), x) if False else np.pad(np.sin(2*np.pi*4300*T(.045))*hann(.045), (int(x*SR), int((1.2-x-.045)*SR))) [:int(1.1*SR)] for x in (0, .07, .14, .55, .62, .69))), .01, .05), True); fx("clinkS", .55, lambda: pad2(rec(K("glass-light-001"), 1.), dl(rec(K("glass-light-003"), .5), .05)), True)
    def cough(): x, sr = sf.read(H/"crowd/cough-1.flac"); return norm(x)
    fx("coughS", .22, cough, True)
    lg("fireRoar", .6, lambda d: fd(norm(windy(d, 90, 420)+.6*windy(d, 600, 2400)*(.6+.4*np.sin(2*np.pi*11*T(d)))), .06, .4)); lg("rewindS", .4, lambda d: G["tape"](d, True)); lg("tickClock", .5, lambda d: pad2(np.zeros(int(d*SR)), *[dl(rec("kenney-interface-tick-002", 1 if i % 2 else .7, rate=.7), i*.25) for i in range(int(d/.25))])); lg("birdsS", .3, lambda d: pad2(np.zeros(int(d*SR)), rec("isaiah-birds-birds-isaiah658-0", 1.)[:int(d*SR)]))
    lg("wings", .3, lambda d: pad2(np.zeros(int(d*SR)), *[dl(fd(norm(lp(nz(.07), 1600)*hann(.07)), .01, .01)*(.6+.4*hash1(i)), i*.085) for i in range(int(d/.085))])); lg("snoreS", .35, lambda d: fd(norm(bp(nz(d), 180, 900)*(np.sin(2*np.pi*26*T(d)) > 0)*np.sin(np.pi*T(d)/d)**.7), .05, .1)); lg("steps", .6, lambda d: pad2(np.zeros(int(d*SR)), *[dl(rec(f"kenney-impact-footstep-concrete-00{i % 5}", .8), i*.14) for i in range(int(d/.14))]))
    # a word from many throats: one word cut out of several recordings, at many pitches, a little apart
    def words(n, gap=.12):
        x, _ = sf.read(H/f"crowd/{n}.flac"); hop = SR//100; r = np.sqrt(np.mean(x[:len(x)//hop*hop].reshape(-1, hop)**2, axis=1)); on = np.flatnonzero(r > .03*r.max()); c = np.flatnonzero(np.diff(on) > gap*100); return [norm(x[max(0, on[a]*hop-400):(on[b]+3)*hop]) for a, b in zip(np.r_[0, c+1], np.r_[c, len(on)-1])]
    def many(names, i, n=18, spread=.05, tail=1.):
        def f():
            src = [w[i if i < len(w) else -1] for w in (words(k) for k in names if (H/f"crowd/{k}.flac").exists())]; o = np.zeros(int((max(len(s) for s in src)/SR*1.3+.5)*SR)) if src else np.zeros(100)
            for j in range(n if src else 0): k = 2**(rng.uniform(-3.2, 3.2)/12); y = hp(lp(soxr.resample(src[j % len(src)], SR*k, SR), 6500), 150); a = int(abs(rng.normal(0, spread))*SR); y = y[:len(o)-a]; o[a:a+len(y)] += y*(.5+.5*rng.random())
            return norm(o)
        return f
    for i, k in enumerate((3, 2, 1)): fx(f"count{k}", .62, many(["y1-1", "y2-1", "y3-1"], i), True)
    for i, k in enumerate((5, 4, 3, 2)): fx(f"cnt{k}", .62, many(["y4-1", "y5-1"], i), True)
    fx("dongy", .7, many(["y6-1", "y7-1", "y8-1"], 0, 24, .07), True); fx("aww", .45, many(["y9-1", "y10-1"], 0, 16, .09), True)
