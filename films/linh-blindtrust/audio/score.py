"""Original score of episode 12 -> out/score.wav. Drum and bass at 172 for a toy piano: a music-lesson tune at double speed for the robbery, plucked bass, a brushed break.
Under the account book the same tune at half speed on a real piano with cellos, no drums; when the hand is taken the break comes back underneath it. C major pentatonic."""
import json
from band import *
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
B = 172; b = 60/B
TH = [(0, 76, 2), (2, 74, 1), (3, 72, 1), (4, 67, 3), (7, 69, 1), (8, 69, 2), (10, 72, 1), (11, 74, 1), (12, 76, 4), (16, 77, 2), (18, 76, 1), (19, 74, 1), (20, 72, 2), (22, 69, 2), (24, 67, 2), (26, 72, 1), (27, 74, 1), (28, 72, 4),
      (32, 79, 2), (34, 76, 1), (35, 79, 1), (36, 81, 3), (39, 79, 1), (40, 76, 2), (42, 74, 1), (43, 72, 1), (44, 74, 4), (48, 77, 2), (50, 76, 1), (51, 72, 1), (52, 69, 2), (54, 72, 2), (56, 74, 2), (58, 71, 2), (60, 72, 4)]
CH = [(36, 60, 64, 67), (33, 57, 60, 64), (41, 57, 60, 65), (43, 59, 62, 67)]      # C Am F G, 8 beats each
def toy(d, m, v=1.):   # a child's piano: struck metal rods, slightly out of tune
    t = T(1.1); f = float(mf(m+.09*np.sin(m*1.7))); return (np.sin(2*np.pi*f*t)*np.exp(-t/.32)+.5*np.sin(2*np.pi*2.76*f*t)*np.exp(-t/.09)+.22*np.sin(2*np.pi*5.1*f*t)*np.exp(-t/.035)+.12*bp(I.nz(len(t)), 2000, 7000)*np.exp(-t/.006))*v
def reese(d, m, v=1., cut=420):
    n = int((d+.06)*SR); t = np.arange(n)/SR; f = float(mf(m)); x = I.saw(f*.994*t)+I.saw(f*1.006*t+.3)+.7*np.sin(2*np.pi*f*t); return np.tanh(lp(x, cut)*.9)*np.clip(t/.008, 0, 1)*np.clip((d+.06-t)/.05, 0, 1)*v
def brk(c, a, e, g=1., brush=False, hats=.2):   # two-bar break
    x = a
    while x < e-1e-6:
        for q in (0, 2.5, 4, 6.5, 7.25):
            if x+q < e: c.p(I.kick(1), x+q, .85*g)
        for q in (1, 3, 5, 7):
            if x+q < e: c.p(I.brush(1., .16) if brush else I.snare(1), x+q, (.75 if brush else .55)*g); (not brush) and c.p(I.clap(1), x+q, .22*g)
        for q in (1.75, 2.25, 3.75, 5.75, 6.25, 7.75):
            if x+q < e: c.p(I.brush(.7, .1) if brush else I.snare(.5), x+q, .22*g, .1)
        for i in range(16):
            if x+i*.5 < e: c.p(hat(1), x+i*.5, hats*g*(1 if i % 2 else .55), .2)
        x += 8
def bassl(c, a, e, g=.7, kind="reese"):
    x = a
    while x < e-1e-6:
        r = CH[int((x-a)//8) % 4][0]
        for q, m, d in ((0, 0, 1.4), (1.5, 0, .4), (2.5, 12, .4), (3, 7, .8), (4, 0, 1.4), (5.5, 10 if False else 7, .4), (6.5, 12, .4), (7, 5 if r != 41 else 7, .8)):
            if x+q < e-.05: c.p(reese(d*c.b, r+m) if kind == "reese" else note("jazz_bass", r+m, d*c.b+.1, .85) if kind == "pizz" else sub(d*c.b, r+m-(12 if r+m > 40 else 0)), x+q, g)
        x += 8
def tune(c, a, e, ins="toy", g=.5, tr=0, sp=1., skip=0.):
    x = a
    while x < e-.2:
        for q, m, d in TH:
            q = (q-skip)*sp; d *= sp
            if q < 0 or x+q > e-.2: continue
            dd = min(d, e-x-q); c.p(toy(dd*c.b, m+tr) if ins == "toy" else note(ins, m+tr, dd*c.b*(1.1 if ins != "upright" else 1)+(.5 if ins == "upright" else 0), .62 if ins == "upright" else .75, 0 if ins == "upright" else .08), x+q, g, -.1 if ins == "toy" else .1)
        x += (64-skip)*sp
def pads(c, a, e, g=.2, step=8, v=.6, att=.3, tr=0):
    for i in range(int((e-a)/step)+1):
        if a+i*step < e-.3: [c.p(note("cellos" if m < 55 else "violas" if m < 62 else "violins", m, min(step, e-a-i*step)*c.b*1.06, v, att), a+i*step, g, -.3+.2*j) for j, m in enumerate([m0+tr for m0 in CH[i % 4]][0:4])]
def arpp(c, a, e, g=.2, ins="upright", sub_=1.):   # broken chords
    x = a; i = 0
    while x < e-.2: ch = CH[int((x-a)//8) % 4]; m = (ch[1], ch[2], ch[3], ch[2]+12, ch[3], ch[2])[i % 6]; c.p(note(ins, m, 1.2, .45), x, g, -.1); x += sub_; i += 1
def sting(c, sec, ms, d=.3, g=.6): c.at(I.brass(d, ms, 1, 4200), sec, g)
# 1 · one drop
c = Cue(N, 0, A("years")-.02, B, .4, .8); d = c.t1; c.at(note("violins_trem", 83, d, .55), 0, .16); [c.at(toy(.4, 88), i*.7, .25+.05*i) for i in range(int(d/.7)+1)]; c.at(note("contrabass", 36, d, .5, .5), 0, .35); c.at(riser(1.2, 300, 7000), d-1.2, .3); c.out(M, -27, .004)
# 2 · twenty-one years
c = Cue(N, A("years"), A("accuse"), B, .15, .3); n = c.n; lt = (X("b3")+.35-c.t0)/c.b; brk(c, 0, n, .85); bassl(c, 0, n, .5); tune(c, 0, n, "toy", .55); [c.p(I.snare(1), q, .15+.3*(q-lt)/(n-lt)) for q in np.arange(lt, n, .25)]; c.at(riser(1.4, 300, 9000), c.t1-c.t0-1.42, .35); c.out(M, -21.5, .01)
# 3 · the prosecution
c = Cue(N, A("accuse"), X("c3", .3), B, .16, .3); n = c.n; bassl(c, 0, n, .6, "pizz"); brk(c, 0, n, .4, True, .12); tune(c, 0, n, "toy", .4, 0, 1., 32); [c.p(note("violins_pizz", m, .2, .7), q+.5+k, .2, .3) for q in np.arange(0, n-1, 4) for k, m in ((0, 72), (2, 76))]; c.out(M, -25.5, .02)
c = Cue(N, X("c3", .3), A("quiz"), B, .3, .6); n = c.n; pads(c, 0, n, .2); arpp(c, 0, n, .22, "glockenspiel" if False else "kalimba", 1.); bassl(c, 0, n, .45, "pizz"); c.out(M, -26, .05)
# 4 · five seconds
q0 = A("quiz"); go = X("q1")+.15; c = Cue(N, q0, Z("quiz"), B, .12); gg = (go-q0)/b; brk(c, 0, gg-1, .5, True, .14); bassl(c, 0, gg-1, .5, "pizz")
for i in range(5): t_ = go-q0+i; lt = 72+(0, 2, 4, 7, 9)[i]; c.at(I.kick(1), t_, .8); c.at(I.snare(.8), t_+.5, .35); c.at(toy(.4, lt), t_, .6); c.at(toy(.4, lt+12), t_+.5, .35); c.at(note("jazz_bass", 36+(0, 2, 4, 7, 9)[i], .5, .9), t_, .6); [c.at(hat(1), t_+j*(.25 if i < 3 else .125), .12+.03*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .3); c.out(M, -22.8, .03)
c = Cue(N, A("rule"), A("fort")-.02, B, .2, .4); n = c.n; brk(c, 0, n, .5, True, .14); bassl(c, 0, n, .5, "pizz"); tune(c, 0, n, "toy", .45); [c.p(note("ukulele", m+12, .25, .6), q+k*.02, .14, .25) for q in np.arange(1, n, 2) for k, m in enumerate(CH[int(q//8) % 4][1:])]; c.out(M, -25, .1)
# 5 · inside the blanket
c = Cue(N, A("fort")+.2, A("walk")-.3, 86, .25, .6); n = c.n; [c.p(note("jazz_bass", m, .5, .7), q, .7) for q0_ in np.arange(0, n, 8) for q, m in ((0, 33), (1.5, 36), (2, 33), (3.5, 31), (4, 29), (5.5, 33), (6, 31), (7, 32)) for q in (q0_+q,) if q < n-.2]; [c.p(I.wood(88), q+1, .2, .3) for q in np.arange(0, n-1, 2)]; [c.p(I.brush(.6, .12), q+.5, .3) for q in np.arange(0, n-1, 1)]; [c.p(toy(.3, m), q, .2) for q, m in ((3, 81), (3.5, 84), (7, 79), (11, 81), (11.5, 84)) if q < n]; c.out(M, -28, .05)
# 6 · the walk, the house
c = Cue(N, A("walk"), A("house")+1.9, B, .16, .35); n = c.n; c.at(hit("clash", None, .9, 1.8), .33, .45); brk(c, 0, n, 1.); bassl(c, 0, n, .75); tune(c, 0, n, "toy", .6); tune(c, 0, n, "brass" if False else "trumpet_mute" if False else "clarinet", .3); [sting(c, q*c.b, (60, 64, 67), .16, .35) for q in (1, 2.5, 5, 6.5, 9, 10.5) if q < n]; c.out(M, -20, .004)       # everybody freezes
c = Cue(N, A("house")+2.75, A("house")+4.2, B, .16, .35); n = c.n; brk(c, 0, n, .9); bassl(c, 0, n, .7); tune(c, 0, n, "toy", .6, 0, 1., 8); c.out(M, -21, .004)
c = Cue(N, A("house")+4.35, A("house")+5.4, 86, .4, .8); c.p(note("bassoon", 48, .3, .8), 0, .5); c.p(note("bassoon", 47, .3, .8), .5, .5); c.p(note("bassoon", 48, .7, .8), 1, .5); c.out(M, -27, .1)
c = Cue(N, A("house")+5.45, A("rope")+.1, B, .16, .35); n = c.n; brk(c, 0, n, .9); bassl(c, 0, n, .7); tune(c, 0, n, "toy", .6, 0, 1., 16); tune(c, 0, n, "clarinet", .25, 0, 1., 16); c.at(riser(1.2, 300, 8000), c.t1-c.t0-1.22, .3); c.out(M, -20.8, .05)
# 7 · it falls
c = Cue(N, A("rope")+.1, A("land")+.55, B, .4, .8); d = c.t1-c.t0; c.at(note("violins_trem", 83, d, .6), 0, .2); [c.at(toy(.4, 88+(i % 2)), i*.35, .2+.03*i) for i in range(int(d/.35))]; c.at(note("contrabass", 36, d, .5, .4), 0, .35); c.out(M, -26, .004)      # then nothing: a drop in the air
c = Cue(N, V["f1"]+.2, A("tin")+.4, 60, .7, 1.6); d = c.t1-c.t0; [c.at(note("upright", m, 2.4, .5), s_, .6) for s_, m in ((0, 48), (0, 64), (.7, 67), (1.4, 72))]; c.at(note("violas", 60, d, .35, .8), .2, .16); c.out(M, -28, .5)
# 8 · needles and thread
c = Cue(N, A("tin")+1.06, V["g2"], 100, .3, .6); [c.p(note("trombone", m, dd, .85), q, .5) for q, m, dd in ((0, 55, .35), (.75, 54, .35), (1.5, 53, .35), (2.25, 52, .9))]; c.p(note("tuba", 36, .9, .8), 2.25, .4); c.out(M, -25, .1)
c = Cue(N, V["g2"], A("book")+.1, 60, .5, 1.); d = c.t1-c.t0; c.at(note("violins_trem", 76, d, .5), 0, .2); [c.at(toy(.4, m), d-1.+i*.16, .25) for i, m in enumerate((72, 76, 79, 84))]; c.out(M, -28, .3)
# 9 · the account book: the same tune, grown up
c = Cue(N, A("book")+.2, A("short")+.2, 86, .55, 1.4); n = c.n; [c.p(note("upright", m, 1.6, .55), q, .7) for q, m in ((0, 76), (1, 74), (1.5, 72), (2, 67), (3.5, 69), (4, 69), (5, 72), (5.5, 74), (6, 76), (8, 77), (9, 76), (9.5, 74), (10, 72), (11, 69)) if q < n-.3]; [c.p(note("upright", m, 2., .4), q, .45) for i, q in enumerate(np.arange(0, n-.4, 1)) for m in ((CH[int(q//4) % 4][0]+12, CH[int(q//4) % 4][1], CH[int(q//4) % 4][2], CH[int(q//4) % 4][3])[int(q) % 4],)]; c.at(note("cellos", 48, c.t1-c.t0-2, .35, 1.2), 1.5, .15); c.out(M, -25, .4)
c = Cue(N, A("short")+.2, A("nas")+.2, 60, .65, 1.6); d = c.t1-c.t0; k1 = X("h3", .66)-c.t0; [c.at(note("upright", m, 2.6, .5), s_, .6) for s_, m in ((0, 45), (0, 64), (1.6, 41), (1.6, 60), (k1, 38), (k1, 65), (k1+1.6, 43), (k1+1.6, 62), (A("ear")+1.5-c.t0, 48), (A("ear")+1.5-c.t0, 76))]; [c.at(note("cellos" if m < 55 else "violas", m, d-k1, .42, 1.), k1, .2) for m in (45, 53, 60)]; c.at(note("violin", 76, 1.6, .5, .3), A("ear")+1.5-c.t0, .2); c.out(M, -25, .3)
# 10 · nothing after the question; then four years
c = Cue(N, A("chat")+1.3, Z("chat")-1.5, B, .4, .9); n = c.n; d = c.t1-c.t0; pads(c, 0, n, .2, 8, .5, .8); x = 0.; i = 0
while x < n-.3: c.p(note("upright", (60, 64, 67, 72, 76, 72, 67, 64)[i % 8]+(0, -3, -7, -5)[int(x//8) % 4]*0, .9, .4+.2*x/n), x, .4); x += max(.5, 2.*(1-x/n)**.8); i += 1
c.at(riser(1.6, 200, 6000), d-1.62, .25); c.out(M, -23.5, .004)
c = Cue(N, Z("chat")-1.5, A("door")+.1, 60, .8, 2.); c.at(note("upright", 76, 2.6, .5), 0, .7); c.at(note("upright", 48, 2.6, .4), .02, .5); c.out(M, -28, .2)
c = Cue(N, A("door")+.15, A("why")-.1, B, .2); [c.at(note("violins_pizz", m, .25, .8), i*.12, .5) for i, m in enumerate((72, 71, 70, 69))]; c.at(note("bassoon", 43, .5, .8), .55, .4); c.out(M, -29, .1)
c = Cue(N, A("why")+.2, A("that")+.2, 72, .6, 1.5); n = c.n; [c.p(note("upright", m, 2., .45), q, .6) for q, m in ((0, 57), (1, 64), (2, 69), (4, 53), (5, 60), (6, 65), (8, 48), (9, 60), (10, 67)) if q < n-.3]; c.at(note("violas", 60, c.t1-c.t0-1, .35, 1.2), .8, .15); c.out(M, -28, .5)
c = Cue(N, X("j4", .5), A("palm")+.4, 60, .7, 1.8); d = c.t1-c.t0; [c.at(note("cellos" if m < 55 else "violas", m, d, .5, .3), 0, .25) for m in (41, 48, 57, 60)]; c.at(note("upright", 72, 2., .5), .1, .5); c.out(M, -25.5, .4)
# 11 · the hand, held
g0 = X("k1")+.25; c = Cue(N, V["k1"], g0, 60, .6, 1.2); d = c.t1-c.t0; c.at(note("violins", 79, d, .4, 1.), 0, .16); c.at(riser(1.2, 300, 6000), d-1.22, .3); c.at(note("upright", 67, 2., .45), 0, .5); c.out(M, -28, .05)
c = Cue(N, g0, A("calls"), B, .32, .8); n = c.n; c.at(hit("clash", None, .7, 2.2), 0, .35); brk(c, 0, n, .72, False, .16); bassl(c, 0, n, .6, "sub"); pads(c, 0, n, .26, 8, .7); arpp(c, 0, n, .3, "upright", 1.); tune(c, 0, n, "violins", .4); tune(c, 0, n, "upright", .5); c.out(M, -21.8, .02)
c = Cue(N, A("calls"), A("three")+.2, B, .32, .8); n = c.n; c.at(hit("clash", None, .8, 2.2), 0, .4); brk(c, 0, n, .85, False, .2); bassl(c, 0, n, .65, "sub"); pads(c, 0, n, .26, 8, .75); arpp(c, 0, n, .26, "upright", .5); tune(c, 0, n, "violins", .42, 0, 1., 32); tune(c, 0, n, "toy", .35, 0, 1., 32); c.out(M, -21, .5)
# 12 · tomorrow
c = Cue(N, A("three")+.4, A("silent"), 86, .5, 1.2); n = c.n; [c.p(toy(.5, m), q, .4) for q, m in ((0, 76), (1, 74), (1.5, 72), (2, 67), (4, 69)) if q < n]; c.out(M, -28, .4)
c = Cue(N, A("silent"), A("end"), B, .2, .4); n = c.n; bassl(c, 0, n, .55, "pizz"); brk(c, 0, n, .35, True, .1); [c.p(note("violins_pizz", m, .25, .8), q, .35, -.2) for q, m in ((1, 72), (3, 76), (5, 79), (7, 81)) if q < n]; c.out(M, -26, .02)
c = Cue(N, A("end"), DUR, B, .5, 1.2); d = c.t1-c.t0; l0 = X("l3")+.15-c.t0; [c.at(toy(.6, m), s_, .45) for s_, m in ((.1, 76), (.8, 74), (1.15, 72), (1.5, 68), (l0, 80), (l0+.35, 79), (l0+.7, 75), (l0+1.05, 72))]; c.at(note("violins_trem", 84, d-l0, .6), l0, .2); c.at(note("contrabass", 32, d, .5, .4), 0, .4); c.at(note("cellos", 44, d-l0, .5, .4), l0, .2); c.out(M, -25, .02)
k = int(.25*SR); M[-k:] *= np.linspace(1, 0, k)[:, None]
import soundfile as sf
M = M/max(1, np.abs(M).max()/.97); sf.write(H/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB")
names = ["violins_trem", "violins_pizz", "violins", "violin", "violas", "cellos", "contrabass", "clarinet", "bassoon", "trombone", "tuba", "ukulele", "kalimba", "jazz_bass", "upright", "clash"]; (H/"out/instr_credits.txt").write_text("\n".join(S.credits(names)))
