"""Episode 17, Red herring -> out/score.wav. A detective who grew up on bolero: brushed kit that leans, walking bass, pizzicato on tiptoe, an accordion that thinks it is in a film, 100. It points at the wrong
people for ninety seconds. Then it rains, and the melody of the season comes in on a monochord (dan bau), the instrument nearest to a mother's voice, with guitar and strings."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from que import *
B = 100
CH = [(38, 57, 60, 65), (43, 58, 62, 65), (45, 55, 61, 64), (38, 57, 60, 65), (34, 58, 62, 65), (43, 58, 62, 65), (40, 58, 62, 67), (45, 55, 61, 64)]   # Dm Gm A7 Dm Bb Gm Em7b5 A7
WALK = [(38, 41, 45, 44), (43, 46, 50, 46), (45, 49, 52, 49), (38, 45, 43, 40), (34, 38, 41, 38), (43, 41, 40, 38), (40, 43, 46, 43), (45, 43, 41, 40)]
TIP = [(0, 74, .5), (.66, 77, .3), (1, 81, .5), (1.66, 80, .3), (2, 81, 1), (3.66, 82, .3), (4, 81, .5), (4.66, 77, .3), (5, 74, .5), (5.66, 73, .3), (6, 74, 1.5), (8, 76, .5), (8.66, 79, .3), (9, 82, .5), (9.66, 81, .3), (10, 79, .5), (10.66, 76, .3), (11, 73, 1), (12, 74, .5), (12.66, 77, .3), (13, 81, .5), (13.66, 86, .3), (14, 86, 1.5)]
pz = lambda m, d: note("violins_pizz", m, .22, .8)
def det(c, a, e, g=1., tip=1, acc=1, kit=1, tp=0):   # the detective
    for i, x in enumerate(np.arange(a, e-.05, 4)):
        k, w = CH[i % 8], WALK[i % 8]
        for j, m in enumerate(w): x+j < e-.05 and c.p(note("contrabass_pizz", m+tp, .45, .85), x+j, .55*g)
        for q in (1, 3) if kit else (1.66, 3.66): x+q < e-.05 and [c.p(NY(m+tp, .2), x+q+.01*j, .2*g, -.2) for j, m in enumerate(k[1:])]
        if acc and x+2 < e: [c.p(ACC(m+tp, min(1.4, (e-x-2)*c.b)), x+2, .1*g, .25) for m in k[2:]]
    kit and swing(c, a, e, .9*g); tip and seq(c, pz, TIP, .36*g, .1, a, 16, e, .05)
def sec(a, b, lv=-23, g=1., tip=1, acc=1, kit=1, tp=0, wet=.25): c, n = cue(a, b, B, wet, .6); n > .4 and det(c, 0, n, g, tip, acc, kit, tp); c.out(M, lv, .06)
def que_(a, b, ld, lv=-22, tp=0, q0=0., bpm=56, st=.35, **k): home(a, b, bpm, ld, lv, q0, NY, st, .4, tp, 0, 1., k.pop("sec", None), .55, k.pop("ch", CD), .32)
for i, q in enumerate(("a1", "a2", "a3")): c, n = cue(V[q], V[q]+1.1, B, .3, .6); [c.p(pz(m+i, .2), 0, .6) for m in (62, 65, 69)]; c.p(I.timp(38+i), 0, .7); c.out(M, -20, .05)
c, n = cue(A("who0")+.1, Z("who0")+.2, B, .4, 1.); [c.p(ACC(m, 1.6), 0, .22) for m in (62, 65, 68, 71)]; [c.p(pz(m, .2), 2+i*.5, .4) for i, m in enumerate((74, 73, 71))]; c.out(M, -23, .1)
c, n = cue(A("title")+.12, A("post")-.06, B, .3, .9); det(c, 0, n, 1.1, 1, 1); [c.p(I.brass(.3, k, 1, 3200), q, .3) for q, k in ((0, (62, 65, 69)), (1.66, (61, 64, 67)), (4, (58, 62, 65)))]; c.out(M, -21, .06)
c, n = cue(A("post")+.15, Z("post")-.05, 66, .4, .8); gay(c, 0, n, CM, NY, .4); day_(c, 0, n, CM, .18); c.out(M, -26, .15)
sec(A("case")+.02, A("fish")-.1, -23, 1.1, 1, 1)
c, n = cue(A("fish")+.2, Z("ten")+.1, 88, .35, .8); gay(c, 0, n, CD, NY, .38); c.p(BAU(74, 1.2), max(0, (X("b3")-A("fish")-.1)/c.b), .35); c.out(M, -26, .15)
sec(A("w1")+.05, A("w2")-.02, -24, 1., 1, 1); sec(A("w2"), A("w3")-.02, -24, 1., 1, 1, 1, 2); sec(A("w3"), inX("c6", .5), -24, 1., 1, 1, 1, 4)
c, n = cue(inX("c6", .5)+.3, A("empty")+.2, B, .4, 1.); [c.p(ACC(m, .9), q, .25) for q, m in ((0, 69), (.66, 68), (1.33, 67))]; c.out(M, -25, .2)
c, n = cue(A("empty")+.6, Z("empty")-.1, 54, .6, 1.4); [c.p(PI_(m, 2), q, .5) for q, m in ((0, 69), (1, 66), (2, 64), (3, 62))]; c.p(PI_(43, 3), 0, .35); c.out(M, -26, .3)
c, n = cue(A("quiz")+.05, X("q1")+.12, B, .25); det(c, 0, n, .9, 0); c.out(M, -26, .05); c, n = cue(X("q1")+.15, Z("quiz"), 120, .2); [c.p(pz(62+(i % 4)*3, .2), q, .35) for i, q in enumerate(np.arange(0, n, .5))]; c.out(M, -26, .05)
sec(A("trap")+.1, inX("q2", .6), -25, 1., 1, 0); hitall(inX("q2", .62), (50, 56, 62, 68), .8)
shiverS(A("again")+.1, Z("again")-.65, (69, 74, 77), -28, 1.6); c, n = cue(Z("again")-.62, A("rain")+.4, 56, .6, 1.4); c.p(BAU(81, 1.4), 0, .5); c.p(NY(50, 2), 0, .4); c.out(M, -24, .3)
home(A("rain")+.3, Z("head")+.05, 62, NY, -26, 0, NY, .12, .3, -12, 0, 1., None, .45, CD, .3)
c, n = cue(A("stop")+.35, A("moms")-.05, B, .25); [c.p(pz(m, .2), q, .45) for q, m in ((0, 74), (.66, 77), (1, 80), (1.66, 81))]; c.out(M, -24, .1)
c, n = cue(A("moms")+.02, Z("lie"), 132, .25); det(c, 0, n, 1.1, 1, 1); c.out(M, -23.5, .05); hitall(inX("d9", .5), (50, 57, 62, 65), .95); c, n = cue(A("herring")+.05, inX("d9", .48), B, .3); rise(c, 0, n, .4); c.out(M, -26, .05)
bed(inX("d9", .5)+1, A("who")+.4, (38, 45), -32)
c, n = cue(A("who")+.35, X("e2")-.1, 52, .6, 1.2); gay(c, 0, n, CM, NY, .34, 1.); day_(c, 0, n, CM, .16); c.out(M, -28, .25)
que_(A("wall")+.15, Z("wall")+.2, BAU, -20.5, 0, 0., 60, .45, sec=CE)
bed(A("swept"), Z("swept"), (35, 42), -27); c, n = cue(A("swept")+.3, Z("swept")+.3, 50, .6, 1.4); day_(c, 0, n, [(47, 59, 62, 66), (43, 58, 62, 67)], .4, 4, .6, .5); c.p(BAU(78, 2), .5, .4); c.p(BAU(74, 2.4), 3, .4); c.out(M, -24, .25)
que_(A("found")+.2, Z("found")+.1, SAO, -24, 0, 8., 60, .25)
que_(A("smell")+.3, A("eat")+.1, BAU, -25.5, 0, 4., 50, .2, ch=CM)
c, n = cue(A("eat")+.3, V["e6"]-.1, 54, .6, 1.); gay(c, 0, n, CD, NY, .36, 1.); c.out(M, -27, .3)
que_(V["e6"]-.1, Z("teeth"), VI, -23, 0, 0., 58, .45, sec=CE); que_(A("hug")+.05, Z("hug")+.1, BAU, -19.5, 0, 16., 58, .5, sec=VI)
que_(A("a90")+.05, Z("a90"), NY, -26.5, -12, 0., 56, .18); que_(A("a91")+.1, Z("a91")+.2, BAU, -23, 0, 0., 54, .45, sec=CE)
c, n = cue(A("dawn")+.1, Z("dawn")+.05, B, .35, .9); det(c, 0, n, 1., 0, 0); [c.p(f(m, d*c.b), q*.5, g, p) for f, g, p in ((ACC, .3, .2), (VI, .2, -.2)) for q, m, d in [(x*1., y, z*.5) for x, y, z in QUE] if q*.5 < n-.3]; c.out(M, -21.5, .15)
home(A("write")+.1, Z("write")+.1, 64, NY, -25, 0, NY, .2, .35, 0, .4)
sec(A("next")+.05, Z("next"), -23.5, 1., 1); sec(A("end"), DUR-.05, -22.5, 1., 1, 1, 1, 0, .35)
done(M)
