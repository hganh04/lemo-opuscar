"""Episode 17, Red herring -> out/score.wav. Detective funk in C minor at 122: a muted trumpet with the tune, slapped bass, a scratching guitar, bongos; the saxophone comes in when somebody puts on glasses.
The counting test is a game show's vibraphone clock. The big reveal is the same band played backwards, then on tiptoe. Ông Trùm keeps his waltz from episode 16."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus15 import *
B = 122; CH = [(48, 63, 67, 70), (44, 60, 63, 67), (46, 62, 65, 70), (43, 59, 62, 65)]                      # Cm7 Abmaj7 Bb G7
RI = [(0, 72, .5), (.75, 75, .25), (1, 77, .5), (1.5, 78, .25), (1.75, 79, 1), (3, 75, .5), (3.5, 72, .5), (4, 70, .5), (4.75, 72, 1), (6, 67, .5), (6.5, 70, .5), (7, 72, .75), (8, 72, .5), (8.75, 75, .25), (9, 77, .5), (9.5, 78, .25), (9.75, 79, .75), (10.75, 82, .25), (11, 84, 1), (12, 82, .5), (12.75, 79, .5), (13.5, 77, .25), (13.75, 75, .25), (14, 74, 1.5)]
BS = ((0, 0, .4), (.75, 0, .2), (1.5, 12, .2), (1.75, 10, .2), (2.5, 7, .3), (3, 0, .2), (3.5, 3, .2))
def slapb(m, d): x = note("electric_bass", m, d, .95); return np.tanh(1.6*x)+.18*hp(np.pad(I.nz(400), (0, max(0, len(x)-400)))[:len(x)], 1800)
def wah(m, d): x = note("electric_guitar", m, .16, .8); n = len(x); t = np.arange(n)/SR; return bp(x, 500, 2600)*1.3
def funk(c, a, e, g=1., gtr=1, bass=1):
    for k, x in enumerate(np.arange(a, e-.01, 4)):
        r = (36, 32, 34, 31)[k % 4]
        for q in (0, 1.5, 2.75): x+q < e and c.p(kck(.9), x+q, .7*g)
        for q in (1, 3): x+q < e and (c.p(snr(.8), x+q, .5*g), c.p(I.clap(1), x+q, .2*g))
        for i in range(16): x+i*.25 < e and c.p(hat(1, i % 8 == 6), x+i*.25, (.16 if i % 4 == 2 else .09)*g, .25)
        if bass: [c.p(slapb(r+u, d*c.b), x+q, .7*g) for q, u, d in BS if x+q < e-.05]
        if gtr: [c.p(wah(m, .1), x+q, .34*g, -.3) for q in (.5, 1.25, 2.25, 2.5, 3.25, 3.75) for m in CH[k % 4][2:] if x+q < e-.05]
def tune(c, a, e, ins="trumpet_mute", g=.5, tp=0, pan=.1, off=0): seq(c, U(ins, .85, .01), [(q-off, m+tp, d) for q, m, d in RI if q >= off], g, pan, a, 16, e)
c, n = cue(0, 5.9, 120, .2); four(c, 0, n, .7, .4, .3); [c.p(note("vibraphone_hard", (72, 79, 75, 82)[i % 4]+(12 if i % 8 > 5 else 0), .3, .85), i*.5, .5, .2) for i in range(int(n*2))]; [c.p(note("marimba", 48+(i//8 % 2)*2, .3, .9), i, .5) for i in range(int(n))]; rise(c, 6, n, .3); c.out(M, -22.5, .05); hitall(5.8, (60, 67, 72, 76), .6)
c, n = cue(A("count"), A("safe"), 120, .2); four(c, 0, n, .7, .5, .3); [c.p(I.brass(.3, ms, 1, 4000), q, .4) for q, ms in ((0, (67, 72, 76)), (1.5, (67, 72, 76)), (2, (69, 74, 77)), (3, (71, 74, 79)))]; c.out(M, -22.5, .1)
c, n = cue(A("title")+.14, A("conan"), 126, .2); funk(c, 0, n, .9); tune(c, 0, n, g=.55); c.out(M, -20.5, .05); hitall(A("title")+.14, (60, 63, 67, 70), .6)
drone(A("safe")+.2, vv("b2")-.1, 36, -27); hitall(vv("b2")-.02, (48, 54, 60, 63), .6)
c, n = cue(A("conan"), Z("conan"), B, .3); funk(c, 1, n, .9); [c.p(I.brass(.5, ms, 1, 4600), q, .6) for q, ms in ((0, (60, 67, 72, 75)), (.75, (62, 69, 74, 77)))]; tune(c, 1, n, "alto_sax", .6); c.out(M, -20.5, .03)
c, n = cue(A("guilty"), X("b4")+.02, B); funk(c, 0, n, .6); tune(c, 0, n, "trumpet_mute", .45); c.out(M, -24.5, .02)
c, n = cue(A("enter"), X("c1")+.1, B); [c.p(note("contrabass_pizz", m, .4, .9), q, .6) for q, m in zip(np.arange(0, n, 1), (36, 39, 41, 42, 43, 42, 41, 39))]; [c.p(I.hat(1), q+.5, .12) for q in np.arange(0, n-.5, 1)]; c.out(M, -26, .02)
c, n = cue(A("bow"), vv("c4")-.1, B, .25); [c.p(note("contrabass_pizz", m, .4, .9), q, .6) for q, m in zip(np.arange(0, n, 1), (36, 39, 41, 42, 43, 42, 41, 39)*6)]; tune(c, 0, n, "clarinet_stac", .35, 0); [c.p(I.brush(1, .18), q, .25) for q in np.arange(1, n, 2)]; c.out(M, -26, .02)
c, n = cue(vv("c5")-.12, Z("hm"), B); [c.p(note("bassoon_stac", m, .3, .8), q, .5) for q, m in ((0, 48), (.5, 47), (1, 46), (1.5, 43))]; c.out(M, -26, .1)
c, n = cue(A("think"), vv("d2")-.1, B, .4); c.at(I.trem(Z("think")-A("think"), (60, 66), 1, 1., 2600, 12), 0, .4); c.out(M, -26, .05); hitall(inX("d1", .5), (60, 63, 66, 72), .7)
c, n = cue(vv("d2")-.05, A("back"), B); funk(c, 0, n, .8); rise(c, 0, n, .3); c.out(M, -23, .02)
c, n = cue(A("back")+.65, A("found"), 92, .5, 1.); [c.p(note("contrabass_pizz", m, .5, .95), q, .8) for q, m in zip(np.arange(0, n-.1, .5), (36, 36, 39, 36, 41, 42, 41, 39)*3)]; [c.p(note("vibraphone", m, 1., .6), q, .3, .2) for q, m in ((0, 75), (1.5, 78), (3, 84), (4, 83))]; c.out(M, -23, .02)
hitall(vv("d3")-.05, (48, 54, 60, 66), 1.); shiverS(vv("d3")+.2, vv("d4")-.1, (72, 73, 78), -24)
c, n = cue(vv("d4")-.05, A("ship"), B); funk(c, 0, n, .8); tune(c, 0, n, "alto_sax", .5); c.out(M, -23, .04)
c, n = cue(A("ship"), A("boss"), 132, .2); funk(c, 0, n, .9); seq(c, U("trumpet", .8, .01), [(0, 79, .5), (.5, 82, .5), (1, 84, 1), (2.5, 82, .5), (3, 79, 1), (4, 77, .5), (4.5, 79, .5), (5, 75, 1.5)], .4, .1, 0, 8, n); c.out(M, -23.5, .04)
WZ = [(0, 71, 2), (2, 76, 1), (3, 79, 2), (5, 78, 1), (6, 76, 2), (8, 74, 1), (9, 71, 3)]
c, n = cue(A("boss"), X("f1")+.9, 108, .5, 1.); seq(c, trem("nylon_guitar", .8, 12.), WZ, .65, .1); [c.p(note("contrabass_pizz", 40, .8, .85), q, .5) for q in np.arange(0, n, 3)]; c.out(M, -24, .02)
c, n = cue(A("slap")+.05, Z("slap"), B); funk(c, 0, n, .9); c.out(M, -23, .04)
c, n = cue(A("vy"), vv("g3")-.05, B); [c.p(note("contrabass_pizz", m, .4, .9), q, .6) for q, m in zip(np.arange(0, n, 1), (36, 43, 41, 42)*6)]; tune(c, 0, n, "trumpet_mute", .4); [c.p(I.hat(1), q+.5, .14) for q in np.arange(0, n-.5, 1)]; c.out(M, -25, .02)
TR = X("g3")+.17
c, n = cue(TR, Z("deal"), 76, .3); [c.p(kck(1), q, .9) for q in (0, .75, 2, 2.5)]; [c.p(snr(1), q, .7) for q in (1, 3)]; [c.p(hat(1), q, .2) for q in np.arange(0, n, .25)]; [c.p(sub(.7, m, 1, 0, 2.8, .5), q, .8) for q, m in ((0, 36), (.75, 36), (2, 32), (2.5, 34))]; [c.p(I.brass(.3, ms, 1, 4200), q, .5) for q, ms in ((0, (60, 63, 67)), (.75, (60, 63, 67)), (1.5, (62, 65, 70)))]; c.out(M, -19.5, .03)
c, n = cue(A("again")+.2, Z("again"), 92, .5, 1.); [c.p(note("contrabass_pizz", m, .5, .9), q, .7) for q, m in zip(np.arange(0, n-.1, .5), (36, 36, 39, 36, 41, 42, 41, 39)*3)]; [c.p(note("vibraphone", m, 1., .6), q, .3, .2) for q, m in ((0, 75), (1.5, 78), (3, 84))]; c.out(M, -24.5, .05)
c, n = cue(A("next"), Z("next"), B); funk(c, 0, n, .7); c.out(M, -25, .05)
c, n = cue(A("end"), DUR, B); funk(c, 0, n, 1.); tune(c, 0, n, "alto_sax", .55); c.out(M, -22, .05)
done(M)
