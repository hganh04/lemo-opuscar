"""Original score of episode 11 -> out/score.wav. A Tết remix without words: vinahouse at 130 in F major pentatonic, lion-dance drums, shawm, đàn tranh, bamboo flute.
One tune, written for this film. Dad has it four times slower on a nylon guitar, with a monochord behind. After the bowl, and while she reads, there is nothing. The first morning lifts it a tone."""
import json
from tet import *
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
HT = {e["type"]: e["t"] for e in E["ev"] if e["type"] in ("goldHit", "bowlBreak", "bladeStop")}
B = 130; b = 60/B; SC = (5, 7, 9, 0, 2)
TH = [(0, 72, .5), (.5, 74, .5), (1, 77, .5), (1.5, 74, .5), (2, 72, 1), (3, 69, .5), (3.5, 72, .5), (4, 74, .5), (4.5, 77, .5), (5, 79, .5), (5.5, 77, .5), (6, 74, 1), (7, 72, 1),
      (8, 77, .5), (8.5, 77, .5), (9, 79, .5), (9.5, 81, .5), (10, 79, 1), (11, 77, .5), (11.5, 74, .5), (12, 72, .5), (12.5, 74, .5), (13, 77, .5), (13.5, 74, .5), (14, 79, 2),
      (16, 81, 1), (17, 79, .5), (17.5, 77, .5), (18, 79, .5), (18.5, 81, .5), (19, 84, 1), (20, 81, .5), (20.5, 79, .5), (21, 77, .5), (21.5, 74, .5), (22, 72, 1), (23, 74, 1),
      (24, 77, .5), (24.5, 74, .5), (25, 72, .5), (25.5, 69, .5), (26, 72, .5), (26.5, 74, .5), (27, 77, 1), (28, 79, .5), (28.5, 77, .5), (29, 74, .5), (29.5, 79, .5), (30, 77, 2)]
CH = [(41, 57, 60, 65), (38, 57, 62, 65), (34, 58, 62, 65), (36, 55, 60, 64), (41, 57, 60, 65), (38, 57, 62, 65), (43, 58, 62, 65), (36, 55, 60, 64)]     # F Dm Bb C | F Dm Gm C
P = lambda c, a, e, ins, g=.5, tr=0, sp=1., skip=0.: play(c, a, e, TH, ins, g, tr, sp, skip, 32, SC)
def full(t0, t1, lv, tail=.02, tr=0, skip=0., ken_=.42, cym=.3):
    c = C2(N, t0, t1, B, .15, .32); n = c.n; ch = [tuple(m+tr for m in x) for x in CH]; k = int(skip//4); ch = ch[k:]+ch[:k]
    P(c, 0, n, "tranh", 1.05, tr, 1., skip); P(c, 0, n, "lead", .34, tr, 1., skip); P(c, 0, n, "sao", .6, tr, 1., skip); P(c, 0, n, "ken", ken_*1.45, tr, 1., skip); stabs(c, 0, n, ch, .22); pads(c, 0, n, ch, .2, 0, 4, .7)
    c.pump(0, n, .6); vina(c, 0, n, ch, root=29+tr); lion(c, 0, n, .5, cym); c.at(hit("clash", None, 1., 2.), 0, .5); gliss(c, 0, [s % 12 for s in (np.array(SC)+tr)], 60, True, .4); c.out(M, lv, tail)
# 1 · falling: the festival drum in a hurry
h = HT["goldHit"]; c = C2(N, 0, h-.03, B, .25); d = c.t1; drumroll(c, 0, c.n, .35, .95); [c.at(hardkick(), i*b, .55) for i in range(int(d/b)+1)]; [c.at(ken(.3, m), i*.36, .42) for i, m in enumerate((84, 81, 79, 77, 74, 72, 69, 67)) if i*.36 < d-.2]; [c.at(xap(), i*b/2, .3) for i in range(int(d*2/b))]; c.at(sub(d, 41, 1., -12, tau=3.), 0, .4); c.at(riser(d, 200, 7000), 0, .25); c.out(M, -20, .004)
# 2 · the director enters like a lion
full(A("hello")+.3, X("a3", .5)-.1, -21, .008)
c = C2(N, X("a3", .5)-.1, A("knock"), 60, .6, 1.); d = c.t1-c.t0; c.at(I.trem(d, (77, 78), .8, 0, 5000, 14), 0, .3); c.at(note("violins_trem", 80, d, .7), 0, .25); c.out(M, -29, .1)
# 3 · knuckles, then money
c = C2(N, A("knock"), A("case"), B, .16); n = c.n; P(c, 0, n, "tranh", .6); vina(c, 0, n, CH, .55, 0, .3, .7, 0); lion(c, 0, n, .22, .16, .5); c.out(M, -25, .02)
c = C2(N, A("case")+.3, A("tower"), B, .4, .9); n = c.n; pads(c, 0, n, [(34, 53, 58, 62, 65), (36, 55, 60, 64, 67)], .2, 12, 8, .6); [c.p(note("dan_tranh", m, .6, .6), i*.5, .3, -.3+.1*(i % 7)) for i, m in enumerate((65, 69, 72, 77, 81, 77, 74, 72, 67, 72, 74, 79, 81, 79, 77, 74, 72, 74, 77, 81)) if i*.5 < n-.3]; build(c, c.t1-c.t0-1.4, 1.4, .25); c.out(M, -25.5, .05)
# 4 · eight floors up; the chair goes off
L4 = X("a6")-.15; c = C2(N, A("tower"), L4, B, .15); n = c.n; [c.p(hardkick(), q, .55) for q in np.arange(0, n-2, 1)]; [c.p(donk(.09, 29+(0, 0, 3, 5, 7, 7, 9, 12)[int(q/n*8) % 8]), q+.5, .7) for q in np.arange(0, n, 1)]; [c.p(note("dan_tranh", (65, 69, 72, 74, 77)[i % 5]+(12 if i > n else 0), .3, .7), i*.5, .3+.2*i/(n*2), -.2) for i in range(int(n*2))]; drumroll(c, n-8, n, .08, .7); build(c, c.t1-c.t0-1.85, 1.83, .55); c.out(M, -23.5, .004)
full(L4+.05, A("ask"), -18.4, .02, 0, 0, .5)
# 5 · the joke, and who pays for it
c = C2(N, A("laugh"), A("leaf")-.02, B, .12); n = c.n; [c.p(note("tuba", m, .3, .9), q, .7) for q, m in ((0, 41), (1, 36), (2, 41), (3, 36), (4, 38), (5, 33), (6, 36), (7, 31)) if q < n-.1]; [c.p(ken(.16, m), q+.5, .3) for q, m in ((0, 72), (1, 72), (2, 74), (3, 72), (4, 69), (5, 69)) if q+.5 < n]; lion(c, 0, n, .3, .2, .3); c.out(M, -25, .003)     # and it stops
c = C2(N, A("leaf")+.25, HT["bowlBreak"]-.6, 60, .7, 1.6); c.at(bau(2.4, 62, 1., 65), 0, .7); c.at(note("guitar_nylon", 50, 2.2, .5), .05, .5); c.out(M, -28, .3)
# 6 · five seconds
q0 = A("quiz"); go = X("q1")+.15; c = C2(N, q0, Z("quiz"), B, .12); gg = (go-q0)/b; vina(c, 0, gg-1, CH, .5, .3, .2, .7, .8); lion(c, 0, gg-1, .16, .12, .4)
for i in range(5): t_ = go-q0+i; o = (0, 2, 4, 7, 9)[i]; c.at(hardkick(), t_, .65); c.at(donk(.2, 41+o-12), t_+.23, .7); c.at(note("dan_tranh", 65+o, .4, .9), t_, .6); c.at(note("dan_tranh", 77+o, .3, .7), t_+.5, .4); c.at(bigdrum(0), t_, .5); c.at(bigdrum(1), t_+.5, .4); [c.at(bigdrum(1+j % 2), t_+.5+j*.125, .2+.1*i) for j in range(4 if i > 2 else 0)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .3); c.out(M, -22.5, .03)
# 7 · two things that match
c = C2(N, A("badge")+.2, X("c1"), 60, .7, 1.4); d = c.t1-c.t0; c.at(note("contrabass", 38, d, .5, .4), 0, .4); c.at(note("dan_tranh", 69, 1.5, .6), .1, .4); c.at(note("dan_tranh", 72, 1.5, .6), 1.15, .45); c.at(note("cellos", 50, d-1., .45, .5), 1.1, .25); c.out(M, -29, .4)
# 8 · two months: the same tune, his guitar
SLOW = [(0, 72, 1), (1, 74, .5), (1.5, 77, 1.2), (2.7, 74, .3), (3, 72, 1), (4, 69, 1), (5, 67, .5), (5.5, 69, .5), (6, 65, 2), (8, 62, 1), (9, 65, .5), (9.5, 67, .5), (10, 69, 1.5), (11.5, 67, .5), (12, 65, 3)]
c = C2(N, A("bench")-.1, A("sign")+.3, 78, .5, 1.4); n = c.n; play(c, 0, n-1, SLOW, "nylon", .8, 0, 1., 0, 64, SC); [c.p(note("guitar_nylon", m, 2.2, .42), q, .45, .1) for q, m in ((0, 41), (2, 48), (4, 38), (6, 45), (8, 46), (10, 41), (12, 43), (13, 48)) if q < n-.5]; play(c, 6, n-1, [(0, 77, 2), (2, 74, 2), (4, 72, 2), (6, 69, 3)], "erhu", .13, 0, 1., 0, 64, SC); c.out(M, -24, .6)
# 9 · three hundred names; the rule of the house
c = C2(N, V["d1"]-.2, X("d1", .68), B, .3, .8); n = c.n; [c.p(bigdrum(0), q, .6*(q/n*.6+.4)) for q in np.arange(0, n, 1)]; [c.p(I.wood(80), q+.5, .3) for q in np.arange(0, n, 1)]; c.at(I.trem(c.t1-c.t0, (50, 51), 1., 2, 1800, 12), 0, .3); c.out(M, -28, .02)
c = C2(N, V["d3"]+.3, A("eat")+.6, 60, .7, 1.6); d = c.t1-c.t0; [c.at(note("cellos" if m < 55 else "violas", m, d, .4, .8), 0, .2) for m in (46, 53, 57)]; c.at(bau(2.2, 69, 1., 72), X("d3", .74)-c.t0, .4); c.out(M, -29, .5)
# 10 · the same sentence
cA, cB = X("d4", .36), X("d4")+.25; c = C2(N, cA-.03, cB+.12, 78, .6, 1.4); d = c.t1-c.t0; [c.at(note("violas" if m < 62 else "violins", m, d, .45, .4), 0, .2) for m in (57, 60, 65)]; c.at(note("cellos", 41, d, .5, .3), 0, .3); play(c, 0, c.n, SLOW, "nylon", .6, 0, 1., 0, 64, SC); c.out(M, -25, .25)
c = C2(N, V["e1"]-.3, V["e2"]-.14, 60, .5, 1.); d = c.t1-c.t0; [c.at(note("violins_trem", m, d, .6), 0, .2) for m in (69, 72)]; c.at(note("cellos", 45, d, .5, .3), 0, .3); c.out(M, -27, .004)     # Thầy thinks it is him
c = C2(N, V["e3"]-.1, A("paper")+.8, 72, .6, 1.5); n = c.n; [c.p(note("guitar_nylon", m, 1.8, .6), q, .7) for q, m in ((0, 53), (1, 60), (2, 65), (3, 69), (4.5, 67), (5, 65)) if q < n-.2]; c.at(note("erhu", 69, c.t1-c.t0-1.6, .5, .3), 1.4, .14); c.out(M, -26.5, .7)
# 11 · nothing while she reads. The sky
c = C2(N, A("air"), HT["bladeStop"]-.01, 60, .7, 1.6); d = c.t1-c.t0; c.at(note("contrabass", 38, d, .5, .6), 0, .5); c.at(I.trem(d, (62, 63), .9, 5, 2600, 9), .4, .25); c.at(riser(1.4, 200, 7000), d-1.42, .5); c.out(M, -25, .004)
c = C2(N, HT["bladeStop"], A("open")+.3, B, .35, .7); n = c.n; c.at(sub(1.2, 29), 0, .9); c.at(hit("gran_cassa", None, 1.), 0, .7); drumroll(c, 1, n, .15, .8); [c.p(xap(), q, .25) for q in np.arange(1, n, .5)]; c.at(note("violins_trem", 81, c.t1-c.t0, .8), 0, .22); c.at(riser(1.2, 300, 9000), c.t1-c.t0-1.22, .4); c.out(M, -22.5, .004)
c = C2(N, A("open")+.3, A("sign2")+.1, B, .32, .8); n = c.n; P(c, 0, n, "violins", .62); P(c, 0, n, "tranh", .8); P(c, 0, n, "erhu", .4); pads(c, 0, n, CH, .34, 0, 4, .8); pads(c, 0, n, CH, .15, 12, 4, .6); c.pump(0, n, .45); vina(c, 0, n, CH, .6, .4, .2, .75, .9); c.at(hit("clash", None, .9, 2.4), 0, .45); gliss(c, 0, SC, 60, True, .4); c.out(M, -21.5, .35)
c = C2(N, A("sign2")+.1, A("morning"), 78, .5, 1.3); n = c.n; [c.p(note("guitar_nylon", m, 1.8, .6), q, .7) for q, m in ((0, 53), (1, 60), (2, 65), (3, 69), (4, 50), (5, 57), (6, 62), (7, 65), (8, 46), (9, 58), (10, 62), (11, 65)) if q < n-.2]; c.at(note("violas", 60, c.t1-c.t0, .32, 1.), .5, .16); c.out(M, -26.5, .5)
# 12 · the first morning of the year, one tone higher
m0 = A("morning")+.5; c = C2(N, A("morning"), m0, 60, .5, 1.); c.at(riser(.5, 300, 6000), 0, .3); c.at(hit("gong", None, .6, 2.4), .05, .5); [c.at(bigdrum(1+i % 2), .1+i*.07, .25+.06*i) for i in range(6)]; c.out(M, -26, .1)
full(m0, A("cha")+.1, -19.6, .5, 2, 0, .36, .26)
c = C2(N, A("cha")+.1, A("hand"), 78, .5, 1.3); n = c.n; pads(c, 0, n, CH, .15, 0, 4, .45); play(c, 0, n-.5, SLOW, "nylon", .75, 0, 1., 0, 64, SC); play(c, 1.5, n-.5, [(0, 77, 1.5), (1.5, 74, .5), (2, 72, 2), (4, 69, 2)], "erhu", .14, 0, 1., 0, 64, SC); c.out(M, -25.5, .02)
# 13 · that hand
c = C2(N, A("hand"), A("blind"), B, .15); n = c.n; [c.p(note("tuba", m, .22, 1.), q, .8) for q, m in ((.3, 41), (1.3, 40), (2.3, 39), (3., 29)) if q < n]; [c.p(ken(.18, m), q+.4, .35) for q, m in ((.3, 77), (1.3, 76), (2.3, 75)) if q < n-.4]; c.at(I.trem(c.t1-c.t0, (77, 78, 80), .8, 1, 5000, 15), .1, .2); c.out(M, -23.5, .01)
c = C2(N, A("blind"), A("end"), B, .15); n = c.n; P(c, 0, n, "tranh", .5, 0, 1., 16); vina(c, 0, n, CH[4:]+CH[:4], .4, 0, .3, .7, 0); lion(c, 0, n, .16, .12, .5); c.out(M, -26, .02)
full(A("end"), DUR, -20.6, .02, 0, 0, .36)
k = int(.25*SR); M[-k:] *= np.linspace(1, 0, k)[:, None]
import soundfile as sf
M = M/max(1, np.abs(M).max()/.97); sf.write(H/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB")
names = ["dan_tranh", "flute", "erhu", "violins_trem", "violins", "violas", "cellos", "contrabass", "tuba", "guitar_nylon", "gong", "clash", "gran_cassa", "toms"]; (H/"out/instr_credits.txt").write_text("\n".join(S.credits(names)))
