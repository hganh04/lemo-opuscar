"""Episode 3: afrobeats at 104, F major, written for this film: a log drum, shakers, rims, a palm-wine guitar and a kalimba that owns the tune. The commercial is a slow lie on strings and harp. While they sew, the beat is happy; under the television the drums drop out, and nobody notices. The race doubles it. Three seconds have no music, only the clock."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 104; b = 60/B; U = lambda i, v=.8, a=0.: (lambda m, d: note(i, m, d+.05, v, a))
CH = [(41, (57, 60, 65, 69)), (38, (57, 62, 65, 69)), (46, (58, 62, 65, 70)), (36, (55, 60, 64, 70))]
HOOK = [(0, 77, .5), (.75, 81, .5), (1.5, 84, .9), (2.5, 81, .4), (3, 79, .5), (3.75, 77, .9), (5, 74, .4), (5.5, 77, .5), (6.25, 81, .5), (7, 79, .9), (8, 77, .5), (8.75, 81, .5), (9.5, 86, .9), (10.5, 84, .4), (11, 81, .5), (11.75, 79, .9), (13, 77, .4), (13.5, 79, .5), (14.25, 76, .5), (15, 77, .9)]
SLOW = [(0, 77, 1), (1, 81, 1), (2, 84, 3), (5, 81, 1), (6, 79, 1), (7, 77, 2), (9, 74, 1), (10, 77, 1), (11, 81, 1), (12, 79, 3), (16, 77, 1), (17, 81, 1), (18, 86, 3), (21, 84, 1), (22, 81, 1), (23, 79, 1.5), (24.5, 76, 1), (25.5, 77, 4)]
def logd(m, d=.4): n = int((d+.08)*SR); t = np.arange(n)/SR; f = float(mf(m)); return np.tanh(2.4*np.sin(2*np.pi*np.cumsum(f*(1+.9*np.exp(-t/.018)))/SR)*np.exp(-t/(d*.55)))*np.clip((d+.08-t)/.06, 0, 1)*.8
def afro(c, a, e, g=1., kick=1., rim=1., sh=1., lg_=1.):
    for x in np.arange(a, e-.01, 4.):
        r = CH[int((x-a)//4) % 4][0]
        for q in (0, 1.5, 2.5): kick and x+q < e and c.p(I.kick(1), x+q, .8*g*kick)
        for q in (.75, 1.5, 3): rim and x+q < e and c.p(I.wood(74), x+q, .4*g*rim, -.2)
        for q in (1, 3): rim and x+q < e and c.p(I.clap(.8), x+q, .28*g*rim, .1)
        for q in np.arange(0, 4, .25): sh and x+q < e and c.p(I.brush(1, .07), x+q, (.3 if q % 1 == .5 else .16)*g*sh, .3)
        for q, m, d in ((0, 0, .5), (.75, 0, .3), (1.75, 7, .3), (2.5, 0, .5), (3.25, 5, .25), (3.5, 7, .3)): lg_ and x+q < e-.05 and c.p(logd(r+m, d), x+q, .62*g*lg_)
def palm(c, a, e, g=.3):
    for i in range(int(np.ceil((e-a)/4))):
        ms = CH[i % 4][1]
        for j, q in enumerate(np.arange(.25, 4, .5)): a+i*4+q < e-.1 and c.p(pl("acoustic_guitar", ms[(j*3) % 4]+12, .3, .75), a+i*4+q, g, -.3)
def pads(c, a, e, g=.16, ins="violas"):
    for i in range(int(np.ceil((e-a)/4))): a+i*4 < e-.4 and [c.p(note(ins, m, min(4, e-a-i*4)*c.b, .5, .25), a+i*4, g, -.25+.25*j) for j, m in enumerate(CH[i % 4][1][:3])]
def full(c, a, e, g=1., lead="kalimba", hk=.6): afro(c, a, e, g); palm(c, a, e, .3*g); pads(c, a, e, .15*g); lead and seq(c, U(lead, .9), HOOK, hk*g, .05, a, 16, e)
# 1 · slow motion: everything is won
cr = X("a1")+.08; c = Cue(N, 0, cr+.75, 84, .5, 1.6); n = c.n; [c.p(note("upright", m, .7, .7), i/3, .4, -.1) for i in range(int(n*3)) for m in (((53, 60, 65, 69, 65, 60), (50, 57, 62, 65, 62, 57), (46, 53, 58, 62, 58, 53), (48, 55, 60, 64, 60, 55))[(i//12) % 4][i % 6],)]; pads(c, 0, n, .26, "violins"); [c.p(note("french_horn", m, d*c.b, .8), q, .28) for q, m, d in ((0, 60, 1.5), (1.5, 65, 1.5), (3, 69, 2)) if q < n-.5]; [c.p(I.timp(41, 1), q, .4) for q in np.arange(0, n, 2)]; c.at(hit("clash", None, .9, 2.), cr, .4); c.out(M, -21, .003)
c = Cue(N, X("a2")+.1, A("rew"), 60, .6, 1.4); c.at(note("kalimba", 77, .8, .6), 0, .4); c.at(note("kalimba", 76, 1.4, .6), .42, .4); c.out(M, -31, .05)
# 2 · the order, the word
c = Cue(N, A("order")+.05, A("wow"), B, .16); n = c.n; afro(c, 0, n, .6, kick=.6, lg_=.8); palm(c, 0, n, .26); c.out(M, -26.5, .02)
c = Cue(N, A("wow"), A("perfume"), 72, .5, 1.6); L = c.t1-c.t0; [c.at(note("harp", 65+i*0+(0, 4, 7, 12, 16, 19, 24, 28)[i % 8], 1.6, .7), .1+i*.09, .3, -.3+.08*i) for i in range(8)]; [c.at(note("harp", 65+(0, 4, 7, 12, 16, 19, 24, 28)[i], 1.6, .7), L-.95+i*.1, .3, -.3+.08*i) for i in range(8)]; [c.at(note("violins", m, L, .4, .6), 0, .14) for m in (69, 72)]; c.out(M, -27, .1)
p0 = A("perfume"); tt = X("b3")+.35; c = Cue(N, p0, tt, 66, .7, 2.2); n = c.n; [c.p(note("violins", m, 3.8*c.b, .5, .9), q, .24) for q, ms in ((0, (65, 69, 76)), (4, (62, 69, 74))) for m in ms if q < n-1]; [c.p(note("cellos", m, 3.8*c.b, .5, .6), q, .24) for q, m in ((0, 41), (4, 46)) if q < n-1]; [c.p(I.rhodes(1.6, m), q, .22, .1) for q, m in ((1, 81), (1.5, 84), (2.5, 76), (4, 77), (4.75, 81), (5.5, 74)) if q < n-.4]; [c.p(sub(1.2, m, .8), q, .35) for q, m in ((0, 41), (2, 41), (4, 46)) if q < n-.4]; c.out(M, -25.5, .1)
c = Cue(N, tt, A("sniff")+.25, 66, .6, 2.); L = c.t1-c.t0; [c.at(note("harp", m, 2., .8), i*.06, .35, -.3+.05*i) for i, m in enumerate((53, 60, 65, 69, 72, 77, 81, 84, 89))]; [c.at(note("violins", m, L-.2, .7, .1), 0, .24) for m in (69, 72, 77)]; c.at(note("tubular_bells", 77, 2.4, .6), .1, .22); c.at(note("cellos", 41, L-.2, .6, .1), 0, .24); c.out(M, -22.5, .003)
# 2b · milk and coffee: a nose, a needle, eight seconds of the owner's commercial without its words (the recording is not in git: it is not ours to hand out), then the duck stops the record
c = Cue(N, A("sniff")+.3, X("k1")+.04, B, .3); n = c.n; [c.p(note("marimba", m, .25, .7), q, .4, .15) for q, m in enumerate((65, 69, 67, 72, 70, 74, 72, 77)) if q < n-.1]; c.out(M, -30, .003)
SONG = FILM/"out/nen.wav"   # seconds 8 to 21 of the commercial, the voice taken out
if not SONG.exists(): raise SystemExit("no song: take the voice out of the Ngôi Sao Phương Nam commercial with films/linh-dau/tools/tachloi.py (seconds 8 to 21) -> "+str(SONG))
# what the voice sang, for a violin and a flute an octave higher: (beat, note, beats)
SANG = [(0, 62, .5), (.55, 62, .42), (1, 62, .47), (1.5, 62, 1.02), (2.55, 65, .9), (3.5, 65, 1.05), (4.55, 60, 1.25), (5.85, 60, 1.1), (7.5, 62, .45), (7.95, 63, .65), (8.6, 62, .5), (9.1, 58, .5), (9.6, 62, .27), (9.87, 63, .58), (10.45, 62, .55), (11, 58, .55), (11.55, 62, .35), (11.9, 63, .7), (12.6, 62, .4), (13, 58, 1.5), (14.5, 60, 1.3), (16.05, 60, .42), (16.5, 62, 1.6)]
def lead(n, beat0, b_=60/130):
    y = np.zeros((n, 2))
    for q, m, d in SANG:
        a = int((beat0+q*b_-.03)*SR); L = d*b_+.07; v = .62+.1*(m >= 63)+.06*(d > 1)
        for ins, up_, g, p in (("violin", 12, 1., -.12), ("flute", 12, .5, .16), ("violins", 12, .32, 0.)):
            x = note(ins, m+up_, L, v, .03); x = x if x.ndim == 1 else x.mean(1); e = min(n, a+len(x)); y[a:e] += (x[:e-a, None]*g)*np.array([[1-max(0, p), 1+min(0, p)]])
    return y+reverb(y, 1.8, .5)[:n]*.22
def song(d0, ndl, scr=16*60/130+.36, beat0=10.947-8, stop=.62, lv=-18.5):   # d0: the first beat, ndl: the needle comes down, scr: seconds after d0 when the wing lands (SCR in caphe.js), stop: how long it rubs
    import soundfile as sf
    x, _ = sf.read(SONG); l_ = lead(len(x), beat0); k0, k1 = int(beat0*SR), int((beat0+7.4)*SR); rms = lambda y: np.sqrt((y[k0:k1]**2).mean()); x = x+l_*(rms(x)/rms(l_))*.8; pre = .62; T0 = d0-pre; n = int((pre+scr+1.1)*SR); t = np.arange(n)/SR-pre; u = np.clip(t-scr, 0, None); pos = np.minimum(t, scr)+.13*np.sin(31*np.minimum(u, stop))*(1-np.minimum(u, stop)/stop*.45); v = np.clip(u-stop, 0, .34); pos = pos+1.1*(v-v**2/.68)
    i = (beat0+pos)*SR; y = np.stack([np.interp(i, np.arange(len(x)), x[:, k]) for k in (0, 1)], 1); y *= np.clip((stop+.36-u)/.12, 0, 1)[:, None]*np.clip((t+pre)/.25, 0, 1)[:, None]
    old = np.stack([bp(y[:, k], 420, 2600) for k in (0, 1)], 1)*1.5; w = ss_(np.clip((t+.12)/.12, 0, 1))[:, None]; y = old*(1-w)+y*w   # it comes out of a small horn until the first beat
    r = np.sqrt((y[int(pre*SR):int((pre+scr)*SR)]**2).mean()); y *= 10**(lv/20)/r; a = int(T0*SR); M[a:a+n] += y
    k = int((d0-ndl+.1)*SR); cr_ = (rng.random(k) > .9991)*rng.standard_normal(k); cr_ = lp(np.convolve(cr_, np.exp(-np.arange(90)/14), "same"), 7000)*.16+lp(rng.standard_normal(k), 900)*.006; a = int(ndl*SR); M[a:a+k] += (cr_*np.clip((k-np.arange(k))/(.1*SR), 0, 1))[:, None]
ss_ = lambda q: q*q*(3-2*q)
song(A("dance"), X("k1")+.1)
# 3 · one letter too many
c = Cue(N, A("typo")+.05, X("c1", .55), B, .16); n = c.n; [c.p(note("marimba", m, .3, .8), q+x, .45, .15) for x in np.arange(0, n, 4) for q, m in ((0, 65), (.75, 69), (1.5, 72), (2.5, 69), (3.25, 67)) if q+x < n-.1]; c.out(M, -28, .003)
c = Cue(N, X("c1", .55), A("late"), 60, .4, 1.); [c.at(note("marimba", m, .4, .9), s, .5) for s, m in ((0, 71), (.16, 70), (.32, 69), (.48, 63))]; c.at(note("cellos_spic", 39, .4, .9), .48, .6); c.out(M, -25, .2)
c = Cue(N, A("late")+.05, A("night"), B, .16); n = c.n; afro(c, 0, n, .6, kick=.8); palm(c, 0, n, .24); [c.p(I.snare(1), q, .05+.35*(q-(n-3))/3) for q in np.arange(max(0, n-3), n, .25)]; c.out(M, -26, .003)
# 4 · two nights; under the television the floor goes
t7, t10 = 7.5, 10.6; c = Cue(N, A("night"), A("night")+t7*b, B, .18); n = c.n; full(c, 0, n, 1.05); c.at(hit("clash", None, .8, 1.8), 0, .3); c.out(M, -20.5, .003)
c = Cue(N, A("night")+t7*b, A("night")+t10*b, B, .5, 1.6); n = c.n; seq(c, U("kalimba", .7), [(q-7.5+0, m, d) for q, m, d in HOOK if q >= 7.5], .5, .05, 0, None, n); c.at(note("violins", 77, c.t1-c.t0, .35, .5), 0, .14); c.at(note("contrabass", 38, c.t1-c.t0, .5, .8), 0, .3); c.out(M, -27, .02)
c = Cue(N, A("night")+t10*b, A("chair"), B, .18); n = c.n; full(c, 0, n, 1.1); seq(c, U("flute", .8), HOOK, .25, .2, 0, 16, n); c.out(M, -20.5, .003)
# 5 · yesterday
c = Cue(N, X("d1")+.05, V["d3"]-.15, 60, .4, 1.); [c.at(note("bassoon", m, .5, .7, .02), s, .35) for s, m in ((0, 53), (.4, 52), (.8, 50))]; c.at(note("contrabass", 38, c.t1-c.t0, .6, .3), .8, .35); c.out(M, -28.5, .1)
c = Cue(N, V["d3"]-.1, A("quiz"), B, .18); n = c.n; [c.p(note("marimba", m, .3, .8), q+x, .4, .15) for x in np.arange(0, n, 4) for q, m in ((0, 65), (.75, 69), (1.5, 72), (2.5, 69), (3.25, 67)) if q+x < n-.1]; [c.p(logd(41, .4), q, .5) for q in np.arange(0, n, 2)]; c.out(M, -27.5, .02)
q0 = A("quiz"); go = X("q1")+.15; c = Cue(N, q0, Z("quiz"), B, .14); gg = (go-q0)/b; afro(c, 0, gg-.5, .55); palm(c, 0, gg-.5, .22)
for i in range(5): t_ = go-q0+i; m = 65+(0, 4, 5, 7, 9)[i]; c.at(I.kick(1), t_, .8); c.at(I.wood(74), t_+.5, .5); c.at(note("kalimba", m, .4, .9), t_, .7); c.at(note("kalimba", m+12, .3, .8), t_+.5, .45); c.at(logd(m-24, .4), t_, .6); [c.at(I.brush(1, .07), t_+j*(.25 if i < 3 else .125), .2+.04*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .3); c.out(M, -23, .03)
c = Cue(N, A("rule")+.02, A("ask")-.1, B, .18); n = c.n; afro(c, 0, n, .5, kick=.7); palm(c, 0, n, .24); seq(c, U("kalimba", .8), HOOK, .4, .05, 0, 16, n); c.out(M, -26.5, .4)
# 6 · one morning
f0 = V["f1"]-.2; c = Cue(N, V["e1"]+.2, f0, 62, .7, 2.2); n = c.n; k = (A("photo")+.1-c.t0)/c.b; [c.p(note("upright", m, 3.4*c.b, .32), q+x, .45, -.15) for x in np.arange(0, n, 16) for q, ms in ((0, (50, 57, 65)), (4, (46, 53, 62)), (8, (41, 53, 60)), (12, (48, 55, 64))) for m in ms if q+x < n-1.5]; seq(c, U("upright", .42), SLOW, .5, .1, k, None, n-1); c.at(note("cellos", 50, c.t1-c.t0-c.b*k, .4, 1.5), k*c.b, .14); seq(c, U("violin", .4, .1), [(q, m, d) for q, m, d in SLOW if q >= 9], .16, .2, k, None, n-1); c.out(M, -27, .3)
c = Cue(N, f0, A("race"), B, .2, .5); n = c.n; d0 = (A("due")-c.t0)/b; afro(c, 0, d0, .5, kick=.5, rim=0, lg_=0); [c.p(I.tom(41, 1), q, .5) for q in np.arange(0, d0, 1)]; pads(c, 0, n, .2); afro(c, d0, n, .9); palm(c, d0, n, .28); seq(c, U("kalimba", .9), HOOK, .5, .05, d0, 16, n); [c.p(I.snare(1), q, .05+.4*(q-(n-4))/4) for q in np.arange(max(d0, n-4), n, .25)]; c.at(riser(1.8, 300, 9000), c.t1-c.t0-1.82, .35); c.out(M, -23.5, .01)
# 7 · 7:57
c = Cue(N, A("race"), A("door"), 156, .18, .4); n = c.n; [c.p(I.kick(1), q, .85) for q in np.arange(0, n, 1)]; [c.p(I.clap(1), q, .4) for q in np.arange(1, n, 2)]; [c.p(I.brush(1, .06), q, .26, .3) for q in np.arange(0, n, .25)]; [c.p(I.tom(41+(i*5) % 12, 1), i*.5, .35, -.2+.1*(i % 5)) for i in range(int(n*2)) if i % 8 in (3, 6, 7)]; [c.p(logd(CH[(i//4) % 4][0]+(0, 0, 7, 12)[i % 4], .25), i, .6) for i in range(int(n))]; [c.p(note("marimba", 77+(0, 4, 7, 9, 7, 4, 2, 0)[i % 8]+(2 if (i//16) % 2 else 0), .15, .9), i*.5, .4, .15) for i in range(int(n*2))]; [c.p(note("violins_spic", CH[(i//8) % 4][1][i % 4]+12, .12, .8), i*.5, .22, -.2) for i in range(int(n*2))]; c.at(riser(2.4, 300, 9500), c.t1-c.t0-2.42, .4); c.out(M, -20.5, .003)
op = A("door")+1.78; c = Cue(N, op, A("star")+.1, B, .22, .6); n = c.n; full(c, 0, n, 1.); [c.at(note("violins", m, 2.2, .8, .03), 0, .24) for m in (69, 72, 77, 81)]; [c.at(note("harp", m, 1.6, .8), i*.04, .25) for i, m in enumerate((65, 69, 72, 77, 81, 84, 89))]; c.at(hit("clash", None, .9, 2.4), 0, .45); c.out(M, -22, .3)
c = Cue(N, A("star")+.2, A("fun"), 76, .6, 1.8); n = c.n; seq(c, U("kalimba", .6), SLOW, .5, .05, 0, None, n-.5); [c.p(note("guitar_nylon", m, 1.8*c.b, .5), q+x+j*.06, .3, -.2) for x in np.arange(0, n, 8) for q, ms in ((0, (53, 60, 69)), (2, (50, 57, 65)), (4, (46, 58, 65)), (6, (48, 55, 64))) for j, m in enumerate(ms) if q+x < n-.8]; c.at(riser(1.2, 400, 7000), c.t1-c.t0-1.22, .2); c.out(M, -27, .02)
# 8 · the race that could not wait
f = A("fun"); c = Cue(N, f, A("thanks")+.1, B, .2, .5); n = c.n; full(c, 0, n, 1.15); seq(c, U("flute", .85), HOOK, .28, .2, 0, 16, n); seq(c, U("violins", .8), HOOK, .24, -.2, 0, 16, n); [c.p(I.clap(1), q, .3, .2) for q in np.arange(1, n, 2)]; c.at(hit("clash", None, .95, 2.), 0, .4); c.at(hit("clash", None, .95, 2.), 4.5, .4); c.out(M, -19.5, .3)
c = Cue(N, A("thanks")+.1, A("class"), 76, .6, 1.8); n = c.n; seq(c, U("kalimba", .55), [(q, m, d) for q, m, d in SLOW], .45, .05, .2, None, n-.3); [c.at(note("violas", m, c.t1-c.t0, .4, .5), 0, .14) for m in (57, 60)]; c.out(M, -27.5, .3)
# 9 · the first lecture
c = Cue(N, A("class")+.9, V["h1"]-.1, 88, .3); n = c.n; [c.p(note("jazz_bass", m, .45, .85), q, .7) for q, m in ((0, 41), (1, 44), (2, 46), (3, 47), (4, 48)) if q < n-.1]; c.at(riser(min(1.2, c.t1-c.t0), 300, 6000), max(0, c.t1-c.t0-1.2), .2); c.out(M, -28, .003)
c = Cue(N, A("thay")+.3, A("guess"), 96, .3); n = c.n; [c.p(note("jazz_bass", m, .45, .85), q+x, .7) for x in np.arange(0, n, 8) for q, m in ((0, 41), (1.5, 41), (2, 44), (3.5, 45), (4, 36), (5.5, 36), (6, 38), (7, 40)) if q+x < n-.2]; [c.p(I.brush(1), q, .22, .2) for q in np.arange(1, n, 2)]; [c.p(I.wood(79), q, .16, .3) for q in np.arange(1, n, 2)]; c.out(M, -28, .03)
c = Cue(N, A("guess")+.05, V["h5"]-.02, B, .18); n = c.n; afro(c, 0, n, .5, kick=.5, lg_=.7); palm(c, 0, n, .24); c.out(M, -26.5, .02)
e = X("h5"); c = Cue(N, V["h5"]-.02, DUR, B, .22, .5); n = c.n; k = (e+.15-c.t0)/b; afro(c, 0, k, .5, kick=.5); m1 = min(n-1., k+4.75); full(c, k, m1, 1.1); seq(c, U("flute", .85), HOOK, .25, .2, k, 16, m1); c.at(hit("clash", None, .9, 2.), k*b, .35); c.p(logd(41, .5), m1, .8); [c.p(note("kalimba", m, .8, .9), m1, .4) for m in (77, 81, 84)]; c.out(M, -21, .3)
done(M)
