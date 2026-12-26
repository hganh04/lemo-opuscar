"""Original score of episode 14 -> out/score.wav. One melody, no words, D major pentatonic, 124 beats a minute for all of it.
1996 is the same melody at half time (62): a Vietnamese ballad of the nineties, nylon guitar, glassy electric piano, monochord, brushes. The ice plays it on glass. The race plays it as melodic techno.
Yên's five notes (episodes 9 and 13) are its first bar. Four seconds before midnight there is nothing."""
import json
from band import *
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
B = 124; b = 60/B; HB = 62
# beats of the ballad (62); the race reads the same list in beats of 124, twice as wide
SONG = [(0, 69, 1), (1, 71, .5), (1.5, 74, 1.5), (3, 71, .5), (3.5, 69, .5), (4, 66, 1.5), (5.5, 69, .5), (6, 71, 2),
        (8, 74, 1), (9, 76, .5), (9.5, 78, 1.5), (11, 76, .5), (11.5, 74, .5), (12, 71, 1), (13, 74, .5), (13.5, 76, .5), (14, 74, 2)]
CD = [(38, 62, 66, 69), (47, 62, 66, 71), (43, 62, 67, 71), (45, 61, 64, 69)]                       # D  Bm  G  A, one bar each
CM = [(47, 62, 66, 71), (43, 62, 67, 71), (40, 59, 64, 67), (42, 61, 66, 69)]                       # the sad turn: Bm G Em F#m
def bau(d, m, v=1., bend=-2): n = int((d+.5)*SR); t = np.arange(n)/SR; f = float(mf(m))*2**((bend*np.exp(-t/.07)+.22*np.sin(2*np.pi*5.2*t)*np.clip((t-.25)/.3, 0, 1))/12); p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.32*np.sin(2*p)*np.exp(-t/.5)+.12*np.sin(3*p)*np.exp(-t/.25))*np.clip(t/.012, 0, 1)*np.exp(-t/(.6+d*.7))*np.clip((d+.5-t)/.35, 0, 1)*v*.55
def dx(d, m, v=.6):   # the glassy electric piano every ballad of 1996 had
    n = int((d+1.2)*SR); t = np.arange(n)/SR; f = float(mf(m)); mod = np.sin(2*np.pi*14*f*t)*np.exp(-t/.05)*.9*v; x = np.sin(2*np.pi*f*t+mod)*np.exp(-t/1.6)+.45*np.sin(2*np.pi*f*t+1.3*np.exp(-t/.7)*np.sin(2*np.pi*f*1.003*t))*np.exp(-t/2.2); return x*np.clip(t/.002, 0, 1)*np.clip((d+1.2-t)/.6, 0, 1)*v*.6*(1+.06*np.sin(2*np.pi*4.6*t))
def ny(d, m, v=.6): return note("guitar_nylon", m, max(d, .4)+.9, v)
def ice(d, m, v=.7): n = int(1.1*SR); t = np.arange(n)/SR; f = float(mf(m)); return (np.sin(2*np.pi*f*t)*np.exp(-t/.28)+.5*np.sin(2*np.pi*f*2.76*t)*np.exp(-t/.09)+.3*np.sin(2*np.pi*f*5.4*t)*np.exp(-t/.03)+.12*hp(I.nz(n), 5000)*np.exp(-t/.008))*v*.5
def lead(d, m, v=1., cut=3800):   # the wide lead of the race
    n = int((d+.35)*SR); t = np.arange(n)/SR; x = sum(I.saw(np.cumsum(np.full(n, float(mf(m+q))))/SR+rng.random()) for q in (-.13, -.05, 0, .06, .14)); return I.sweeplp(x/5, 500+cut*(1-np.exp(-t/.04))*(.45+.55*np.exp(-t/.5)))*np.clip(t/.012, 0, 1)*np.clip((d+.35-t)/.3, 0, 1)*v
def acid(d, m, v=1., cut=1500): n = int((d+.05)*SR); t = np.arange(n)/SR; f = float(mf(m)); return np.tanh(I.sweeplp(I.saw(f*t)+.5*np.sin(2*np.pi*f*t), 180+cut*np.exp(-t/.09))*1.5)*np.clip(t/.003, 0, 1)*np.clip((d+.05-t)/.04, 0, 1)*v*.6
def tkick(m=38, v=1.): t = T(.38); m = m-12 if m > 45 else m; f = float(mf(m)); return (np.sin(2*np.pi*np.cumsum(f+110*np.exp(-t/.03))/SR)*np.exp(-t/.17)+.25*hp(I.nz(len(t)), 2000)*np.exp(-t/.003))*v
S_ = lambda i, v=.6, a=0.: (lambda d, m: note(i, m, d+.05, v, a))
def tune(c, a, e, ins, g=.5, tp=0, sp=1., q0=0., q1=16., pan=0.):
    x = a
    while x < e-.2:
        for q, m, d in SONG:
            if not q0 <= q < q1: continue
            y = x+(q-q0)*sp
            if y < e-.15: c.p(ins(min(d*sp, e-y)*c.b, m+tp), y, g, pan)
        x += (q1-q0)*sp
def arpg(c, a, e, ch, ins=ny, g=.45, step=.5, bar=4, off=0, v=.5):   # the guitar of a ballad: root, fifth, up and back
    i = 0; q = a
    while q < e-.1: k = ch[(int((q-a)//bar)+off) % 4]; p = (k[0]+(12 if k[0] < 40 else 0), k[1], k[2], k[3], k[2]+12, k[3], k[2], k[1])[i % 8]; c.p(ins(step*2*c.b, p, v) if ins is not ny else ny(step*2*c.b, p, v), q, g*(1. if i % 8 == 0 else .72), -.12); q += step; i += 1
def pads(c, a, e, ch, g=.2, v=.5, att=.5, up=0, bar=4, off=0):
    for i in range(int(np.ceil((e-a)/bar))):
        if a+i*bar < e-.3: [c.p(note("cellos" if m+up < 58 else "violas" if m+up < 70 else "violins", m+up, min(bar, e-a-i*bar)*c.b*1.06, v, att), a+i*bar, g, -.3+.3*j) for j, m in enumerate(ch[(i+off) % 4][1:])]
def soft(c, a, e, g=1.):   # brushes and a soft kick, one bar of the ballad
    for x in np.arange(a, e-.01, 4):
        for q, f, v in ((0, "k", .5), (2.5, "k", .35), (1, "s", .4), (3, "s", .4)):
            if x+q < e: c.p(tkick(38) if f == "k" else I.brush(1, .2)+np.pad(I.snare(.35)[:int(.2*SR)], (0, max(0, int(.2*SR)-len(I.snare(.35)[:int(.2*SR)])))), x+q, v*g)
        for q in np.arange(0, 4, .5):
            if x+q < e: c.p(hat(1), x+q, .07*g, .3)
def four(c, a, e, g=1., clap=1., hats=1., k=38):
    for q in np.arange(a, e-.01, 1): c.p(tkick(k), q, .95*g); hats and q+.5 < e and c.p(hat(1, True), q+.5, .2*g*hats, .2)
    for q in np.arange(a+1, e-.01, 2): clap and c.p(I.clap(1), q, .4*g*clap)
    for q in np.arange(a, e-.01, .25): hats and c.p(hat(1), q, (.05 if q % .5 else .08)*g*hats, .3)
def roll16(c, a, e, ch, g=.5, bar=8, cut=1500, up=0):   # sixteenths in the bass, open and closed
    for q in np.arange(a, e-.05, .25):
        if q % 1 == 0: continue
        r = ch[int((q-a)//bar) % 4][0]; r = r-12 if r > 45 else r; c.p(acid(.2*c.b, r+(12 if (q*4) % 4 == 2 else 0)+up, 1., cut*(.6+.4*np.sin(q*.39))), q, g)
sd = lambda c, x: x-c.t0

# 1 · a sunny road; it stops in the middle of the word
fz = X("a1", .72); c = Cue(N, 0, fz, HB*2, .3, .8); n = c.n; arpg(c, 0, n, CD, ny, .55, .5, 4); [c.p(dx(1.6, m), q, .24, .2) for i in range(int(n//4)+1) for m in CD[i % 4][1:] for q in (i*4,) if q < n-.3]; tune(c, 0, n, S_("flute", .6, .05), .3, 12, 1., pan=.15); soft(c, 0, n, .8); c.p(note("jazz_bass", 38, .8, .7), 0, .5); c.out(M, -22.5, .02)
c = Cue(N, fz, A("gift")-.02, 60, .7, 2.); d = c.t1-c.t0; c.at(note("violins_trem", 68, d, .5), 0, .16); c.at(note("contrabass", 32, d, .6, .1), 0, .4); c.out(M, -26, .02)
# 2 · whose present is it
c = Cue(N, A("gift"), X("b2")+.02, B, .18, .4); n = c.n; [c.p(note("jazz_bass", m, .35, .75), q+x, .6) for x in np.arange(0, n, 8) for q, m in ((0, 38), (1.5, 38), (3, 42), (4, 43), (5.5, 43), (7, 45)) if q+x < n-.1]; [c.p(note("marimba", m, .3, .7), q+x, .4, .2) for x in np.arange(0, n, 8) for q, m in ((.5, 69), (1, 71), (2.5, 74), (4.5, 71), (5, 69), (6.5, 66)) if q+x < n-.1]; [c.p(I.wood(79), q, .16, -.3) for q in np.arange(1, n, 2)]; c.out(M, -26.5, .03)
c = Cue(N, V["b3"]-.1, X("b3", .5), B, .18, .4); n = c.n; [c.p(tkick(38), q, .7) for q in np.arange(0, n, 1)]; [c.p(note("marimba", 62, .3, .7), q, .3) for q in np.arange(.5, n, 1)]; c.out(M, -26, .02)
c = Cue(N, X("b3", .5), A("ice")-.01, 60, .5, 1.4); d = c.t1-c.t0; c.at(riser(d, 300, 9000), 0, .4); c.at(note("violins_trem", 81, d, .5), 0, .15); [c.at(ice(1, m), s_, .4, (-1)**i*.5) for i, (s_, m) in enumerate(((.05, 93), (.3, 90), (.5, 88), (.68, 86), (.84, 83)))]; c.out(M, -25, .02)
# 3 · the war: the tune on icicles, a dry minimal beat
def frozen(c, a, e, g=1., off=0): four(c, a, e, .75*g, .6, .8); roll16(c, a, e, CM, .32*g, 8, 700); tune(c, a, e, ice, .5*g, 12, 1., pan=.25); [c.p(ice(.5, m+12), a+x+q, .2*g, -.5) for x in np.arange(0, e-a, 8) for q, m in ((.75, 78), (2.75, 81), (4.75, 78), (6.75, 74)) if a+x+q < e-.1]; pads(c, a, e, CM, .1*g, .4, .4, 12, 8)
c = Cue(N, A("ice"), V["d1"]-1.2 if V["d1"]-1.2 > A("enter") else A("enter")+.2, B, .22, .5); n = c.n; frozen(c, 0, n); c.at(hit("clash", None, .8, 1.6), 0, .25); c.out(M, -22.3, .02)
c = Cue(N, V["d2"]-.15, V["d3"]-.2, B, .22, .5); frozen(c, 0, c.n, .7); c.out(M, -26, .02)
# 4 · the word
c = Cue(N, V["d3"]+.02, A("quiz"), B, .22, .5); n = c.n; k = (X("d3", .5)-c.t0)/b; [c.p(note("jazz_bass", m, .4, .7), q, .55) for x in np.arange(0, n, 8) for q, m in ((x, 38), (x+2.5, 38), (x+4, 43), (x+6.5, 45)) if q < n-.1]; tune(c, 0, n, S_("kalimba", .65), .5, 0, 1.); four(c, k, n, .5, .6, .7); c.out(M, -26, .03)
# 5 · five seconds
q0 = A("quiz"); go = X("q1")+.15; c = Cue(N, q0, Z("quiz"), B, .14); gg = (go-q0)/b; four(c, 0, gg-1, .55, .7, .8); roll16(c, 0, gg-1, CD, .35, 8, 900)
for i in range(5): t_ = go-q0+i; m = 74+(0, 2, 4, 7, 9)[i]; c.at(tkick(38+(0, 2, 4, 7, 9)[i]), t_, .8); c.at(I.clap(1), t_+.5, .35); c.at(ice(1, m+12), t_, .6); c.at(ice(1, m), t_+.5, .35); c.at(acid(.35, 38+(0, 2, 4, 7, 9)[i]), t_, .5); [c.at(hat(1), t_+j*(.25 if i < 3 else .125), .1+.03*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .3); c.out(M, -22.8, .03)
gt = X("q2", .8)+.7; c = Cue(N, A("rule"), gt, B, .2, .4); n = c.n; four(c, 0, n, .6, .7, .8); roll16(c, 0, n, CD, .4, 8, 1100); tune(c, 0, n, S_("marimba", .7), .4, 0, 1.); c.out(M, -25, .02)
# 6 · a question too many: one note, and something riding by inside the ice
c = Cue(N, V["e1"]+.3, X("e2")+.35, 60, .7, 2.); d = c.t1-c.t0; c.at(note("cellos", 47, d, .4, 1.2), 0, .22); c.at(note("violins", 78, d-1, .25, 1.5), 1., .08); [c.at(dx(3, m, .5), V["e2"]-c.t0+s_, .4) for s_, m in ((-.4, 59), (D["e2"]*.62, 66))]; c.out(M, -29.5, .8)
c = Cue(N, X("e2")+.35, A("made")+.1, HB*2, .8, 2.); n = c.n; tune(c, 0, n, lambda d, m: pl("music_box", m+12, 1.6, .5), .5); c.out(M, -28, .6)
# 7 · 1996
c = Cue(N, A("made")+.05, Z("fee")-.05, HB*2, .34, .9); n = c.n; sl = (A("sell")-c.t0)/c.b; fe = (A("fee")-c.t0)/c.b; arpg(c, 0, n, CD, ny, .55, .5, 4); soft(c, 0, sl, .8); [c.p(note("jazz_bass", CD[i % 4][0], 1.6, .65), i*4, .45) for i in range(int(n//4)+1) if i*4 < n-.5]; [c.p(dx(1.7, m), i*4, .2, .25) for i in range(int(n//4)+1) for m in CD[i % 4][1:] if i*4 < n-.4]
tune(c, 0, sl, S_("flute", .55, .06), .28, 12); tune(c, sl+.5, fe, lambda d, m: bau(d, m), .42); pads(c, fe-.5, n, CD, .2, .45, .8, 0, 4, int(fe//4) % 4); c.out(M, -25, .5)
# 8 · the window: the same guitar, the other chords; strings that shake; cut by glass
ck = X("f5")+.42; c = Cue(N, A("window")+.1, ck, HB*2, .4, 1.); n = c.n; f5 = (V["f5"]-c.t0)/c.b; arpg(c, 0, f5, CM, ny, .45, .5, 4); pads(c, 0, n, CM, .2, .5, .6, 12); c.p(note("violins_trem", 78, (n-f5)*c.b+.3, .75), max(0, f5-.5), .2, .3); c.p(note("violins_trem", 74, (n-f5)*c.b+.3, .75), max(0, f5-.5), .2, -.3); c.p(riser((n-f5)*c.b, 200, 5000), f5, .2); c.p(I.timp(35, 1), 0, .35); c.out(M, -24.5, .01)
c = Cue(N, ck+.5, A("days")+.1, 60, .7, 2.); c.at(dx(2.5, 59, .5), 0, .4); c.out(M, -31, .4)
# 9 · seven days: he is the guitar on the left, she is the piano on the right; they never play together
c = Cue(N, A("days")+.1, Z("days")-.02, HB*2, .36, 1.); n = c.n
for i, (q, m, d_) in enumerate(SONG): (q < n-.3) and c.p(ny(d_*c.b, m, .62) if int(q//2) % 2 == 0 else dx(d_*c.b+.3, m, .65), q, .75 if int(q//2) % 2 == 0 else .55, -.6 if int(q//2) % 2 == 0 else .6)
[c.p(note("cellos", CM[int(q//4) % 4][0]+(12 if CM[int(q//4) % 4][0] < 42 else 0), 4*c.b*1.05, .4, .5), q, .22) for q in np.arange(0, n, 4)]; [c.p(I.wood(74 if q % 2 else 79), q, .1, 0) for q in np.arange(0, n, 1)]; c.p(note("violins", 78, 5*c.b, .5, 1.4), max(0, n-4.6), .16); c.p(note("violins", 83, 4*c.b, .5, 1.2), max(0, n-3.4), .12); c.out(M, -25, .02)
# 10 · the seventh: both hurry
up = Z("last")-.75; gg = X("g3")+.25; c = Cue(N, A("last"), up+.1, B, .3, .8); n = c.n; k = (gg-c.t0)/b; [c.p(note("cellos", (50, 57, 54, 57)[int(q*2) % 4]+(0 if (q//8) % 2 == 0 else -3), .4*c.b, .65), q, .4, -.2) for q in np.arange(0, n, .5)]; [c.p(tkick(38), q, .6) for q in np.arange(0, n, 1)]; [c.p(I.snare(1), q, .05+.2*(q-k)/max(1, n-k)) for q in np.arange(k, n, .25)]; pads(c, 0, n, CD, .2, .6, .3, 12, 8); tune(c, k, n, S_("violins", .8), .3, 12, 1., 8); c.at(riser(max(1.2, (n-k)*b), 200, 8000), k*b, .28); c.out(M, -23.2, .02)
c = Cue(N, up+.05, A("boat")+1.6, 60, .5, 1.6); d = c.t1-c.t0; c.at(braam(2.2, (26, 33, 38), 1.), 0, .8); c.at(I.timp(26, 1, 1.6), 0, .6); c.out(M, -21.5, .4)
# 11 · the boat: drums far away, one low note. After "con đổi ý rồi": only water
c = Cue(N, A("boat")+1.2, V["h2"]+.35, HB, .5, 1.6); n = c.n; d = c.t1-c.t0; c.at(note("contrabass", 35, d, .55, .6), 0, .4); c.at(note("cellos", 47, d, .4, .8), 0, .15); [c.p(I.tom(38, 1), q+x, g_, .1) for x in np.arange(0, n, 2) for q, g_ in ((0, .5), (.75, .25), (1.5, .3)) if q+x < n]; cr = X("h1")+.75-c.t0; c.at(note("violins_trem", 71, max(.5, d-cr), .4), cr, .12); c.out(M, -27, .03)
# 12 · her notes, on one string; then everybody she has saved the child for
c = Cue(N, A("give")+.3, Z("drift")-1.75, HB*2, .6, 1.8); n = c.n; dr = (A("drift")-c.t0)/c.b; tune(c, .2, dr+1, lambda d, m: bau(d, m), .62); tune(c, dr, n, S_("violins", .7, .15), .34, 12, 1., 8); tune(c, dr, n, S_("cellos", .6, .1), .3, -12, 1., 8); pads(c, dr-.5, n, CD, .26, .6, .9, 0, 4); [c.p(ny(2, CD[i % 4][0]+12, .5), dr+i*4, .4) for i in range(4) if dr+i*4 < n-.3]; c.p(note("contrabass", 38, max(1, (n-dr))*c.b, .5, 1.), dr, .3); c.out(M, -23.2, .015)
# 13 · late: nothing but a cluster that will not resolve; and it goes when he has said it
c = Cue(N, A("late")+.1, X("i1")+.1, 60, .5, 1.6); d = c.t1-c.t0; [c.at(note("violins_trem", m, d, .6), 0, .14, p_) for m, p_ in ((71, -.4), (72, 0), (66, .4))]; c.at(note("contrabass", 30, d, .65, .3), 0, .4); [c.at(I.tom(36, 1), q*.484, .4) for q in np.arange(0, d/.484, 2)]; c.at(note("cellos", 59, d, .6, .5), 0, .2); c.out(M, -25, .02)
c = Cue(N, V["i2"]-.3, A("wait")+.4, 60, .8, 2.4); c.at(dx(3, 59, .5), 0, .5); c.at(dx(3, 66, .4), max(.6, D["i2"]*.8), .35); c.out(M, -30, 1.)
# 14 · thirty years: a music box that begins again and again
c = Cue(N, A("wait")+.45, A("drip")+.15, B, .55, 1.6); n = c.n; tune(c, 0, n, lambda d, m: pl("music_box", m+12, 1.4, .55), .55, 0, .5, 0, 8); [c.p(note("cellos", m, 8*c.b*1.05, .4, .8), i*8, .2) for i in range(int(n//8)+1) for m in (CM[i % 4][0]+(12 if CM[i % 4][0] < 42 else 0),) if i*8 < n-1]; e_ = (V["j2"]-c.t0)/c.b; c.p(note("violins", 78, max(1., (n-e_)*c.b), .3, 1.), e_, .1); c.out(M, -26.5, .5)
# 15 · she says it, and there is one low string, late
c = Cue(N, X("k2")+.75, A("read")+.2, 60, .7, 2.2); d = c.t1-c.t0; c.at(note("cellos", 47, d, .45, 1.), 0, .3); c.at(note("violas", 62, d-1.4, .35, 1.2), 1.4, .16); c.at(note("violas", 66, d-2.2, .35, 1.2), 2.2, .14); c.out(M, -27.5, .8)
c = Cue(N, A("read")+.15, A("still")-.02, HB*2, .5, 1.5); n = c.n; k = (A("why")-c.t0)/c.b; arpg(c, 0, n, CD, ny, .5, .5, 4); tune(c, 1, k, lambda d, m: dx(d, m, .55), .35); pads(c, k-1, n, CD, .2, .5, 1., 0, 4, int(k//4) % 4); tune(c, k, n, S_("violin", .5, .12), .26, 0, 1., 8); c.out(M, -25.5, .2)
# 16 · still in time
br = X("l1", .02); r0 = A("race"); c = Cue(N, br+.05, r0, B, .25, .6); n = c.n; [c.p(tkick(38), q, .5+.4*q/n) for q in np.arange(0, n, 1)]; [c.p(lead(.2*b, m, .5, 1200+3000*q/n), q, .24, .3*(-1)**int(q*2)) for q in np.arange(0, n, .5) for m in (CD[int(q//8) % 4][1+int(q*2) % 3]+12,)]; [c.p(I.snare(1), q, .05+.35*(q-(n-8))/8) for q in np.arange(max(0, n-8), n, .25)]; pads(c, 0, n, CD, .2, .6, .3, 12, 8); c.at(riser(min(3.6, n*b), 250, 10000), max(0, n*b-3.62), .4); c.out(M, -23.5, .015)
# 17 · the race: her tune over four on the floor
bk = r0+7.5; c = Cue(N, r0, bk, B, .24, .6); n = c.n; four(c, 0, n, 1., 1., 1.); roll16(c, 0, n, CD, .62, 4, 2100); tune(c, 0, n, lambda d, m: lead(d, m, 1.), .42, 12, .5*2, 0, 16); tune(c, 0, n, lambda d, m: lead(d, m, 1., 2200), .22, 0, 1., pan=-.4); pads(c, 0, n, CD, .22, .7, .1, 12, 4); [c.p(ice(.4, m+24, .5), q, .16, .5) for q in np.arange(.75, n, 1.5) for m in (CD[int(q//4) % 4][1+int(q) % 3],)]; c.at(hit("clash", None, .9, 2.4), 0, .4); c.at(braam(.6, (38, 45, 50)), 0, .4); c.out(M, -18.6, .02)
# 18 · 23:59: nothing at all; then the bell; then the piano answers it
c = Cue(N, V["m2"]-.35, A("ride")+.35, HB*2, .7, 2.); d = c.t1-c.t0; n = c.n; [c.at(dx(3., m, .5), s_, .36, .2) for s_, m in ((0, 62), (.05, 66), (.1, 69), (.15, 74))]; tune(c, 2, n, lambda d, m: dx(d, m+12, .4), .22); c.at(note("violas", 62, d, .4, 1.4), .3, .14); c.at(note("violins", 78, max(1, d-1.5), .3, 1.4), 1.5, .08); c.out(M, -26, .6)
# 19 · the ride they never had
rd = A("ride"); c = Cue(N, rd+.2, A("zero")+.6, HB*2, .42, 1.2); n = c.n; f = lambda s_: (rd+s_-c.t0)/c.b; k = f(5.4); q9 = (V["n1"]-.6-c.t0)/c.b; arpg(c, 0, n, CD, ny, .55, .5, 4); [c.p(dx(1.8, m), i*4, .22, .25) for i in range(int(n//4)+1) for m in CD[i % 4][1:] if i*4 < n-.4]; tune(c, 0, q9, S_("violin", .6, .08), .3, 0); soft(c, k, q9, 1.); [c.p(note("jazz_bass", CD[i % 4][0], 1.7, .65), i*4, .45) for i in range(int(n//4)+1) if i*4 < q9]
tune(c, 0, q9, lambda d, m: note("flute", m+12, d+.05, .55, .06) if d else None, .0); pads(c, k-1, q9, CD, .3, .65, .8, 12, 4, int(max(0, k-1)//4) % 4); [c.p(note("glockenspiel", m+12, 1.2, .4), q, .2, .4) for q in np.arange(np.ceil(k), q9, 1) for m in (CD[int(q//4) % 4][1+int(q) % 3]+12,)]; c.at(hit("clash", None, .5, 2.4), k*c.b, .2); tune(c, q9+1.2, n, lambda d, m: bau(d, m), .4, 0, 1., 0, 8); c.out(M, -22.2, .8)
c = Cue(N, A("zero")+.55, Z("zero")+.3, 60, .8, 2.4); [c.at(note("glockenspiel", m, 2., .4), s_, .3) for s_, m in ((0, 86), (.48, 83), (.97, 81), (1.45, 74))]; c.at(note("cellos", 50, 2.8, .4, .6), 0, .25); c.out(M, -28, .8)
# 20 · two who still can
c = Cue(N, X("o2")+.9, Z("both")-.05, B, .3, .8); n = c.n; [c.p(note("violins_pizz", m, .3, .7), q+x, .38, .2) for x in np.arange(0, n, 8) for q, m in ((0, 62), (1, 69), (2, 74), (3, 69), (4, 67), (5, 71), (6, 69), (7, 66)) if q+x < n-.1]; k = (X("o4", .45)-c.t0)/b; tune(c, max(0, k), n, S_("kalimba", .7), .5, 12); [c.p(tkick(38), q, .4) for q in np.arange(max(0, np.ceil(k)), n, 1)]; c.out(M, -26.5, .1)
c = Cue(N, A("send")+.05, Z("send")-.02, HB*2, .5, 1.3); n = c.n; arpg(c, 0, n, CD, ny, .5, .5, 4); tune(c, 0, n, S_("kalimba", .6), .4, 12); pads(c, 0, n, CD, .16, .45, .6); c.out(M, -26.5, .15)
# 21 · one minute late; a skeleton; an empty bicycle
def lite(c, a, e, g=1.): four(c, a, e, .7*g, .8, .9); roll16(c, a, e, CD, .42*g, 8, 1300); tune(c, a, e, S_("marimba", .75), .45*g, 0, 1.); [c.p(note("violins_pizz", m, .25, .7), a+x+q, .26*g, -.3) for x in np.arange(0, e-a, 4) for q, m in ((.5, 74), (1.5, 78), (2.5, 81), (3.5, 78)) if a+x+q < e-.1]
c = Cue(N, A("box"), X("r1", .55), B, .2, .4); lite(c, 0, c.n, .8); c.out(M, -25.5, .02)
c = Cue(N, V["r2"]-.02, X("s2")+1.42, B, .2, .4); n = c.n; k = (X("s2")+.28-c.t0)/b; lite(c, 0, n, .85); tune(c, np.floor(k), n, lambda d, m: lead(d, m, 1., 3000), .26, 12); c.out(M, -24, .02)
k = int(.25*SR); M[-k:] *= np.linspace(1, 0, k)[:, None]
import soundfile as sf
M = M/max(1, np.abs(M).max()/.97); (H/"out").mkdir(exist_ok=True); sf.write(H/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB")
names = ["guitar_nylon", "flute", "marimba", "kalimba", "violins_trem", "violins_pizz", "violins", "violin", "violas", "cellos", "contrabass", "glockenspiel", "jazz_bass", "clash"]; (H/"out/instr_credits.txt").write_text("\n".join(S.credits(names)))
