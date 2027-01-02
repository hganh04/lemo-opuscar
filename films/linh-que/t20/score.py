"""Episode 20, Class action -> out/score.wav. Trailer orchestra in D minor at 92 and one tune, "Năm nghìn": alone on a horn, then on a trumpet when the first gate opens, one more voice with every gate, everybody in D major on the word ACTION, vinahouse at 140 for the charge.
Thầy's lecture is a bossa in slow motion. After the mask there is only a felt piano; the shop at the end dances to the same tune."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus15 import *
TU = [(0, 62, 1.5), (1.5, 65, .5), (2, 69, 2), (4, 67, 1), (5, 65, .5), (5.5, 64, .5), (6, 62, 2), (8, 62, 1.5), (9.5, 65, .5), (10, 70, 2), (12, 69, 1), (13, 67, 1), (14, 69, 2), (16, 74, 1.5), (17.5, 72, .5), (18, 70, 1), (19, 69, 1), (20, 67, 1.5), (21.5, 69, .5), (22, 65, 2), (24, 67, 1), (25, 65, 1), (26, 64, 1), (27, 65, 1), (28, 62, 4)]
MJ = [(q, {65: 66, 70: 71, 72: 73}.get(m, m), d) for q, m, d in TU]
CM = [(38, 50, 57, 65), (34, 50, 58, 62), (31, 50, 55, 62), (33, 49, 57, 64)]; CJ = [(38, 50, 57, 66), (35, 50, 59, 66), (31, 50, 59, 67), (33, 49, 57, 64)]
B = 92
def ost(c, a, e, r=38, g=.5, ch=CM):   # sixteenths in the low strings
    for i, q in enumerate(np.arange(a, e-.05, .5)): h = ch[int((q-a)//4) % 4]; c.p(note("cellos_spic", h[(0, 1, 2, 1)[i % 4]]+(12 if h[0] < 36 and i % 4 == 0 else 0), .2, .85), q, g*(1 if i % 4 == 0 else .7), -.2)
def epic(c, a, e, ch=CM, g=1., mel=TU, ins=("horn", "trumpet"), up=0, drums=1, off=0):
    ost(c, a, e, g=.45*g, ch=ch); pads(c, a, e, ch, 4, .4*g, ("contrabass", "cellos", "violas", "violins"), .8, .1)
    for j, i_ in enumerate(ins): seq(c, U(i_, .9, .03), [(q-off, m+12*(j > 0)+up, d) for q, m, d in mel if q >= off], .55*g, .1-.2*j, a, None, e)
    if drums: [c.p(I.timp(38), q, .6*g) for q in np.arange(a, e-.1, 2)]; [c.p(hit("gran_cassa", None, .9), q, .5*g) for q in np.arange(a, e-.1, 4)]; [c.p(snr(.6), q+u, .22*g) for q in np.arange(a, e-.6, 2) for u in (1, 1.25, 1.5)]
c, n = cue(0, A("forty"), B, .5, 1.2); ost(c, 0, n, g=.6); [c.p(braam(1.6, (38, 45, 50)), q, .7) for q in np.arange(0, n-.5, 4)]; [c.p(I.timp(38), q, .7) for q in np.arange(0, n, 1)]; c.out(M, -20.5, .03)
c, n = cue(inX("n0", .62)-.02, A("snap")-.04, B, .5, 1.4); epic(c, 0, n, CJ, 1., MJ, ("horn", "trumpet"), 0, 1, 16); c.out(M, -20, .03); hitall(inX("n0", .62)-.02, (50, 57, 62, 66, 69), .8)
c, n = cue(A("forty"), A("title"), B, .5, 1.2); epic(c, 0, n, CJ, .9, MJ, ("trumpet",)); c.out(M, -21.5, .03)
shiverS(A("snap"), X("a3")+.32, (62, 68, 74), -21, 2.)
def solo(a, e, ins, notes, lv, bpm=60, wet=.9): c, n = cue(a, e, bpm, wet, 2.4); seq(c, U(ins, .65, .06), notes, .6, 0, 0, None, n); c.out(M, lv, .25); return c
solo(A("dust1")+.1, A("dust3"), "piano", [(0, 74, 1), (1, 72, 1), (2, 69, 1.5), (3.5, 65, 1), (4.5, 64, 2)], -28)
solo(A("dust3"), A("scream"), "cellos", [(0, 62, 1.5), (1.5, 65, .5), (2, 69, 2), (4, 68, 2.5)], -24)
c, n = cue(A("scream"), Z("scream")+.2, 60, .9, 2.4); pads(c, 0, n, [(38, 50, 57, 65)], 8, .5, ("contrabass", "cellos", "violas", "violins_trem"), .8, .2); c.out(M, -20.5, .5)
c, n = cue(A("alone")+.1, A("army"), 66, .9, 2.4); seq(c, U("horn", .7, .06), TU, .7, 0, 0, None, n); c.at(I.pad(max(1, A("army")-A("alone")), (38, 45), 1, 360, .8), 0, .25); c.out(M, -23, .3)
c, n = cue(A("army"), A("left"), B, .5, 1.4); ost(c, 0, n, g=.7); [c.p(braam(1.2, (38, 44, 50)), q, .8) for q in np.arange(0, n-.5, 2)]; c.out(M, -20, .03)
shiverS(A("left")+.1, A("portal")+.1, (69, 74), -26)
g0 = A("portal")+.1; c, n = cue(g0, A("g_thay"), B, .6, 1.6); pads(c, 0, n, CJ, 4, .4, ("contrabass", "cellos", "violas", "violins"), .75, .3); seq(c, U("trumpet", .75, .04), MJ, .6, .1, 0, None, n); rise(c, 0, 2, .3); c.out(M, -21.5, .05)
for i, k in enumerate(("g_thay", "g_me", "g_xuong", "g_ship")): z = ("g_thay", "g_me", "g_xuong", "g_ship", "gates")[i+1]; c, n = cue(A(k), A(z), B, .5, 1.4); epic(c, 0, n, CJ[i:]+CJ[:i], .8+.06*i, MJ, (("trumpet",), ("trumpet", "violins"), ("horn", "trumpet"), ("horn", "trumpet"))[i], (0, 2, 3, 5)[i], 1, 0); c.p(xcrash(.7, 1.6), 0, .35); c.out(M, -22+.4*i, .03)
c, n = cue(A("gates"), A("all"), B, .5, 1.6); epic(c, 0, n, CJ, 1.1, MJ, ("horn", "trumpet"), 7, 1, 16); c.p(xcrash(.8, 2.), 0, .4); rise(c, 0, n, .2); c.out(M, -19, .06)
drone(A("all"), A("class"), 38, -28); c, n = cue(vv("d2")-.05, vv("d3")-.08, 60, .6); c.at(I.trem(max(.4, vv("d3")-vv("d2")-.1), (50, 57, 62), 1, 0, 2000, 12), 0, .4); rise(c, 0, n, .5); c.out(M, -24, .01)
hitall(vv("d3")-.06, (50, 57, 62, 66, 69), 1.1)
BV = 140
def vina(c, a, e, g=1., ch=CJ, mel=MJ, ins=None, k=2.):   # the club of this town: offbeat bass, claps, the tune twice as fast
    four(c, a, e, g, .6, .4, hkick)
    for i, x in enumerate(np.arange(a, e-.05, .5)):
        if i % 2: c.p(np.tanh(2*sub(.16, ch[int((x-a)//4) % 4][0], 1, 0, 3, .12)), x, .7*g)
    seq(c, ins or (lambda m, d: I.brass(min(d, .5)*1., (m+12, m), 1, 4800)), [(q/k*1., m, d/k) for q, m, d in mel], .5*g, .1, a, 32/k, e); arps(c, a, e, [h[1:] for h in ch], lambda m, d: I.arp(.12, m+12, 1, .3, 3600), .25, 4, .16*g, (0, 1, 2, 1), 0, .25)
c, n = cue(vv("d3")+.12, A("charge"), BV, .3, .9); vina(c, 0, n, .9); c.out(M, -20, .02)
c, n = cue(A("charge"), Z("charge")-.55, BV, .3, .9); vina(c, 0, n, 1.); [c.p(I.timp(38), q, .5) for q in np.arange(0, n, .5)]; c.out(M, -18.5, .01); hitall(Z("charge")-.55, (38, 50, 57, 62, 66), 1.2)
def bossa(c, a, e, g=.5):
    for i, x in enumerate(np.arange(a, e-.05, 4)):
        h = [(50, 66, 69, 73), (52, 67, 71, 74), (45, 67, 71, 73), (50, 66, 69, 73)][i % 4]; [c.p(note("contrabass_pizz", h[0]-12+u, .6, .8), x+q, g) for q, u in ((0, 0), (1.5, 7), (2, 7), (3.5, 0)) if x+q < e-.1]; [c.p(pl("nylon_guitar", m, .4, .6), x+q, .35*g) for q in (0, 1, 2.5, 3.5) for m in h[1:] if x+q < e-.1]
    [c.p(hat(1), q, .1*g) for q in np.arange(a, e, .5)]; seq(c, U("flute", .6, .04), [(0, 78, 1.5), (1.5, 76, .5), (2, 74, 1), (3, 78, 1), (4, 76, 3), (8, 79, 1.5), (9.5, 78, .5), (10, 76, 1), (11, 73, 1), (12, 74, 3)], .5*g, .15, a, 16, e)
c, n = cue(A("mean")+.15, A("stack"), 118, .4, 1.); bossa(c, 0, n); c.out(M, -25.5, .05)
c, n = cue(A("stack"), A("stack")+1.1, BV, .4, 1.); rise(c, 0, n, .7); [c.p(snr(1), q, .2+.6*q/n) for q in np.concatenate([np.arange(0, n/2, .5), np.arange(n/2, n, .25)])]; ost(c, 0, n, g=.5, ch=CJ); c.out(M, -21, .01); hitall(A("stack")+1.1, (50, 57, 62, 66, 69), 1.)
c, n = cue(A("inev"), X("f1")+.3, B, .5, 1.4); [c.p(braam(1.6, (38, 44, 50)), q, .8) for q in np.arange(0, n-.3, 2.5)]; ost(c, 0, n, g=.6); c.out(M, -20.5, .01)
solo(A("intern")+.05, X("f2")+.26, "piano", [(0, 62, 1.5), (1.5, 66, .5), (2, 69, 2), (4, 74, 3)], -24, 76); hitall(X("f2")+.3, (50, 57, 62, 66, 69, 74), 1.2)
c, n = cue(A("fall")+.1, A("fall")+1.4, 60, .9, 2.4); pads(c, 0, n, [(50, 57, 66, 74)], 4, .4, ("cellos", "violas", "violins", "violins"), .5, .3); c.out(M, -26, .2)
FE = lambda m, d: lp(note("piano", m, d+.4, .5), 1700)
c, n = cue(A("face")+.2, X("g3")+.05, 58, .8, 2.2); seq(c, FE, MJ, .8, 0, 0, None, n); [c.p(FE(m, 3), i*4, .4) for i in range(int(n//4)+1) for m in CJ[i % 4][1:] if i*4 < n-.5]; c.out(M, -27, .3)
c, n = cue(A("give")+.1, A("pay"), 66, .8, 2.2); seq(c, FE, MJ, .6, 0, 0, None, n); pads(c, 0, n, CJ, 4, .35, ("cellos", "violas", "violins", "violins"), .55, .4); seq(c, U("violin", .7, .08), [(q-16, m, d) for q, m, d in MJ if q >= 16], .4, .1, max(0, (A("sip")-A("give"))/(60/66)), None, n); c.out(M, -23.5, .3)
c, n = cue(A("pay"), A("bye"), 104, .3); [c.p(note("violins_pizz", m, .3, .7), q, .5) for q, m in zip(np.arange(0, n-.2, 1), (62, 66, 69, 66, 64, 67, 71, 67)*4)]; c.out(M, -27, .1)
c, n = cue(A("bye"), A("post"), 128, .3, .9); vina(c, 0, n, .95, CJ, MJ, lambda m, d: note("accordion", m+12, min(d, .5), .85)); [stab(c, q, (66, 69, 74), .35, .2) for q in np.arange(0, n-.4, 4)]; c.out(M, -20, .25)
c, n = cue(A("post")+.4, A("post")+2.05, 60, .8, 2.); c.at(I.pad(1.6, (38, 44), 1, 380, .5), 0, .6); c.at(I.trem(1.6, (74, 75), 1, 1., 2600, 12), 0, .2); c.out(M, -24, .01); hitall(A("post")+2.05, (50, 56, 62), .45)
done(M)
