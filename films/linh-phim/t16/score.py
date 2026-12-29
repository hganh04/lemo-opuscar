"""Episode 16, Under duress -> out/score.wav. A Sicilian waltz of our own in E minor at 108: tremolo strings of a plucked guitar, accordion, a clarinet with a past; when the bride runs it turns into drill at 142 with the same tune chopped on the accordion.
The wedding is an organ that means well. The duck leaves to a solo violin. The last door closes on the low strings."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus15 import *
TU = [(0, 71, 2), (2, 76, 1), (3, 79, 2), (5, 78, 1), (6, 76, 2), (8, 74, 1), (9, 71, 3), (12, 72, 2), (14, 76, 1), (15, 74, 2), (17, 72, 1), (18, 71, 2), (20, 67, 1), (21, 66, 3), (24, 71, 2), (26, 76, 1), (27, 79, 2), (29, 83, 1), (30, 81, 2), (32, 79, 1), (33, 76, 3), (36, 78, 1), (37, 79, 1), (38, 81, 1), (39, 78, 2), (41, 75, 1), (42, 76, 5)]
CH = [(40, (59, 64, 67)), (40, (59, 64, 67)), (45, (57, 60, 64)), (40, (59, 64, 67)), (45, (57, 60, 64)), (43, (59, 62, 67)), (40, (59, 64, 67)), (47, (57, 63, 66)), (40, (59, 64, 67)), (43, (59, 62, 67)), (45, (57, 60, 64)), (40, (59, 64, 67)), (47, (57, 63, 66)), (47, (57, 63, 66)), (40, (59, 64, 67)), (40, (59, 64, 67))]
def wal(c, a, e, g=.5, soft=0):
    for i in range(int((e-a)//3)+1):
        r, h = CH[i % 16]; x = a+i*3
        if x < e-.1: c.p(note("contrabass_pizz", r, .8, .85), x, g*1.1)
        for q in (1, 2):
            if x+q < e-.1: [c.p(pl("nylon_guitar", m, .4, .55), x+q+.02*j, g*.5, -.2) for j, m in enumerate(h)]
def lead(c, a, e, f, g=.5, tp=0, pan=.1, off=0): seq(c, f, [(q-off, m+tp, d) for q, m, d in TU if q >= off], g, pan, a, None, e)
MAN = trem("nylon_guitar", .8, 12.)
c, n = cue(0, A("no1"), 108, .45, 1.); wal(c, 1.5, n, .5); lead(c, 1.5, n, MAN, .7); c.at(I.pad(2.4, (40, 47), 1, 420, .3), 0, .4); c.out(M, -23.5, .02)
c, n = cue(A("boss1"), A("boss1")+2.2, 108, .45, 1.); lead(c, 0, n, MAN, .6, 0, .1, 3); [c.p(note("contrabass_pizz", 40, .8, .8), q, .5) for q in (0, 3)]; c.out(M, -26, .2)
c, n = cue(A("title")+.14, A("tu")-.05, 132, .45, 1.); wal(c, 0, n, .8); lead(c, 0, n, MAN, .8); lead(c, 0, n, U("accordion", .7, .04), .3, -12); c.out(M, -21.5, .15); hitall(A("title")+.14, (52, 59, 64, 67), .6)
c, n = cue(X("a4")+.12, A("title"), 60, .3); [c.at(note("contrabass_pizz", m, .5, .9), t, .7) for t, m in ((0, 40), (.26, 41), (.5, 46))]; c.out(M, -24, .1)
c, n = cue(A("tu")+.12, A("bed"), 96, .5, 1.); wal(c, 0, n, .5); lead(c, 0, n, U("clarinet", .7, .03), .45, -12); c.out(M, -24.5, .02)
c, n = cue(A("bed"), A("bed")+.6, 108, .6, 1.); seq(c, U("celesta" if False else "music_box", .7), [(0, 83, .5), (.5, 88, .5)], .5); c.out(M, -28, .02)
hitall(A("bed")+.62, (52, 58, 64, 70), 1.); shiverS(A("bed")+.7, Z("bed"), (76, 77, 82), -20, 1.)
c, n = cue(A("threat"), A("sign"), 84, .5, 1.2); wal(c, 0, n, .5); lead(c, 0, n, U("accordion", .6, .05), .3, -12, .1, 12); c.out(M, -25, .05)
shiverS(A("sign"), X("b4")+.1, (64, 65), -25, 1.); hitall(X("b4")+.14, (52, 55, 59, 64), .6)
c, n = cue(vv("b6")-.1, A("ring"), 96, .45, 1.); lead(c, 0, n, MAN, .6); [c.p(note("contrabass_pizz", 40, .8, .8), q, .5) for q in np.arange(0, n, 3)]; c.out(M, -25.5, .1)
DR = [40, 45, 43, 47]
c, n = cue(A("ring")+.05, inX("c2", .45), 142, .2); drill(c, 0, n, .6, DR); c.out(M, -25, .05); hitall(inX("c2", .45), (52, 59, 64), .5)
c, n = cue(vv("c3")-.1, A("sheet"), 142, .2); drill(c, 0, n, .6, DR); c.out(M, -25.5, .03)
c, n = cue(A("sheet"), A("wed"), 60, .6, 1.3); [c.at(note("tubular_bells", m, 1.6, .8), t, .5) for t, m in ((.05, 76), (.6, 71), (1.15, 79))]; c.out(M, -22, .1)
WED = [(48, 64, 67, 72), (43, 62, 67, 71), (45, 60, 64, 72), (41, 60, 65, 69)]; WT = [(0, 79, 2), (2, 76, 1), (3, 77, 1), (4, 79, 2), (6, 74, 2), (8, 76, 2), (10, 72, 1), (11, 74, 1), (12, 72, 2), (14, 69, 1), (15, 71, 1)]
c, n = cue(A("wed"), A("under"), 92, .7, 1.6); [c.p(note("organ_soft", m, 4*c.b, .7, .04), i*4, .3, -.2+.13*j) for i in range(int(n//4)+1) for j, m in enumerate(WED[i % 4]) if i*4 < n-.3]; seq(c, U("organ_soft", .8, .02), WT, .4, .1); c.out(M, -21.5, .1)
c, n = cue(A("under"), A("aha"), 92, .3); [c.p(lp(note("organ_soft", m, 4*c.b, .6, .1), 900), i*4, .25) for i in range(int(n//4)+1) for m in WED[i % 4] if i*4 < n-.3]; [c.p(note("violins_pizz", m, .3, .6), q, .4) for q, m in zip(np.arange(0, n-.2, 1), (72, 76, 79, 76, 71, 74, 79, 74)*9)]; c.out(M, -27.5, .1)
c, n = cue(A("aha"), vv("e5")-.05, 92, .4); [c.p(note("violins_pizz", 64+i, .3, .7), i*.5, .5) for i in range(int(n*2))]; c.out(M, -25, .02); hitall(inX("e5", .4), (55, 59, 64, 67, 71), .6)
c, n = cue(A("mean"), A("mc"), 142, .2); drill(c, 0, n, .8, DR); lead(c, 0, n, lambda m, d: note("accordion", m, min(d, .22), .8), .45, 0); c.out(M, -23, .06)
c, n = cue(A("mc"), X("f1")+.1, 72, .8, 1.8); [c.p(note("organ_soft", m, 5*c.b, .5, .3), 0, .3) for m in (48, 64, 67, 72)]; c.out(M, -27, .1)
hitall(vv("f2"), (52, 59, 64, 71), 1.)
c, n = cue(A("liar"), A("tape"), 142, .2); drill(c, 0, n, .7, DR); c.out(M, -25, .02)
drone(A("tape"), X("f5")+.1, 40, -30); hitall(X("f5")+.08, (52, 59, 64), .6)
c, n = cue(A("void"), A("fredo"), 142, .2); drill(c, 0, n, .9, DR); lead(c, 0, n, lambda m, d: note("accordion", m, min(d, .24), .85), .5, 0); [stab(c, q, (64, 67, 71), .4, .2) for q in np.arange(0, n-.4, 4)]; c.out(M, -21.5, .05)
c, n = cue(A("fredo")+.1, A("run"), 76, .7, 1.6); lead(c, 0, n, U("violin", .8, .08), .6, 0, .1); pads(c, 0, n, [(52, 59, 67), (45, 57, 64)], 6, .2); c.out(M, -22, .2)
c, n = cue(A("run"), A("catch")+.28, 142, .2); drill(c, 0, n, 1., DR); lead(c, 0, n, lambda m, d: note("accordion", m, min(d, .24), .9), .55, 0); lead(c, 0, n, MAN, .4, 12, -.2); c.out(M, -21, .02)
c, n = cue(A("catch")+.4, vv("g4")-.03, 80, .7, 1.5); [c.p(note("harp", m, 1.4, .7), i*.25, .5) for i, m in enumerate((64, 67, 71, 76, 79, 83, 88))]; pads(c, 0, n, [(52, 64, 71, 76)], 8, .25); c.out(M, -23, .05)
c, n = cue(vv("g4"), A("door"), 142, .2); drill(c, 0, n, 1., DR); lead(c, 0, n, lambda m, d: note("accordion", m, min(d, .24), .9), .55, 0); c.out(M, -21.5, .02)
c, n = cue(A("door")+.1, A("next")-.15, 72, .7, 1.8); lead(c, 0, n, MAN, .5); pads(c, 0, n, [(40, 47, 52), (45, 52, 57), (43, 50, 55), (47, 54, 59)], 6, .5, ("contrabass", "cellos", "cellos"), .7, .4); c.out(M, -22.5, .25)
c, n = cue(vv("i2")-.1, Z("next"), 142, .2); drill(c, 0, n, .7, DR); c.out(M, -25, .05)
c, n = cue(A("end"), DUR, 108, .45, 1.); wal(c, 0, n, .55); lead(c, 0, n, MAN, .7); c.out(M, -22.5, .06)
done(M)
