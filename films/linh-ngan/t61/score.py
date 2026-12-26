"""6.1: a friend with factory settings. Four chip voices, 138, C major with a flat seventh; everything is a square wave, a stepped triangle or noise. The music hangs when he does."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 138; CH = [(36, (60, 64, 67)), (34, (58, 62, 65)), (41, (60, 65, 69)), (43, (59, 62, 67))]
L1 = [(0, 79, .4), (.5, 76, .4), (1, 72, .4), (1.5, 76, .4), (2, 79, .4), (2.5, 84, .9), (4, 82, .4), (4.5, 77, .4), (5, 74, .4), (5.5, 77, .4), (6, 82, 1.2), (8, 81, .4), (8.5, 77, .4), (9, 72, .4), (9.5, 77, .4), (10, 81, .4), (10.5, 84, .9), (12, 83, .4), (12.5, 79, .4), (13, 86, .9), (14, 83, .4), (14.5, 79, .9)]
def chip(c, a, e, g=1., lead=.4, w=.25, dr=1., tr=0):
    n = e-a
    for i in range(int(n*4)):
        q = a+i*.25; r, ch = CH[int((q-a)//4) % 4]; c.p(pulse(.22*c.b, ch[i % 3]+12+tr, 1, .125, 0, .06, .2), q, .16*g, .35 if i % 2 else -.35)
        if i % 2 == 0: c.p(tri(.42*c.b, r+tr+(12 if i % 4 == 2 else 0), 1), q, .5*g)
        if dr: c.p(nois(.03, 1), q, .1*g*dr, .1)
    if dr:
        for q in np.arange(a, e-1e-6, 1): c.p(I.kick(1), q, .7*g*dr)
        for q in np.arange(a+1, e-1e-6, 2): c.p(nois(.14, 1, 5000), q, .4*g*dr)
    if lead: seq(c, lambda m, d: pulse(d, m+tr, 1, w, .25, .3, .55), L1, lead*g, 0, a, 16, e)
def hang(t0, t1, m=79, lv=-25):   # the note that will not end
    c = Cue(N, t0, t1, B, .05); [c.p(pulse(.11, m, 1, .5), i*.25, .4) for i in range(int(c.n*4))]; c.out(M, lv, .01)
hang(0, min(.5, V["a1"]), 79, -23); c = Cue(N, .5, A("calm"), B, .06); chip(c, 0, c.n, .9, 0, .25, .5); c.out(M, -24, .01)
c = Cue(N, A("calm"), X("a3", .36), B, .08); chip(c, 0, c.n, 1, .3, .25, .8); c.out(M, -23.5, .01)
c = Cue(N, X("a3", .36), A("def"), B, .08); chip(c, 0, c.n, 1, .45, .5, 1.); c.out(M, -21, .01)
c = Cue(N, A("def"), X("b2")+.1, 120, .1); chip(c, 0, c.n, .9, 0, .25, .5); seq(c, lambda m, d: pulse(d, m, 1, .5, .2), [(0, 72, .9), (2, 74, .9), (4, 70, .9), (6, 74, .9)], .22, 0, 0, 8); c.out(M, -25.5, .01)
c = Cue(N, X("b2")+.14, A("fake"), B, .2); [c.at(pulse(.5, m, 1, .5, 0, .3, .3), i*.12, .4) for i, m in enumerate((67, 66, 65, 64))]; c.out(M, -23, .1)
c = Cue(N, V["b3"], A("wipe"), B, .1); chip(c, 0, c.n, .8, 0, .25, .3); c.out(M, -26, .01)
c = Cue(N, A("wipe"), A("alive"), B, .1); n = c.n; [c.p(tri(.2, 36+(q//4) % 2, 1), q, .5+.4*q/n) for q in np.arange(0, n, .5)]; [c.p(pulse(.08, 72+i % 2, 1, .125), i*.25, .1+.3*i/(n*4)) for i in range(int(n*4))]; c.out(M, -24, .005)
c = Cue(N, A("alive")+.05, A("pen"), 152, .08); chip(c, 0, c.n, 1.1, .5, .25, 1., 2); c.out(M, -19.5, .01)
c = Cue(N, A("pen")+.3, A("tpose")+.2, 60, .4, 1.); L_ = c.t1-c.t0; c.at(tri(L_, 33, 1), 0, .5); [c.at(pulse(.3, m, 1, .5, .3), t, .2) for t, m in ((.4, 76), (1.2, 75), (2.0, 74)) if t < L_-.4]; c.out(M, -28, .02)
v = X("d2")+.15; hang(A("tpose")+.45, v, 72, -31); c = Cue(N, v, DUR, B, .08); chip(c, 0, c.n, 1, .45, .25, 1.); c.out(M, -21, .02)
done(M)
