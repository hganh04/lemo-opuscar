"""9.1: an inspection with four strings. Hot-club swing, G minor, 208: two guitars that pump, a walking bass, a violin with opinions; bowed vibraphone when Yên floats in. It all stops for the hole."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 208; CH = [(43, (58, 62, 67, 69)), (43, (58, 62, 67, 69)), (48, (60, 63, 67, 69)), (43, (58, 62, 67, 69)), (45, (60, 63, 67, 69)), (50, (60, 66, 69, 72)), (43, (58, 62, 67, 69)), (50, (60, 66, 69, 72))]; SW = .17
def pump(c, a, e, g=1.):
    for i in range(int(e-a)):
        q = a+i; ch = CH[(i//4) % 8][1]; sh = i % 2; [c.p(pl("acoustic_guitar", m, .13 if sh else .24, .8), q+j*.012, g*(.3 if sh else .17), .3 if sh else -.2) for j, m in enumerate(ch)]
def walk(c, a, e, g=.7):
    for i in range(int(e-a)): r = CH[(i//4) % 8][0]; nx = CH[((i//4)+1) % 8][0]; m = (r, r+3 if r in (43, 48, 45) else r+4, r+7, nx+(1 if i % 8 < 4 else -1))[i % 4]; c.p(note("jazz_bass", m-(12 if m > 50 else 0), .9*c.b, .85), a+i, g)
TH = [(0, 74, .5), (.5, 73, .5), (1, 74, .5), (1.5, 79, 1.4), (3, 78, .5), (3.5, 79, .5), (4, 82, .9), (5, 81, .5), (5.5, 79, .9), (7, 74, .9), (8, 75, .5), (8.5, 74, .5), (9, 75, .5), (9.5, 79, 1.4), (11, 77, .5), (11.5, 75, .5), (12, 74, 2.4), (15, 72, .5), (15.5, 74, .5), (16, 75, .9), (17, 72, .5), (17.5, 69, .9), (19, 72, .9), (20, 74, .5), (20.5, 78, .5), (21, 81, .5), (21.5, 84, 1.4), (23, 81, .9), (24, 82, .5), (24.5, 81, .5), (25, 79, .5), (25.5, 74, 1.4), (27, 70, .9), (28, 69, .5), (28.5, 72, .5), (29, 78, .9), (30, 74, 1.4)]
def swing(c, a, e, g=1., who="violin", l=.42): pump(c, a, e, g); walk(c, a, e, .7*g); who and seq(c, lambda m, d: note(who, m, d, .85, .01), TH, l*g, .05, a, 32, e, SW)
c = Cue(N, 0, A("yen"), B, .16); swing(c, 0, c.n); c.out(M, -21, .02)
c = Cue(N, A("yen"), A("wear"), 104, .6, 1.4); L_ = c.t1-c.t0; [c.at(note("vibraphone_bowed", m, L_, .6, .3), .1*i, .22) for i, m in enumerate((62, 67, 70, 74))]; [c.p(note("jazz_bass", m, .8, .7), q, .4) for q, m in ((2, 43), (4, 38), (6, 43)) if q < c.n-.3]; c.out(M, -27, .1)
c = Cue(N, A("wear"), A("wall"), B, .18); swing(c, 0, c.n, .8, "clarinet", .4); c.out(M, -24.5, .02)
c = Cue(N, A("wall"), A("hole")+.03, B, .16); n = c.n; pump(c, 0, n, .8); walk(c, 0, n, .7); seq(c, lambda m, d: note("violins_pizz", m, d, .8), TH, .45, .1, 0, 32, None, SW); c.out(M, -24, .003)
v = V["c5"]; c = Cue(N, v, A("khoa")+.2, 60, .5, 1.); [c.at(note("violin", m, 1.2, .9, .01), 0, .3) for m in (73, 74)]; c.at(note("cellos_spic", 38, .3, .9), 0, .6); c.out(M, -25, .2)
c = Cue(N, V["c6"], A("door"), 90, .3); [c.p(note("clarinet", m, .5, .5), q, .4) for q, m in ((0, 62), (1, 61), (2, 60), (3, 58)) if q < c.n-.2]; c.out(M, -29, .05)
c = Cue(N, A("door"), A("ghost"), B, .16); swing(c, 0, c.n, .9, None); c.out(M, -24, .03)
c = Cue(N, A("ghost"), A("again"), 104, .5, 1.); L_ = c.t1-c.t0; [c.at(note("vibraphone_bowed", m, L_, .6, .2), 0, .2) for m in (62, 67, 70)]; walk(c, 0, c.n, .5); c.at(riser(.9, 300, 7000), L_-.9, .25); c.out(M, -26, .01)
hitT = A("again")+.62; c = Cue(N, A("again"), hitT, B, .16); swing(c, 0, c.n, 1.1); c.out(M, -20, .003)
c = Cue(N, hitT+.55, DUR, B, .25); [c.at(note("violin", m, .5, .8), t, .4) for t, m in ((0, 79), (.17, 74), (.34, 70))]; [c.at(pl("acoustic_guitar", m, .5, .9), .55, .3) for m in (55, 58, 62, 67, 69)]; c.at(note("jazz_bass", 31+12, .6, .9), .55, .6); c.out(M, -23, .1)
done(M)
