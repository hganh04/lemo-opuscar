"""4.1: a shop that is having a good day. Disco funk, F minor, 116: finger bass in octaves, a chopping guitar, a sax that asks and a trumpet that answers. The record stops when the shipper reads the second half."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 116; CH = [(29, (56, 60, 63)), (34, (58, 61, 65)), (27, (55, 58, 63)), (32, (56, 60, 63))]   # Fm Bbm Eb Ab
def kit(c, a, e, g=1., clap=.55):
    for q in np.arange(a, e-1e-6, 1): c.p(I.kick(1), q, .9*g); c.p(hat(1, True), q+.5, .2*g, .2); c.p(hit("shaker", "down", .6), q+.25, .16*g, -.3); c.p(hit("shaker", "up", .5), q+.75, .13*g, -.3)
    for q in np.arange(a+1, e-1e-6, 2): c.p(I.clap(1), q, clap*g)
def bassl(c, a, e, g=.75):
    P = [(0, 0), (.5, 12), (.75, 12), (1.5, 0), (2, 12), (2.5, 0), (2.75, 10), (3, 12), (3.5, 7)]
    for i in range(int((e-a)/4)+1):
        r = CH[i % 4][0]+0
        for q, o in P:
            if a+i*4+q < e-.05: c.p(note("electric_bass", r+o if r+o >= 28 else r+o+12, .3*c.b*1.6, .9), a+i*4+q, g)
def gtr(c, a, e, g=.2):
    for i in range(int((e-a)*4)):
        q = a+i*.25; ch = CH[int((q-a)//4) % 4][1]
        if i % 16 in (2, 3, 6, 10, 11, 14): [c.p(note("electric_guitar", m+12, .09, .8), q+j*.008, g*(1. if i % 4 == 2 else .6), .35) for j, m in enumerate(ch)]
HOOK = [(0, 72, .4), (.5, 75, .4), (1, 77, .9), (2.5, 75, .4), (3, 72, .8), (4.5, 70, .4), (5, 72, .4), (5.5, 75, .4), (6, 72, 1.2)]
ANS = [(0, (68, 72), .3), (.75, (68, 72), .3), (1.5, (70, 73), .5), (4, (67, 70), .3), (4.75, (67, 70), .3), (5.5, (68, 72), .6)]
def full(c, a, e, g=1., hook=.45, ans=.22): kit(c, a, e, g); bassl(c, a, e, .75*g); gtr(c, a, e, .2*g); seq(c, lambda m, d: note("alto_sax", m-12, d, .8), HOOK, hook*g, -.2, a, 8, e); seq(c, lambda m, d: note("trumpet_stac", m, d, .8), ANS, ans*g, .3, a+8, 16, e)
c = Cue(N, 0, A("sign"), B, .16); n = c.n; c.at(hit("clash", None, .8, 1.2), 0, .35); full(c, 0, n); c.out(M, -20, .03)
st_ = X("a3", .42); c = Cue(N, A("sign"), st_, B, .2); n = c.n; [c.p(hit("shaker", "down" if i % 2 == 0 else "up", .6), i*.5, .3) for i in range(int(n*2))]; seq(c, lambda m, d: note("electric_bass", m, d, .8), [(0, 41, .4), (1, 41, .4), (2, 44, .4), (3, 46, .4)], .6, 0, 0, 4); c.at(riser(1.1, 400, 9000), c.t1-c.t0-1.12, .35); c.out(M, -24, .02)
c = Cue(N, st_, A("nope"), B, .2); full(c, 0, c.n, 1., .5, .3); c.at(note("violins", 84, 1.6, .7), 0, .2); c.out(M, -20, .02)
c = Cue(N, A("nope"), A("sly"), 108, .18); n = c.n   # he explains: bass, fingers, a vibraphone
[c.p(I.kick(1), q, .5) for q in np.arange(0, n, 2)]; [c.p(hit("claps", "solo", .6), q, .35, .2) for q in np.arange(1, n, 2)]; bassl(c, 0, n, .6); [c.p(note("vibraphone", m+12, 1.2, .6), i*2+j*.25, .24, -.2) for i in range(int(n/2)) for j, m in enumerate(CH[(i//2) % 4][1]) if i*2+j*.25 < n-.2]; c.out(M, -25, .05)
c = Cue(N, A("sly"), A("gotcha")+.02, B, .18); full(c, 0, c.n, .9, .5, .25); c.out(M, -21, .002)
c = Cue(N, A("gotcha")+.55, A("offer"), 58, .5, 1.); [c.p(note("electric_bass", m, 1.4, .7), q, .7) for q, m in ((0, 41), (1.5, 40), (3, 39), (4.5, 36)) if q < c.n-.3]; c.out(M, -28, .1)
c = Cue(N, A("offer"), V["c4"]+.1, B, .2); n = c.n; [c.p(I.tom(45 if int(q*4) % 2 else 41, 1.), q, .2+.4*q/n) for q in np.arange(0, n, .25)]; c.at(note("violins_trem", 80, c.t1-c.t0, .7), 0, .25); c.out(M, -24, .01)
c = Cue(N, V["c4"]+.1, A("again"), B, .2); c.at(hit("clash", None, .9, 1.4), 0, .4); full(c, 0, c.n); c.out(M, -20, .02)
f = X("d2")+.1; c = Cue(N, A("again"), V["d2"]-.05, 100, .2); n = c.n; seq(c, lambda m, d: note("clarinet", m, d, .6), [(0, 65, .8), (1, 68, .8), (2, 70, 1.6), (4, 68, .8), (5, 65, .8), (6, 63, 1.6)], .35, -.1, 0, 8); [c.p(note("electric_bass", 41 if q % 4 < 2 else 36, .5, .7), q, .45) for q in np.arange(0, n, 2)]; [c.p(hit("woodblock", "a", .5), q+1, .25, .3) for q in np.arange(0, n-1, 2)]; c.out(M, -26, .02)
c = Cue(N, V["d2"]-.05, f, B, .2); c.at(note("violins_trem", 85, c.t1-c.t0, .8), 0, .35); c.at(riser(max(.5, c.t1-c.t0), 300, 9000), 0, .4); c.out(M, -24, .005)
c = Cue(N, f+.02, DUR, B, .2); c.at(hit("clash", None, 1., 1.5), .7, .5); full(c, .7/c.b, c.n, 1., 0, .3); [c.at(note("xylophone", 77+(0, 2, 4, 5, 7, 9)[i], .3, .7), i*.11, .3) for i in range(6)]; c.out(M, -20, .05)
done(M)
