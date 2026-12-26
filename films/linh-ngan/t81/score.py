"""8.1: an emergency in a small jacket. Dembow, E minor, 96: the hospital monitor keeps the eighth notes, marimba and muted trumpet; glass for the medicine shelf."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 96; CH = [(28, (55, 59, 64)), (36, (55, 60, 64)), (31, (55, 59, 62)), (35, (54, 59, 63))]
def dem(c, a, e, g=1.):
    for x in np.arange(a, e-1e-6, 2):
        for q in (0, 1):
            if x+q < e-.05: c.p(I.kick(1), x+q, .95*g)
        for q, v in ((.75, .7), (1.5, 1.)):
            if x+q < e-.05: c.p(hit("snare2", "on", .8, .2), x+q, .4*g*v, .05); c.p(hit("conga", "quinto", .7, .3), x+q, .3*g*v, .3)
        for i in range(8):
            if x+i*.25 < e-.05: c.p(hat(1), x+i*.25, .1*g*(1 if i % 2 == 0 else .5), -.25)
def bs(c, a, e, g=.8):
    for i in range(int((e-a)/4)+1):
        r = CH[i % 4][0]
        for q, d in ((0, .7), (.75, .6), (1.5, .4), (2, .7), (2.75, .6), (3.5, .4)):
            if a+i*4+q < e-.05: c.p(sub(d*c.b, r+(12 if r < 31 else 0), 1., 0, 2.4, .3), a+i*4+q, g*.6)
def mar(c, a, e, g=.4):
    for i in range(int((e-a)*4)):
        ch = CH[int(i//16) % 4][1]
        if i % 16 in (0, 3, 6, 8, 11, 14): c.p(note("marimba", ch[(i//3) % 3]+12, .4, .8), a+i*.25, g, -.3+.3*(i % 3))
TH = [(0, 76, .6), (.75, 79, .6), (1.5, 78, .4), (2, 76, 1.2), (4, 76, .6), (4.75, 79, .6), (5.5, 81, .4), (6, 79, 1.2), (8, 83, .6), (8.75, 81, .6), (9.5, 79, .4), (10, 78, 1.2), (12, 78, .6), (12.75, 75, .6), (13.5, 71, 1.8)]
def full(c, a, e, g=1., t=.35): dem(c, a, e, g); bs(c, a, e, .85*g); mar(c, a, e, .4*g); seq(c, lambda m, d: note("trumpet_mute", m, d, .8, .01), TH, t*g, .2, a, 16, e)
c = Cue(N, 0, A("doctor"), B, .2); n = c.n; bs(c, 0, n, .8); [c.p(note("violins_trem", 71+int(q) % 2, c.b, .7), q, .2) for q in np.arange(0, n, 1)]; mar(c, 0, n, .3); c.out(M, -23, .01)
c = Cue(N, A("doctor"), A("who")+.02, B, .18); full(c, 0, c.n); c.out(M, -21, .003)
c = Cue(N, A("who")+.35, A("three"), B, .3); n = c.n; bs(c, 0, n, .6); mar(c, 0, n, .3); [c.p(hit("claps", "solo", .6), q+1.5, .3, .2) for q in np.arange(0, n-1.5, 2)]; c.out(M, -26, .05)
c = Cue(N, A("three"), A("all"), B, .5, .9); n = c.n; at_ = [X("b4", k)-c.t0 for k in (.02, .32, .68)]; [c.at(note("glass", m+k, 1.6, .7), t+j*.09, .3) for t, k in zip(at_, (0, 2, 4)) for j, m in enumerate((76, 79, 83))]; [c.p(sub(.3, 40, .8), q, .35) for q in np.arange(0, n, 1)]; [c.p(hat(1), q, .1) for q in np.arange(0, n, .5)]; c.out(M, -26, .05)
c = Cue(N, A("all"), A("clash"), B, .18); full(c, 0, c.n, 1., .3); c.out(M, -21.5, .02)
h = X("c2", .8); c = Cue(N, A("clash"), h, B, .3); n = c.n; [c.p(sub(.3, 40+int(q) % 2, .8), q, .4) for q in np.arange(0, n, .5)]; mar(c, 0, n, .25); c.out(M, -26, .004)
c = Cue(N, h+.35, A("button")+.02, B, .3); [c.p(note("bassoon_stac", m, .4, .7), q, .4) for q, m in ((0, 52), (.75, 51), (1.5, 50)) if q < c.n]; c.out(M, -27, .05)
bt = A("shot")+.1; c = Cue(N, A("button"), bt, B, .2); n = c.n; [c.p(I.tom(42+int(q), 1.), q, .3+.6*q/n) for q in np.arange(0, n, .25)]; c.at(note("violins_trem", 83, c.t1-c.t0, .9), 0, .3); c.at(note("violins_trem", 84, c.t1-c.t0, .9), 0, .3); c.out(M, -22, .003)
c = Cue(N, bt+.72, A("claim"), B, .2); c.at(hit("clash", None, 1., 1.), 0, .4); c.at(note("trombone", 52, .5, .8), 0, .4); c.out(M, -23, .1)
c = Cue(N, A("claim")+.3, X("d2")+.12, 60, .5, 1.); [c.at(note("bassoon", m, d, .6, .03), t, .4) for t, m, d in ((0, 52, .5), (.6, 50, .5), (1.2, 47, 1.)) if t < c.t1-c.t0-.3]; c.out(M, -28, .1)
c = Cue(N, X("d2")+.12, DUR, B, .2); full(c, 0, c.n, 1., .4); c.out(M, -20, .05)
done(M)
