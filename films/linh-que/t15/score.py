"""Episode 15, Skeleton argument -> out/score.wav. A bossa for a skeleton, 96: nylon guitar, double bass, brushes, and a xylophone, which is what bones sound like. At twenty to midnight the same tune is asleep.
From "Để tui cãi giùm ổng" on there is only the guitar: the melody of the season, for a father who says one sentence."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from que import *
B = 96
CH = [(40, 59, 62, 66, 69), (45, 55, 61, 64, 71), (38, 57, 61, 66, 69), (47, 57, 62, 66, 69)]      # Em9 A13 Dmaj7 Bm7
XY = [(0, 83, .5), (.5, 81, .5), (1, 78, .5), (1.5, 81, 1), (3, 76, .5), (3.5, 78, .5), (4, 79, .5), (4.5, 78, .5), (5, 76, .5), (5.5, 73, 1.5), (8, 78, .5), (8.5, 76, .5), (9, 73, .5), (9.5, 74, 1), (11, 69, .5), (11.5, 71, .5), (12, 73, .5), (12.5, 74, .5), (13, 76, .5), (13.5, 74, 1.5)]
xy = lambda m, d: note("xylophone", m, .3, .75)
def bossa(c, a, e, g=1., tune=1, bones=1):
    for i, x in enumerate(np.arange(a, e-.05, 4)):
        k = CH[i % 4]
        for q in (0, 1, 1.5, 2.5, 3.5): x+q < e-.05 and [c.p(NY(m, .3), x+q+.012*j, .2*g, -.15) for j, m in enumerate(k[1:])]
        for q, m in ((0, k[0]), (1.5, k[0]+7), (2, k[0]+7), (3.5, k[0]+(2 if i % 2 else 5))): x+q < e-.05 and c.p(note("contrabass_pizz", m, .5, .85), x+q, .55*g)
        for q in np.arange(0, 4, .5): x+q < e and c.p(hat(1), x+q, .1*g, .3)
        for q in (1, 3): x+q < e and c.p(I.brush(1, .18), x+q, .3*g, .2)
        for q in (0, 1.5, 3, 5-4+.0, 2.5): bones and x+q < e and c.p(I.wood(90 if q % 1 else 84), x+q, .13*g, -.3)
    tune and seq(c, xy, XY, .34*g, .12, a, 16, e, .08)
def sec(a, b, lv=-23, g=1., tune=1, wet=.25, bones=1): c, n = cue(a, b, B, wet, .6); n > .4 and bossa(c, 0, n, g, tune, bones); c.out(M, lv, .06)
c, n = cue(0, Z("hook"), B, .3, .7); hit_ = [c.at(xy(m, .3), t, .5) for m, t in ((86, .02), (83, .1), (79, .18), (74, .26))]; c.at(I.timp(40), 0, .8); bossa(c, 1, n, 1., 1); c.out(M, -22.5, .05)
sec(A("lose"), vv("a2")-.04, -23.5, 1., 0)
c, n = cue(X("a2")+.08, Z("lose"), B, .3); [c.p(xy(m, .3), q, .5) for q, m in ((0, 71), (.33, 69), (.66, 67), (1, 64))]; c.out(M, -22, .05)
c, n = cue(A("title")+.12, A("brief")-.06, B, .3, .9); bossa(c, 0, n, 1.1, 1); [c.p(I.brass(.3, k, 1, 3600), q, .32) for q, k in ((0, (59, 62, 66, 69)), (1.5, (61, 64, 67, 71)), (4, (57, 61, 66, 69)))]; c.out(M, -21, .06)
sec(A("brief")+.1, A("go"), -25, 1., 0); sec(A("go"), A("call")-.1, -23, 1.1, 1)
sec(A("call")+.5, X("c6")-.6*D["c6"], -26.5, .9, 0)
bed(A("snap")+1.2, A("alone")+.4, (45, 52), -33)
c, n = cue(X("c7")+.25, A("box")-.05, 60, .6, 1.2); [c.p(NY(m, 1.6), q, .5) for q, m in ((0, 69), (.75, 66), (1.5, 64), (2.1, 62))]; c.out(M, -27, .4)
sec(A("box")+.1, A("lightup")+.4, -25, 1., 1); c, n = cue(A("lightup")+.48, Z("lightup")-.05, B, .5, 1.); [c.at(note("glockenspiel", m, .8, .7), i*.06, .4) for i, m in enumerate((74, 78, 81, 86, 90))]; bossa(c, .5, n, 1., 0); c.out(M, -24, .1)
shiverS(A("out")+.1, A("out")+1.8, (62, 63), -27, 1.2); c, n = cue(A("out")+1.75, Z("out")-.95, B, .3); bossa(c, 0, n, 1., 1); c.out(M, -25, .05)
sec(A("plead")+.1, Z("plead"), -24.5, 1., 1)
c, n = cue(A("sleep")+.05, vv("e2")-.25, 54, .5, 1.); [c.p(xy(m, .5), q, .4) for q, m in ((0, 71), (.66, 69), (1.33, 66))]; c.out(M, -28, .2)
sec(A("which"), A("peel")+.2, -26, .9, 0, .25, 0); c, n = cue(inX("e4", .0), Z("peel"), 112, .25); bossa(c, 0, n, 1.1, 1); four(c, 0, n, .5, .3, .2); c.out(M, -22.5, .1)
c, n = cue(A("quiz")+.05, X("q1")+.12, B, .25); bossa(c, 0, n, .9, 0); c.out(M, -26, .05); c, n = cue(X("q1")+.15, Z("quiz"), 120, .2); [c.p(note("violins_pizz", 62+(i % 4)*3, .2, .7), q, .35) for i, q in enumerate(np.arange(0, n, .5))]; c.out(M, -26, .05)
sec(A("rule")+.1, Z("rule"), -26, .9, 1); sec(A("dare")+.1, inX("f1", .7), -24.5, 1., 1)
bed(inX("f1", .72), Z("rise"), (38, 45), -29)
home(A("vai")+.15, A("how")+.1, 58, NY, -23.5, 0, EP, .2, .3, 0, 0, 1., None, .5)
bed(A("how"), A("name")+1.4, (38, 45), -30); shiverS(A("how")+.4, Z("how"), (69, 74), -31, 1.)
c, n = cue(A("name")+1.35, A("ba")+.3, 50, .7, 1.6); c.p(PI_(50, 3), 0, .6); c.p(PI_(57, 3), 0, .4); c.p(NY(69, 2), 1, .5); c.p(NY(66, 2), 2, .5); c.out(M, -26, .5)
home(A("ba")+.5, A("ring"), 54, HM, -25, 16, NY, .25, .3, -12, 0, 1., None, .55, CM)
bed(A("ring"), vv("h1")-.35, (38, 45), -32)
c, n = cue(A("mean")+.1, Z("mean")+.2, 56, .6, 1.4); gay(c, 0, n, CD, NY, .36); day_(c, 0, n, CD, .3); tr(c, 0, n, CD, .35); t_ = (inX("h2", .78)-.4-A("mean")-.1)/c.b; [c.p(HO(m, 2), t_+i*.42, .4) for i, m in enumerate((62, 66, 69))]; khuc(c, max(0, t_-2), n, VI, .35, 0, 1., 0, 16); c.out(M, -22, .3)
home(A("yes")+.1, A("smoke")+.1, 60, VI, -23, 0, NY, .3, .4, 0, .5, 1., CE, .5)
c, n = cue(A("smoke")+.2, vv("i5")-.15, 58, .5, 1.); gay(c, 0, n, CM, NY, .4); c.out(M, -26, .15); c, n = cue(X("i5")-.05, Z("smoke"), B, .3); bossa(c, 0, n, .9, 1); c.out(M, -25, .1)
sec(A("ten")+.05, Z("ten"), -22.5, 1.1, 1); home(A("send")+.1, Z("send")+.1, 66, NY, -25, 16, EP, .2, .35, 0, .6)
sec(A("next")+.05, Z("next"), -23.5, 1., 1); sec(A("end"), DUR-.05, -22.5, 1., 1, .35)
done(M)
