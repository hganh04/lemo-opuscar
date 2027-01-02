"""Episode 19, Survival clause -> out/score.wav. An alley on a lazy afternoon: lo-fi, 82, dusty keys, a kit that drags its slippers, a bamboo flute on the corner. "Survival" is a bamboo drum game at 120 with a
woodblock that counts. Seven doors: one more instrument each. And when the paper is turned over, the flute has the melody of the season; at the long table everybody has it."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from que import *
B = 82
CH = [(43, 59, 62, 66, 69), (42, 57, 61, 64, 69), (40, 55, 59, 62, 66), (45, 55, 61, 64, 71)]      # Gmaj9 F#m7 Em9 A13
FL = [(0, 78, 1), (1, 81, .5), (1.5, 83, 1.5), (3.5, 81, .5), (4, 78, 1), (5, 76, .5), (5.5, 74, 2), (8, 71, .5), (8.5, 74, .5), (9, 76, 1.5), (10.5, 78, .5), (11, 81, 1), (12, 76, 1.5), (13.5, 78, .5), (14, 74, 1.5)]
def lofi(c, a, e, g=1., fl=1, kit=1, keys=1, tp=0):
    for i, x in enumerate(np.arange(a, e-.05, 4)):
        k = CH[i % 4]
        if keys: [c.p(EP(m+tp, 2.2), x+.03*j, .19*g, -.2+.1*j) for j, m in enumerate(k[1:])]; x+2.5 < e and [c.p(EP(m+tp, .8), x+2.5+.02*j, .12*g, .15) for j, m in enumerate(k[2:])]
        for q, m, d in ((0, 0, 1.6), (2.5, 0, .5), (3, 7, .8)): x+q < e-.05 and c.p(note("jazz_bass", k[0]-(0 if k[0] < 44 else 12)+m+tp, d*c.b, .8), x+q, .5*g)
        if kit:
            for q, v in ((0, .9), (1.75, .5), (2.5, .8)): x+q < e and c.p(kck(.8), x+q, .6*v*g)
            for q in (1, 3): x+q+.05 < e and (c.p(snr(.6), x+q+.05, .38*g), c.p(I.brush(1, .15), x+q+.05, .2*g))
            for q in np.arange(0, 4, .5): x+q < e and c.p(hat(1), x+q+(.1 if q % 1 else 0), .1*g, .25)
    fl and seq(c, SAO, [(q, m+tp, d) for q, m, d in FL], .36*g*fl, .2, a, 16, e, .1)
def sec(a, b, lv=-24, g=1., wet=.35, **k): c, n = cue(a, b, B, wet, .7); n > .4 and lofi(c, 0, n, g, **k); c.out(M, lv, .08)
def tre(c, a, e, g=1., fast=0):   # bamboo drums, a game
    for x in np.arange(a, e-.01, 4):
        for q, m in ((0, 55), (.75, 55), (1.5, 62), (2, 55), (2.75, 62), (3, 67), (3.5, 67)): x+q < e and c.p(I.wood(m, 1.), x+q, .55*g, -.2)
        for q in (0, 2): x+q < e and c.p(bigdrum(int(q > 0)), x+q, .5*g)
        for q in np.arange(0, 4, .5 if not fast else .25): x+q < e and c.p(I.wood(96, .5), x+q, .22*g, .3)
bed(0, A("com")+.3, (40, 47), -31); c, n = cue(A("hook")+.2, Z("com")+.1, 62, .6, 1.2); gay(c, 0, n, CM, EP, .3, 1.); c.p(SAO(78, 1.6), max(0, (X("a1")-A("hook")-.2)/c.b), .35); c.p(SAO(74, 2), max(0, (X("a2")-A("hook")-.2)/c.b), .35); c.out(M, -25.5, .25)
c, n = cue(A("title")+.12, A("day")-.06, B, .35, .9); lofi(c, 0, n, 1.1); [c.p(I.brass(.5, k, 1, 2800), q, .24) for q, k in ((0, (62, 66, 69)), (2.5, (61, 64, 69)))]; c.out(M, -21, .06)
sec(A("day")+.1, Z("cal"), -25, fl=.7); c, n = cue(A("if")+.1, Z("if")+.1, 54, .6, 1.2); gay(c, 0, n, CM, EP, .32, 1.); day_(c, 0, n, CM, .16); c.out(M, -27, .25)
c, n = cue(A("idea")+.1, Z("idea"), 120, .3); tre(c, max(0, (inX("b5", .5)-A("idea")-.1)/c.b), n, 1.); rise(c, 0, n, .25); c.out(M, -23.5, .05)
c, n = cue(A("rules")+.05, Z("three"), 120, .3); tre(c, 0, n, .9); seq(c, TR, [(0, 62, 1), (1.5, 65, .5), (2, 67, 1), (3.5, 65, .5), (4, 62, 1.5), (6, 60, .5), (6.5, 62, 1)], .35, .15, 0, 8, n); c.out(M, -24, .08)
c, n = cue(A("shade")+.05, A("catch")+.02, 120, .35, .4); [c.p(I.wood(55 if i % 2 else 50, .8), q, .2+.4*q/n, -.2) for i, q in enumerate(np.arange(0, n-.1, .5))]; rise(c, n*.4, n, .35); c.out(M, -25, .03); shiverS(A("shade")+.2, A("catch"), (62, 63, 69), -29, 1.6); hitall(A("catch")+.05, (50, 56, 62), .7)
c, n = cue(A("tu")+.15, Z("tue")-.1, 120, .25); [c.p(note("violins_pizz", (67, 71, 74, 71, 66, 69, 74, 69)[i % 8], .2, .7), q, .35) for i, q in enumerate(np.arange(0, n-.1, .5))]; [c.p(note("contrabass_pizz", (43, 42)[int(q//4) % 2], .4, .8), q, .5) for q in np.arange(0, n-.1, 2)]; c.out(M, -26.5, .05)
c, n = cue(A("doors")+.05, Z("doors")+.1, 120, .3, .9); t0 = [max(0, (V[q]-.3-A("doors")-.05)/c.b) for q in ("c6", "c7", "c8", "c9", "c10", "c11")]; GD = [(43, 59, 62, 67), (38, 57, 62, 66), (40, 59, 64, 67), (45, 57, 61, 64)]
tre(c, t0[0], n, .55); bassl(c, t0[0], n, [x[0] for x in GD], (0, 1.5, 2.5), None, 4, .5, (0, 0, 7)); arps(c, t0[1], n, GD, NY, .5, 4, .3); arps(c, t0[2], n, GD, TR, .25, 4, .22, up=12); four(c, t0[3], n, .5, .3, .2); pads(c, t0[4], n, [x[1:] for x in GD], 4, .22); seq(c, SAO, [(q*1., m, d) for q, m, d in QUE], .42, .15, t0[1], 32, n); [c.p(I.brass(.25, [m+12 for m in GD[int((q-t0[0])//4) % 4][1:]], 1, 3600), q, .35) for q in t0]; c.out(M, -21, .05)
c, n = cue(A("why")+.1, Z("why")+.1, 60, .5, 1.); gay(c, 0, n, CM, NY, .36); c.out(M, -26.5, .2)
home(A("p1")+.1, Z("p1"), 62, SAO, -24.5, 0, NY, .2, .3, 0, 0, 1., None, .5, CD, .32); home(A("p2")+.1, Z("p2")+.1, 62, SAO, -22.5, 16, NY, .35, .4, 0, .3, 1., CE, .5)
c, n = cue(A("quiz")+.05, X("q1")+.12, B, .25); lofi(c, 0, n, .9, 0); c.out(M, -26, .05); c, n = cue(X("q1")+.15, Z("quiz"), 120, .2); [c.p(note("violins_pizz", 62+(i % 4)*3, .2, .7), q, .35) for i, q in enumerate(np.arange(0, n, .5))]; c.out(M, -26, .05)
sec(A("rule")+.1, Z("rule"), -26, fl=.6); bed(A("heard")+.1, A("gone")+.6, (38, 45), -32)
c, n = cue(A("gone")+.5, Z("said"), 50, .6, 1.4); gay(c, 0, n, CM, EP, .3, 1.); day_(c, 0, n, CM, .22); c.p(SAO(78, 1.8), max(0, (X("e3")-A("gone"))/c.b), .4); c.p(SAO(74, 2.2), max(0, (X("e3")-A("gone"))/c.b+1.6), .35); c.out(M, -25, .3)
home(A("alive")+.1, A("back")+.2, 58, CE, -24, 0, EP, .3, .4, -12, 0, 1., None, .5, CD, .3)
home(X("f1")+.3, Z("back")+.3, 58, SAO, -20.5, 0, NY, .45, .45, 0, 0, 1., CE, .6)
c, n = cue(A("cook")+.1, Z("cook"), 132, .25); tre(c, 0, n, .7); [c.p(note("violins_pizz", (67, 69, 71, 74)[i % 4]+(i//4 % 3), .2, .8), q, .4) for i, q in enumerate(np.arange(0, n-.1, .5))]; c.out(M, -24, .05)
c, n = cue(A("taste")+.2, V["g1"]-.3, B, .3); lofi(c, 0, n, .8, 0, 0); c.out(M, -27, .05)
home(V["g2"]-.1, Z("kid"), 60, EP, -26, 0, NY, .15, .3, -12, 0, 1., None, .45, CD, .3); home(A("deal")+.1, A("gio")+.1, 60, SAO, -22, 0, NY, .4, .4, 0, 0, 1., CE, .5)
c, n = cue(A("gio")+.05, Z("gio")+.3, 92, .4, 1.4); gay(c, 0, n, CD, NY, .36); day_(c, 0, n, CD, .32); tr(c, 0, n, CD, .5); chai(c, 0, n, .9); khuc(c, 0, n, SAO, .42, 0, 1., 16, 32, .2); khuc(c, 0, n, VI, .36, 0, 1., 16, 32, -.2); arps(c, 0, n, [x[1:] for x in CD], TR, .25, 4, .16, up=12); c.out(M, -19.5, .15)
home(A("write")+.1, Z("write")+.1, 66, NY, -25, 0, NY, .2, .35, 0, .4)
sec(A("next")+.05, Z("next"), -23.5); sec(A("end"), DUR-.05, -22.5, 1., .4)
done(M)
