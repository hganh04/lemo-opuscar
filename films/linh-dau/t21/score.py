"""New Year film: festival pop at 128, G major, written round the tune of "Auld Lang Syne" (traditional; Robert Burns 1788, melody published 1799: public domain), which children here sing as "Ò e, Rô-be đánh đu". A music box has it by the river; pumped chords carry it round the world; London answers with the Westminster chime (1793, public domain); one piano plays it in the square where nobody speaks; at the last midnight everybody has it."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 128; b = 60/B; U = lambda i, v=.8, a=0.: (lambda m, d: note(i, m, d+.05, v, a))
# the tune, beats from the first bar (its pick-up is on −1)
V1 = [(-1, 62, 1), (0, 67, 1.5), (1.5, 67, .5), (2, 67, 1), (3, 71, 1), (4, 69, 1.5), (5.5, 67, .5), (6, 69, 1), (7, 71, 1), (8, 67, 1.5), (9.5, 67, .5), (10, 71, 1), (11, 74, 1), (12, 76, 3)]
V2 = [(15, 76, 1), (16, 74, 1.5), (17.5, 71, .5), (18, 71, 1), (19, 67, 1), (20, 69, 1.5), (21.5, 67, .5), (22, 69, 1), (23, 71, 1), (24, 67, 1.5), (25.5, 64, .5), (26, 64, 1), (27, 62, 1), (28, 67, 3)]
CHO = [(-1, 76, 1), (0, 74, 1.5), (1.5, 71, .5), (2, 71, 1), (3, 67, 1), (4, 69, 1.5), (5.5, 67, .5), (6, 69, 1), (7, 76, 1), (8, 74, 1.5), (9.5, 71, .5), (10, 71, 1), (11, 74, 1), (12, 76, 3), (15, 79, 1), (16, 74, 1.5), (17.5, 71, .5), (18, 71, 1), (19, 67, 1), (20, 69, 1.5), (21.5, 67, .5), (22, 69, 1), (23, 71, 1), (24, 67, 1.5), (25.5, 64, .5), (26, 64, 1), (27, 62, 1), (28, 67, 3)]
TUNE = V1+V2; CHORDS = [(43, (59, 62, 67, 74)), (38, (57, 62, 66, 74)), (43, (59, 62, 67, 71)), (36, (55, 60, 64, 76)), (43, (59, 62, 67, 74)), (38, (57, 62, 66, 69)), (40, (55, 59, 64, 67)), (43, (59, 62, 67, 71))]
def ssaw(ms, d, cut=5200, v=1.):   # seven saws to a note, wide and bright
    n = int((d+.08)*SR); t = np.arange(n)/SR; x = sum(I.saw(float(mf(m+dt))*t+hash_(m*7+i)) for m in ms for i, dt in enumerate((-.13, -.08, -.03, 0, .04, .09, .14))); return lp(x/(3.2*len(ms)**.5), cut)*np.clip(t/.006, 0, 1)*np.clip((d+.08-t)/.08, 0, 1)*v*.6
def hash_(i): return float(np.modf(abs(np.sin(i*12.9898+4.1)*43758.5453))[0])
def lead(m, d): n = int((d+.1)*SR); t = np.arange(n)/SR; vib = m+.12*np.clip((t-.18)/.15, 0, 1)*np.sin(2*np.pi*5.6*t); p = np.cumsum(mf(vib))/SR; return lp(I.saw(p)+I.saw(p*1.006)+.8*I.saw(p*.5)+.5*np.sin(2*np.pi*p), 5600)*np.clip(t/.006, 0, 1)*np.clip((d+.1-t)/.1, 0, 1)*.33
def pumped(ms, d, cut=5200, depth=.85):   # the kick pushes the chord down on every beat
    x = ssaw(ms, d, cut); t = np.arange(len(x))/SR; u = (t/b) % 1; return x*(1-depth*np.exp(-u/.22))
def low(m, d): n = int((d+.05)*SR); t = np.arange(n)/SR; f = float(mf(m)); return np.tanh(1.8*(np.sin(2*np.pi*f*t)+.5*lp(I.saw(f*t), 700)))*np.clip(t/.004, 0, 1)*np.clip((d+.05-t)/.05, 0, 1)*.6
def beat(c, a, e, g=1., sn=1., h=1., ghost=0):   # four on the floor
    for x in np.arange(a, e-.01, 1.): c.p(I.kick(1), x, .95*g); h and x+.5 < e and c.p(hat(1, True), x+.5, .2*g*h, .1)
    for x in np.arange(a, e-.01, .25): h and c.p(hat(1), x, .07*g*h, -.2)
    for x in np.arange(a+1, e-.01, 2.): sn and (c.p(I.clap(1), x, .6*g*sn), c.p(I.snare(.7), x, .25*g*sn))
def bassl(c, a, e, g=.6, off=0):
    for i in range(int(np.ceil((e-a)/4))):
        r = CHORDS[(i+off) % 8][0]
        for q in np.arange(0, 4, .5):
            if q % 1 and a+i*4+q < e-.05: c.p(low(r-(12 if r > 42 else 0), .42*b), a+i*4+q, g)
def chd(c, a, e, g=.4, cut=5200, off=0, depth=.85):
    for i in range(int(np.ceil((e-a)/4))):
        d = min(4, e-a-i*4)
        if d > .2: x = pumped(CHORDS[(i+off) % 8][1], d*c.b, cut, depth); c.p(x, a+i*4, g, -.25); c.p(np.roll(x, 420), a+i*4, g*.9, .25)
def drop(c, a, e, g=1., tune=CHO, tg=.5, bells=1): beat(c, a, e, g); bassl(c, a, e, .62*g); chd(c, a, e, .36*g); seq(c, lead, tune, tg*g, 0, a, 32, e); bells and seq(c, lambda m, d: note("glockenspiel", m+12, .5, .7), tune, .16*g, .3, a, 32, e)
def roll_(c, a, e, g=.5):   # a snare that runs towards the bar line
    n = e-a
    for x in np.arange(a, e-.01, .25 if n > 2 else .125): c.p(I.snare(1), x, g*(.12+.88*((x-a)/n)**1.6))
    c.at(riser(n*c.b, 260, 9000), a*c.b, g*.8)
strum = lambda c, ms, x, g=.3, up=0: [c.at(pl("nylon_guitar", m, 1.1, .75), x*c.b+i*.014, g, .15) for i, m in enumerate(ms if not up else ms[::-1])]
# 1 · a million people
c = Cue(N, 0, Z("hook"), B, .2, .5); n = c.n; drop(c, 0, n, 1., [(q, m, d) for q, m, d in CHO if q >= 0]); c.at(hit("clash", None, .9, 2.), 0, .4); c.out(M, -19.5, .02)
# 2 · the river
c = Cue(N, A("vow")+.05, A("fly"), 96, .3, .8); n = c.n; seq(c, U("music_box", .8), TUNE, .5, .1, 1, 32, n); [strum(c, CHORDS[i % 8][1], 1+i*4+q, .2 if q else .28, q > 0) for i in range(int(n/4)+1) for q in (0, 1.5, 2.5) if 1+i*4+q < n-.4]; [c.p(note("jazz_bass", CHORDS[i % 8][0], 1.4*c.b, .8), 1+i*4+q, .5) for i in range(int(n/4)+1) for q in (0, 2.5) if 1+i*4+q < n-.4]; [c.p(I.brush(.8), x, .1, .2) for x in np.arange(1, n, 1)]; c.out(M, -27, .1)
D0 = V["d1"]; c = Cue(N, A("fly"), D0-2.12, B, .18); n = c.n; [c.p(note("violins_pizz", (67, 71, 74, 79)[i % 4], .16, .8), i*.5, .3, .2*(-1)**i) for i in range(int(n*2))]; [c.p(I.kick(1), x, .45) for x in np.arange(0, n, 1)]; c.at(riser(c.t1-c.t0, 200, 5000), 0, .22); c.out(M, -26.5, .02)
c = Cue(N, D0-2.1, D0, 60/.7, .3, .8); L = c.t1-c.t0; [c.at(I.timp(m, 1.), i*.7, .7) for i, m in enumerate((38, 38, 38))]; [c.at(I.snare(1), x, .06+.5*(x/L)**2) for x in np.arange(0, L-.02, .0875)]; c.at(riser(L, 250, 9500), 0, .5); c.at(note("violins_trem", 74, L, .7, .3), 0, .15); c.out(M, -23.5, .003)
c = Cue(N, D0, A("broke"), B, .22, .6); n = c.n; drop(c, 0, n, 1.1, V1+V2, .5); c.at(hit("clash", None, .95, 2.4), 0, .5); [c.p(I.brass(1.6, (67, 71, 74), 1, 4200), q, .28) for q in (0,)]; c.out(M, -18.5, .02)
# 3 · one minute later
c = Cue(N, V["e1"]-.05, A("news"), 96, .2); n = c.n; [c.p(note("jazz_bass", m, .35, .85), q, .7) for q, m in ((0, 43), (1, 47), (2, 50), (3, 47)) if q < n-.2]; [c.p(note("vibraphone", m, .5, .6), 2+i*.5, .3, .2) for i, m in enumerate((71, 74)) if 2+i*.5 < n-.2]; c.out(M, -27, .1)
c = Cue(N, A("news"), A("spit")+.1, B, .15); n = c.n; [c.p(I.kick(1), x, .6) for x in np.arange(0, n, 1)]; [c.p(note("violins_spic", (67, 67, 74, 67, 70, 67, 74, 77)[i % 8], .12, .85), i*.5, .3, -.1) for i in range(int(n*2))]; [c.p(I.brass(.3, (55, 62, 67), 1, 3600), q, .3) for q in np.arange(0, n-.3, 4)]; bassl(c, 0, n, .45); c.out(M, -26, .003)
c = Cue(N, A("spit")+.36, A("quiz"), B, .16); n = c.n; c.at(I.brass(.5, (62, 65, 68), 1, 4200), 0, .5); [c.p(note("bassoon", m, .2, .85), 2+i, .5, .1) for i, m in enumerate((43, 46, 45, 44, 43, 42)) if 2+i < n-.2]; [c.p(I.wood(84), x, .16, .3) for x in np.arange(2.5, n, 1)]; c.out(M, -27.5, .03)
# 4 · five seconds; the rule
q0 = A("quiz"); go = X("q1")+.15; c = Cue(N, q0, Z("quiz"), B, .15); gg = (go-q0)/b; beat(c, 0, gg-.5, .5, .5); bassl(c, 0, gg-.5, .45); chd(c, 0, gg-.5, .14, 1500)
for i in range(5): t_ = go-q0+i; m = 67+(0, 2, 4, 5, 7)[i]; c.at(I.kick(1), t_, .8); c.at(I.clap(1), t_+.5, .4); c.at(note("vibraphone", m, .3, .9), t_, .5); c.at(note("vibraphone", m+12, .2, .8), t_+.5, .35); c.at(low(m-36, .35), t_, .5); [c.at(hat(1), t_+j*(.25 if i < 3 else .125), .1+.03*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .3); c.out(M, -23.5, .03)
c = Cue(N, A("rule"), A("guard"), B, .2); n = c.n; beat(c, 0, n, .5, .7); bassl(c, 0, n, .5); chd(c, 0, n, .2, 2400); seq(c, U("vibraphone", .8), TUNE, .4, .1, 1, 32, n); c.out(M, -25.5, .1)
# 5 · he knows; the dragon
c = Cue(N, A("guard")+.05, A("takeoff"), 104, .25); n = c.n; [c.p(note("jazz_bass", m, .4, .85), x+q, .7) for x in np.arange(0, n, 8) for q, m in ((0, 43), (1.5, 46), (2, 47), (3.5, 48), (4, 50), (5.5, 48), (6, 46), (7, 45)) if x+q < n-.2]; [c.p(I.wood(79), x, .16, .3) for x in np.arange(1, n, 2)]; [c.p(note("violins_pizz", m, .2, .7), x+q, .25, -.2) for x in np.arange(0, n, 8) for q, m in ((2.5, 74), (3, 77), (6.5, 74)) if x+q < n-.2]; c.out(M, -28, .05)
go = X("g2")+.08; c = Cue(N, A("takeoff"), go, B, .2); L = c.t1-c.t0; c.at(riser(L, 200, 8000), 0, .5); [c.at(I.timp(38, .9), x, .5) for x in np.arange(0, L-.05, b/2)]; c.at(note("violins_trem", 74, L, .7, .2), 0, .2); c.out(M, -25.5, .003)
w0 = A("wait"); c = Cue(N, go, w0, B, .22, .6); n = c.n; drop(c, 0, n, 1.1, CHO); c.at(hit("clash", None, .95, 2.), 0, .45); c.at(braam(1.2, (31, 43, 50)), 0, .35); c.out(M, -18.5, .4)
c = Cue(N, w0+.05, A("chase"), B, .3, .8); n = c.n; k0 = (w0-go)/b; seq(c, U("music_box", .7), [(q, m, d) for q, m, d in V1 if q >= 0], .4, .1, .5, None, n); c.at(note("violas", 62, c.t1-c.t0, .4, .5), 0, .15); roll_(c, max(0, n-3), n, .4); c.out(M, -27, .003)
c = Cue(N, A("chase"), A("ben"), B, .22, .6); n = c.n; kd = (A("dubai")-c.t0)/b; kp = (X("h1", .5)-c.t0)/b; drop(c, 0, n, 1., CHO, .42)
for x in np.arange(kd, kp, 1.): [c.p(I.tom(m, .8), x+q, .28, .3) for q, m in ((0, 50), (.375, 57), (.75, 57)) if x+q < kp]
[c.p(note("accordion", m, .8*c.b, .8), kp+q, .3, -.3) for q, m in ((0, 71), (.75, 74), (1.5, 79), (2.5, 78)) if kp+q < n-.2]; c.out(M, -21, .05)
# 6 · London
c = Cue(N, A("ben")+.05, V["i3"]-.1, 84, .4, 1.6); n = c.n; [c.p(note("tubular_bells", m, 1.6*c.b, .8), .4+i, .6) for i, m in enumerate((71, 69, 67, 62, 67, 69, 71, 67)) if .4+i < n-.2]; [c.p(note("violins_pizz", 55 if i % 2 else 50, .16, .7), i*.5, .22, .2) for i in range(int(n*2))]; [c.p(note("bassoon", m, .3, .8), q, .3) for q, m in ((3, 43), (4, 42), (5, 41), (6, 43)) if q < n-.2]; c.out(M, -26.5, .2)
c = Cue(N, V["i3"]-.05, A("bong"), B, .2); L = c.t1-c.t0; c.at(riser(L, 220, 9000), 0, .5); n = c.n; roll_(c, max(0, n-4), n, .6); c.out(M, -25, .003)
c = Cue(N, A("bong"), A("square"), B, .24, .8); n = c.n; drop(c, 0, n, 1., CHO, .42); [c.p(note("tubular_bells", m, 1., .8), i, .3) for i, m in enumerate((67, 71, 69, 62)) if i < n]; c.out(M, -20, .05)
# 7 · the last five seconds, and nothing
fz = X("j1")+.2; c = Cue(N, A("square"), A("stop")+.2, B, .2, .5); n = c.n; beat(c, 0, n-2, .8, .8); bassl(c, 0, n, .5, 3); chd(c, 0, n, .3, 3600, 3); roll_(c, 0, n, .75); c.out(M, -21, .003)
c = Cue(N, A("stop")+.2, fz, B, .2, .4); L = c.t1-c.t0; c.at(note("violins_trem", 79, L, .8, .05), 0, .3); c.at(note("violins_trem", 78, L, .8, .05), 0, .25); c.at(low(26, L), 0, .4); [c.at(I.timp(38, .9), x, .5) for x in np.arange(0, L-.04, b/2)]; c.out(M, -25, .002)
hc = A("hands")+1.95; c = Cue(N, A("hands")+.05, hc, 112, .2); n = c.n; [c.p(note("bassoon", m, .22, .85), i*.5, .45, .1) for i, m in enumerate((43, 47, 50, 47, 45, 48)) if i*.5 < n-.1]; c.out(M, -27, .01)
c = Cue(N, hc, A("call"), B, .2, .5); n = c.n; [c.p(I.brass(.32, ms, 1, 4600), q, .5) for q, ms in ((0, (67, 71, 74)), (.75, (67, 71, 74)), (1.5, (69, 74, 78)))]; [c.p(I.clap(1), q, .5) for q in (0, .75, 1.5)]; c.out(M, -23, .05)
# 8 · noon, and a cup without ice
c = Cue(N, A("call")+.35, A("quiet"), 84, .3, .9); n = c.n; seq(c, U("kalimba", .8), [(q, m, d) for q, m, d in TUNE if q >= 0], .5, .1, .5, None, n-.5); [strum(c, CHORDS[i % 8][1][:3], .5+i*4, .16) for i in range(int(n/4)+1) if .5+i*4 < n-1]; c.out(M, -28.5, .5)
c = Cue(N, A("quiet")+.35, A("amend"), 58, .5, 1.8); n = c.n; seq(c, U("upright", .42), [(q*.75, m, d*.9) for q, m, d in V1 if q >= 0], .6, 0, 0, None, n); [c.p(note("upright", m, 2.6*c.b, .28), q*.75, .36, -.15) for q, ms in ((0, (43, 55, 59)), (4, (38, 54, 57)), (8, (43, 55, 59)), (12, (36, 55, 60))) for m in ms if q*.75 < n-.6]; c.at(note("violas", 59, c.t1-c.t0, .32, 1.2), 0, .14); c.at(note("cello", 43, c.t1-c.t0, .32, 1.2), 0, .16); c.out(M, -27, .9)
# 9 · amended
td = A("pass")+1.05; c = Cue(N, A("amend")+.1, td, B, .3, .9); n = c.n; kw = (V["m4"]-c.t0)/b; hb = n-np.ceil(n/4)*4; bars = [x for x in np.arange(hb, n-.1, 4.) if x > -.1]
for i, x in enumerate(bars): ms = CHORDS[(i+8-len(bars) % 8) % 8]; g = .25+.75*i/max(1, len(bars)-1); [c.p(note("upright", m, 3.6*c.b, .4+.3*g), x, .34) for m in (ms[0],)+ms[1][:3]]; [c.p(note("violins", m, 3.9*c.b, .4+.35*g, .3), x, .16*g, .2) for m in ms[1][1:]]; [c.p(I.clap(1), x+q, .3*g) for q in (1, 3) if i > 1 and x+q < n-.1]; [c.p(I.kick(1), x+q, .5*g) for q in range(4) if i > 2 and x+q < n-.1]
roll_(c, n-5, n, .7); c.out(M, -23.5, .003)
# 10 · midnight
c = Cue(N, td, Z("earth"), B, .24, .8); n = c.n; drop(c, 0, n, 1.15, V1+CHO[:0]+[(q+16, m, d) for q, m, d in CHO if q >= -1], .55); [c.p(I.brass(1.7, ms, 1, 4600), q, .26, -.1) for q, ms in ((0, (67, 71, 74)), (4, (66, 69, 74)), (8, (67, 71, 74)), (12, (67, 72, 76))) if q < n-1]; [c.p(note("tubular_bells", m, 1.2, .8), q, .24, .2) for q, m, d in V1 if 0 <= q < n-1]; c.at(hit("clash", None, 1., 2.6), 0, .55); c.at(sub(1.2, 31, 1., -7), 0, .7); c.out(M, -17.5, .5)
# 11 · noon again
c = Cue(N, A("home")+.1, A("carter")+.1, 112, .25, .6); n = c.n; seq(c, U("kalimba", .9), CHO, .5, .1, 1, 32, n); [strum(c, CHORDS[i % 8][1], 1+i*4+q, .26 if q in (0, 2) else .17, q % 1 > 0) for i in range(int(n/4)+1) for q in (0, 1, 1.5, 2.5, 3, 3.5) if 1+i*4+q < n-.3]; [c.p(note("jazz_bass", CHORDS[i % 8][0]+d, .5, .85), 1+i*4+q, .6) for i in range(int(n/4)+1) for q, d in ((0, 0), (2, 7)) if 1+i*4+q < n-.3]; [c.p(I.clap(1), x, .22) for x in np.arange(2, n, 2)]; [c.p(I.tamb(.8), x, .09, .3) for x in np.arange(1, n, .5)]; c.out(M, -25.5, .1)
c = Cue(N, A("carter")+.15, DUR, 112, .25, .6); n = c.n; e = n-4.3; beat(c, 0, e, .42, .6); [strum(c, CHORDS[i % 8][1], i*4+q, .26 if q in (0, 2) else .17, q % 1 > 0) for i in range(int(n/4)+1) for q in (0, 1, 1.5, 2.5, 3, 3.5) if i*4+q < e]; [c.p(note("jazz_bass", CHORDS[i % 8][0]+d, .5, .85), i*4+q, .6) for i in range(int(n/4)+1) for q, d in ((0, 0), (2, 7)) if i*4+q < e]; seq(c, U("kalimba", .9), CHO, .45, .1, 1, 32, e); [c.p(note("kalimba", m, .5, .9), e+q, .6, .1) for q, m in ((0, 62), (.5, 67), (1, 71), (1.5, 74), (2, 79))]; strum(c, (43, 59, 62, 67, 71), e+2, .4); c.p(note("glockenspiel", 91, 1., .8), e+2, .25); c.out(M, -25.5, .02)
done(M)
