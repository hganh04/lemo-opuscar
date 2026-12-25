"""Original score of episode 12 -> out/score.wav. A Tết remix without words: a cha-cha-cha at 124 in G major pentatonic, for congas, cowbell, güiro, accordion and trumpets, with đàn tranh, bamboo flute and the lion's drum.
The robbers tiptoe on "cha, cha, cha", and freeze when it freezes. Under the account book the same tune, twice as slow, on a piano and a two-string fiddle; when the hand is taken the dance comes back softly."""
import json
from tet import *
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
B = 124; b = 60/B; SC = (7, 9, 11, 2, 4)
TH = [(0, 74, .5), (.5, 76, .5), (1, 79, 1), (2, 76, .5), (2.5, 79, .5), (3, 81, .5), (3.5, 81, .5), (4, 83, .75), (4.75, 81, .25), (5, 79, .5), (5.5, 76, .5), (6, 74, 1), (7, 74, .5), (7.5, 74, .5),
      (8, 76, .5), (8.5, 76, .5), (9, 79, .5), (9.5, 81, .5), (10, 83, .5), (10.5, 81, .5), (11, 79, .5), (11.5, 79, .5), (12, 81, .5), (12.5, 79, .5), (13, 76, .5), (13.5, 74, .5), (14, 81, 1), (15, 81, .5), (15.5, 81, .5),
      (16, 83, .5), (16.5, 83, .5), (17, 86, 1), (18, 83, .5), (18.5, 81, .5), (19, 79, .5), (19.5, 79, .5), (20, 76, .5), (20.5, 79, .5), (21, 81, .5), (21.5, 83, .5), (22, 81, 1), (23, 81, .5), (23.5, 81, .5),
      (24, 79, .75), (24.75, 76, .25), (25, 74, .5), (25.5, 71, .5), (26, 74, .5), (26.5, 76, .5), (27, 79, 1), (28, 81, .5), (28.5, 83, .5), (29, 81, .5), (29.5, 76, .5), (30, 79, 1), (31, 79, .5), (31.5, 79, .5)]
CH = [(43, 59, 62, 67), (40, 59, 64, 67), (36, 60, 64, 67), (38, 57, 62, 66), (43, 59, 62, 67), (40, 59, 64, 67), (45, 57, 60, 64), (43, 59, 62, 67)]      # G Em C D | G Em Am(D) G
SLOW = [(0, 74, 1), (1, 76, .5), (1.5, 79, 1.5), (3, 76, .5), (3.5, 74, 1), (4.5, 71, .5), (5, 74, 1.5), (7, 76, .5), (7.5, 79, .5), (8, 81, 1.5), (9.5, 79, .5), (10, 76, 1), (11, 74, .5), (11.5, 76, .5), (12, 79, 3)]
P = lambda c, a, e, ins, g=.5, tr=0, sp=1., skip=0.: play(c, a, e, TH, ins, g, tr, sp, skip, 32, SC)
def dance(t0, t1, lv, tail=.004, skip=0., g=1., brass_=True, lead_="trumpet", li=.3):
    c = C2(N, t0, t1, B, .15, .3); n = c.n; k = int(skip//4); ch = CH[k:]+CH[:k]
    P(c, 0, n, "tranh", .95, 0, 1., skip); P(c, 0, n, lead_, .5, 0, 1., skip); P(c, 0, n, "sao", .42, 0, 1., skip); montuno(c, 0, n, ch, "accordion", .26); c.pump(0, n, .3); cha(c, 0, n, ch, g); lion(c, 0, n, li, .2, 0)
    if brass_: [horns(c, x+q, (71, 74, 79), .3, .16) for x in np.arange(0, n, 8) for q in (3, 3.5, 7, 7.5) if x+q < n-.1]
    c.at(xap(True), 0, .5); c.out(M, lv, tail); return c
def piano2(c, a, e, g=.42, step=1.):   # left hand
    for i, q in enumerate(np.arange(a, e-.4, step)): k = CH[int((q-a)//4) % 8]; m = (k[0]+(12 if k[0] < 40 else 0), k[1], k[2], k[3])[i % 4]; c.p(note("upright", m, 2., .42), q, g, -.05)
# 1 · one drop
c = C2(N, 0, A("years")-.02, B, .4, .8); d = c.t1; c.at(note("violins_trem", 81, d, .55), 0, .16); [c.at(note("dan_tranh", 86, .35, .4+.04*i), i*.484, .3+.04*i) for i in range(int(d/.484)+1)]; c.at(note("contrabass", 38, d, .5, .5), 0, .35); drumroll(c, c.n-4, c.n, .05, .5); c.out(M, -26, .004)
# 2 · twenty-one years of the same sentence, on "cha, cha, cha"
lt = X("b3")+.35; dance(A("years"), lt, -21.8, .004, 0, .95, False); c = C2(N, lt, A("accuse"), B, .15); n = c.n; drumroll(c, 0, n, .4, .9); [c.p(I.snare(1), q, .15+.35*q/n) for q in np.arange(0, n, .25)]; c.at(riser(c.t1-c.t0, 300, 9000), 0, .35); [horns(c, q, (71+i, 74+i, 79+i), .35, .16) for i, q in enumerate(np.arange(0, n-.2, .75))]; c.out(M, -20.5, .01)
# 3 · the prosecution
c = C2(N, A("accuse"), X("c3", .3), B, .16, .3); n = c.n; P(c, 0, n, "tranh", .7, 0, 1., 16); montuno(c, 0, n, CH[4:]+CH[:4], "accordion", .16); cha(c, 0, n, CH[4:]+CH[:4], .62, .4); c.out(M, -25, .02)
c = C2(N, X("c3", .3), A("quiz"), B, .3, .6); n = c.n; pads(c, 0, n, CH, .16, 0, 4, .5); [c.p(note("dan_tranh", (67, 71, 74, 79, 76, 74, 71, 69)[i % 8], .6, .6), i*.5, .36, -.2) for i in range(int(n*2))]; cha(c, 0, n, CH, .5, .2, .2, .6, .7, .3, .5); c.out(M, -26, .05)
# 4 · five seconds
q0 = A("quiz"); go = X("q1")+.15; c = C2(N, q0, Z("quiz"), B, .12); gg = (go-q0)/b; cha(c, 0, gg-1, CH, .6, .6); montuno(c, 0, gg-1, CH, "accordion", .14)
for i in range(5):
    t_ = go-q0+i; o = (0, 2, 4, 7, 9)[i]; c.at(hardkick(31), t_, .6); c.at(note("electric_bass", 43+o-12 if o > 4 else 43+o, .5, .9), t_, .7); c.at(note("dan_tranh", 67+o, .4, .9), t_, .6); c.at(note("dan_tranh", 79+o, .3, .7), t_+.5, .4); c.at(hit("cowbell", None, .8, .25), t_, .4); c.at(hit("cowbell", None, .6, .25), t_+.5, .3); [c.at(bigdrum(1+j % 2), t_+.5+j*.125, .2+.1*i) for j in range(4 if i > 2 else 0)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .3); c.out(M, -22.6, .03)
c = C2(N, A("rule"), A("fort")-.02, B, .2, .4); n = c.n; P(c, 0, n, "tranh", .75); P(c, 0, n, "sao", .3); montuno(c, 0, n, CH, "accordion", .16); cha(c, 0, n, CH, .65, .5); c.out(M, -24.5, .1)
# 5 · inside the blanket: bass, clicks, a brush
c = C2(N, A("fort")+.2, A("walk")-.3, B, .22, .5); n = c.n; [c.p(note("jazz_bass", CH[int(x//4) % 8][0]+o, dd, .75), x+q, .75) for x in np.arange(0, n, 4) for q, o, dd in ((0, 0, .5), (1.5, 7, .3), (2, 0, .4), (3, 3, .2), (3.5, 5, .2)) if x+q < n-.1]; [(c.p(hit("claves", None, .6, .2), x+q, .22, .2), c.p(I.brush(.7, .09), x+q, .3)) for x in np.arange(0, n, 4) for q in (3, 3.5, 4) if x+q < n]; [c.p(guiro(True), q, .16, -.3) for q in np.arange(0, n, 2)]; [c.p(note("dan_tranh", m, .3, .5), q, .28) for q, m in ((6, 79), (6.5, 83), (14, 76), (14.5, 79), (22.5, 81), (30, 83)) if q < n]; c.out(M, -27.5, .05)
# 6 · the walk, the house: freeze when it freezes
dance(A("walk"), A("house")+1.9, -19.8, .004, 0, 1., True, "trumpet", .42)
dance(A("house")+2.75, A("house")+4.2, -21, .004, 8, 1., True, "trumpet", .3)
c = C2(N, A("house")+4.35, A("house")+5.4, B, .4, .8); [c.p(note("bassoon", m, .25, .8), q, .5) for q, m in ((0, 50), (.5, 50), (1, 50))]; [c.p(hit("claves", None, .7, .2), q, .3) for q in (0, .5, 1)]; c.out(M, -26.5, .1)     # cha… cha… cha
dance(A("house")+5.45, A("rope")+.1, -20.6, .05, 16, 1., True, "trumpet", .3)
# 7 · it falls
c = C2(N, A("rope")+.1, A("land")+.55, B, .4, .8); d = c.t1-c.t0; c.at(note("violins_trem", 81, d, .6), 0, .2); [c.at(note("dan_tranh", 86-(i % 2), .3, .5), i*.242, .22+.03*i) for i in range(int(d/.242))]; drumroll(c, 0, c.n, .05, .55); c.at(note("contrabass", 38, d, .5, .4), 0, .35); c.out(M, -25.5, .004)      # then nothing: a drop in the air
c = C2(N, V["f1"]+.2, A("tin")+.4, 60, .7, 1.6); d = c.t1-c.t0; [c.at(note("upright", m, 2.4, .5), s_, .6) for s_, m in ((0, 43), (0, 59), (.7, 62), (1.4, 67))]; c.at(note("erhu", 74, max(1., d-1.8), .5, .2), 1.6, .16); c.out(M, -28, .5)
# 8 · needles and thread
c = C2(N, A("tin")+1.06, V["g2"], 100, .3, .6); [c.p(ken(.3 if q < 2 else .85, m), q, .5) for q, m in ((0, 74), (.75, 73), (1.5, 72), (2.25, 71))]; [c.p(note("trombone", m-19, dd, .85), q, .45) for q, m, dd in ((0, 74, .35), (.75, 73, .35), (1.5, 72, .35), (2.25, 71, .9))]; c.p(bigdrum(0), 3.4, .5); c.out(M, -25, .1)
c = C2(N, V["g2"], A("book")+.1, 60, .5, 1.); d = c.t1-c.t0; c.at(note("violins_trem", 74, d, .5), 0, .2); gliss(c, max(0, d-.7), SC, 67, True, .3, 12, .04); c.out(M, -28, .3)
# 9 · the account book: the same tune, grown up
c = C2(N, A("book")+.2, A("short")+.2, 80, .55, 1.4); n = c.n; play(c, 0, n-.3, SLOW, "upright", .75, 0, 1., 0, 64, SC); piano2(c, 0, n); play(c, 5, n-.5, [(0, 71, 2), (2, 74, 2), (4, 76, 2), (6, 74, 3)], "erhu", .15, 0, 1., 0, 64, SC); c.out(M, -25, .4)
c = C2(N, A("short")+.2, A("nas")+.2, 60, .65, 1.6); d = c.t1-c.t0; k1 = X("h3", .66)-c.t0; e1 = A("ear")+1.5-c.t0; [c.at(note("upright", m, 2.6, .5), s_, .6) for s_, m in ((0, 40), (0, 59), (1.6, 36), (1.6, 60), (k1, 45), (k1, 64), (k1+1.6, 38), (k1+1.6, 62), (e1, 43), (e1, 71))]; [c.at(note("cellos" if m < 55 else "violas", m, d-k1, .42, 1.), k1, .2) for m in (45, 52, 60)]; [c.at(note("erhu", m, dd, .6, .08), k1+s_, .3) for s_, m, dd in ((.2, 76, .9), (1.1, 74, .5), (1.6, 71, 1.4), (e1-k1, 74, 1.5))]; c.out(M, -25, .3)
# 10 · nothing after the question; then four years
c = C2(N, A("chat")+1.3, Z("chat")-1.5, B, .4, .9); n = c.n; d = c.t1-c.t0; pads(c, 0, n, CH, .2, 0, 4, .5, .8); x = 0.; i = 0
while x < n-.3: c.p(note("upright", (59, 62, 67, 71, 74, 71, 67, 62)[i % 8], .9, .4+.2*x/n), x, .4); (i % 2 == 0) and c.p(note("dan_tranh", (71, 74, 79, 83)[i//2 % 4], .5, .4+.3*x/n), x, .1+.3*x/n, .2); x += max(.25, 1.5*(1-x/n)**.8); i += 1
drumroll(c, n-6, n, .03, .35); c.at(riser(1.6, 200, 6000), d-1.62, .25); c.out(M, -23.5, .004)
c = C2(N, Z("chat")-1.5, A("door")+.1, 60, .8, 2.); c.at(note("upright", 74, 2.6, .5), 0, .7); c.at(note("upright", 43, 2.6, .4), .02, .5); c.out(M, -28, .2)
c = C2(N, A("door")+.15, A("why")-.1, B, .2); [c.at(note("violins_pizz", m, .25, .8), i*.12, .5) for i, m in enumerate((71, 70, 69, 68))]; [c.at(hit("claves", None, .7, .2), .7+i*.24, .35) for i in range(3)]; c.out(M, -29, .1)
c = C2(N, A("why")+.2, A("that")+.2, 72, .6, 1.5); n = c.n; [c.p(note("upright", m, 2., .45), q, .6) for q, m in ((0, 52), (1, 59), (2, 64), (4, 48), (5, 60), (6, 64), (8, 43), (9, 59), (10, 62)) if q < n-.3]; c.at(note("erhu", 71, 2.4, .5, .4), (V["j3"]-c.t0), .16); c.out(M, -28, .5)
c = C2(N, X("j4", .5), A("palm")+.4, 60, .7, 1.8); d = c.t1-c.t0; [c.at(note("cellos" if m < 55 else "violas", m, d, .5, .3), 0, .25) for m in (36, 43, 60, 64)]; c.at(note("upright", 76, 2., .5), .1, .5); c.out(M, -25.5, .4)
# 11 · the hand, held: the dance comes back, softly, then all of it
g0 = X("k1")+.25; c = C2(N, V["k1"], g0, 60, .6, 1.2); d = c.t1-c.t0; c.at(note("violins", 74, d, .4, 1.), 0, .16); c.at(riser(1.2, 300, 6000), d-1.22, .3); c.at(note("upright", 67, 2., .45), 0, .5); c.out(M, -28, .05)
c = C2(N, g0, A("calls"), B, .32, .8); n = c.n; pads(c, 0, n, CH, .32, 0, 4, .75); P(c, 0, n, "violins", .55); P(c, 0, n, "erhu", .34); P(c, 0, n, "tranh", .7); piano2(c, 0, n, .3, 1.); c.pump(0, n, .28); cha(c, 0, n, CH, .62, .8, .2, .8, .9, .3, .8); c.at(hit("clash", None, .7, 2.2), 0, .35); gliss(c, 0, SC, 62, True, .4); c.out(M, -22, .02)
c = C2(N, A("calls"), A("three")+.2, B, .28, .7); n = c.n; pads(c, 0, n, CH[4:]+CH[:4], .28, 0, 4, .75); P(c, 0, n, "violins", .5, 0, 1., 16); P(c, 0, n, "tranh", .95, 0, 1., 16); P(c, 0, n, "sao", .5, 0, 1., 16); P(c, 0, n, "trumpet", .36, 0, 1., 16); montuno(c, 0, n, CH[4:]+CH[:4], "accordion", .22); c.pump(0, n, .3); cha(c, 0, n, CH[4:]+CH[:4], .95); lion(c, 0, n, .34, .24, 0); c.at(hit("clash", None, .8, 2.2), 0, .4); c.out(M, -20.8, .5)
# 12 · tomorrow
c = C2(N, A("three")+.4, A("silent"), 80, .5, 1.2); n = c.n; [c.p(note("dan_tranh", m, 1.2, .6), q, .5) for q, m in ((0, 74), (1, 76), (1.5, 79), (3, 76), (3.5, 74), (4.5, 71)) if q < n]; c.out(M, -28, .4)
c = C2(N, A("silent"), A("end"), B, .2, .4); n = c.n; cha(c, 0, n, CH, .5, .3, .2, .7); [c.p(note("violins_pizz", m, .25, .8), q, .35, -.2) for q, m in ((1, 71), (2, 74), (3, 79), (3.5, 79), (4, 79), (5, 83)) if q < n-.1]; c.out(M, -26, .02)
c = C2(N, A("end"), DUR, B, .5, 1.2); d = c.t1-c.t0; l0 = X("l3")+.15-c.t0; [c.at(note("dan_tranh", m, 1.4, .6), s_, .5) for s_, m in ((.1, 74), (.8, 76), (1.15, 79), (1.5, 75))]; [c.at(bau(1.1, m, 1., f), l0+s_, .4) for s_, m, f in ((0, 79, 82), (.75, 78, 79), (1.5, 75, 78))]; c.at(note("violins_trem", 82, d-l0, .6), l0, .2); c.at(note("contrabass", 31, d, .5, .4), 0, .4); c.at(note("cellos", 43, d-l0, .5, .4), l0, .2); [c.at(hit("claves", None, .6, .2), d-1.1+i*.242, .3) for i in range(3)]; c.out(M, -25, .02)     # and somebody answers: cha, cha, cha
k = int(.25*SR); M[-k:] *= np.linspace(1, 0, k)[:, None]
import soundfile as sf
M = M/max(1, np.abs(M).max()/.97); sf.write(H/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB")
names = ["dan_tranh", "flute", "erhu", "trumpet", "accordion", "electric_bass", "jazz_bass", "conga", "cowbell", "claves", "violins_trem", "violins_pizz", "violins", "violas", "cellos", "contrabass", "bassoon", "trombone", "upright", "clash", "toms"]; (H/"out/instr_credits.txt").write_text("\n".join(S.credits(names)))
