"""7.1: the third party. Amapiano, F minor, 112: a log drum that bends into every note, shakers, soft electric piano. The office only gets the piano; five minutes of the real thing at the end."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 112; CH = [(29, (56, 60, 63, 67)), (34, (56, 61, 65, 68)), (27, (55, 58, 61, 65)), (32, (55, 60, 63, 67))]
def log_(d, m, v=1.): n = int((d+.12)*SR); t = np.arange(n)/SR; p = np.cumsum(mf(m+7*np.exp(-t/.018)-1.*np.clip(t/d, 0, 1)**2))/SR; return np.tanh(2.6*(np.sin(2*np.pi*p)+.25*np.sin(4*np.pi*p)))*np.exp(-t/(.12+d*.5))*np.clip((d+.12-t)/.05, 0, 1)*v*.8
LG = [(0, 0, .5), (.75, 0, .3), (1.5, 12, .4), (2.25, 7, .4), (2.75, 0, .5), (3.5, 10, .3)]
def shk(c, a, e, g=1.): [c.p(hit("shaker", "down" if i % 4 in (0, 3) else "up", .7), a+i*.25, g*(.34 if i % 4 == 2 else .2), .25) for i in range(int((e-a)*4))]
def log(c, a, e, g=.8):
    for i in range(int((e-a)/4)+1):
        r = CH[i % 4][0]+12
        for q, o, d in LG:
            if a+i*4+q < e-.05: c.p(log_(d*c.b, r+o), a+i*4+q, g)
def ep(c, a, e, g=.3, soft=False):
    for i in range(int((e-a)/4)+1):
        ch = CH[i % 4][1]
        for q, d in ((0, 1.4), (1.75, 1.), (3, .9)) if not soft else ((0, 3.6),):
            if a+i*4+q < e-.1: [c.p(I.rhodes(min(d, e-a-i*4-q)*c.b, m, .8), a+i*4+q+j*.012, g/2.2, -.2+.13*j) for j, m in enumerate(ch)]
def beat(c, a, e, g=1.): [c.p(I.kick(1), q, .8*g) for q in np.arange(a, e-1e-6, 1)]; [c.p(hit("claps", "group", .7), q, .4*g) for q in np.arange(a+1, e-1e-6, 2)]; [c.p(I.snare(1), a+x+q, .16*g, -.2) for x in np.arange(0, e-a, 4) for q in (2.75, 3.5) if a+x+q < e-.05]
TP = [(0, 80, .4), (.75, 79, .4), (1.5, 75, .9), (3, 72, .4), (3.5, 75, .4), (4, 77, .4), (4.75, 75, .4), (5.5, 73, 1.4), (8, 80, .4), (8.75, 82, .4), (9.5, 84, .9), (11, 82, .4), (11.5, 80, .4), (12, 79, .4), (12.75, 75, .4), (13.5, 79, 1.4)]
def party(c, a, e, g=1., tp=.4): shk(c, a, e, g); log(c, a, e, .85*g); ep(c, a, e, .5*g); beat(c, a, e, g); seq(c, lambda m, d: note("marimba", m, d, .8), TP, .5*g, -.25, a, 16, e); tp and seq(c, lambda m, d: note("trumpet", m, d, .8, .01), TP, tp*g, .2, a, 16, e)
c = Cue(N, 0, A("still"), B, .15); party(c, 0, c.n); c.out(M, -19, .002)
g = X("a3", .52); c = Cue(N, A("invite"), g, B, .3); ep(c, 0, c.n, .5, True); shk(c, 0, c.n, .6); c.at(riser(.9, 400, 9000), c.t1-c.t0-.92, .4); c.out(M, -26, .01)
c = Cue(N, g, A("two"), B, .15); party(c, 0, c.n, 1., .45); c.out(M, -19.5, .01)
c = Cue(N, A("two"), A("third"), B, .3, .6); ep(c, 0, c.n, .5, True); shk(c, 0, c.n, .5); log(c, 4, c.n, .3); c.out(M, -26.5, .05)
c = Cue(N, A("third")+.1, A("leave"), 80, .5, 1.); ep(c, 0, c.n, .5, True); c.out(M, -28, .1)
c = Cue(N, A("leave"), A("wait"), 72, .6, 1.4); seq(c, lambda m, d: I.rhodes(d, m, .8), [(0, 75, 1), (1, 72, 1), (2, 68, 1.5), (3.5, 67, 2)], .4); [c.at(I.rhodes(2.5, m, .6), 0, .16) for m in (48, 55, 60)]; c.out(M, -28, .05)
c = Cue(N, A("wait"), A("real"), B, .35, .7); n = c.n; ep(c, 0, n, .5, True); shk(c, 0, n, .6); r_ = (X("c3", .72)-c.t0)/c.b; log(c, r_, n, .4); seq(c, lambda m, d: note("marimba", m, d, .6), TP, .3, -.2, r_, 16); c.out(M, -25.5, .02)
c = Cue(N, A("real"), A("five")+.02, B, .18); party(c, 0, c.n, 1., 0); c.at(riser(1.2, 300, 9000), max(0, c.t1-c.t0-1.2), .3); c.out(M, -21.5, .003)
c = Cue(N, A("dance"), DUR, B, .16); c.at(hit("clash", None, 1., 1.5), 0, .5); party(c, 0, c.n, 1.05, .5); c.out(M, -17.5, .05)
done(M)
