"""5.1: a contract with a temper gets a tango. A minor, 122: accordion, marching strings, a slap of the bass. Church organ for the late lamented; twice the tango when homework bites back."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 122; CH = [(45, (57, 60, 64)), (45, (57, 60, 64)), (50, (57, 62, 65)), (52, (56, 59, 64)), (50, (57, 62, 65)), (45, (57, 60, 64)), (52, (56, 59, 62)), (45, (57, 60, 64))]
TH = [(0, 76, 1.4), (1.5, 77, .4), (2, 76, .4), (2.5, 75, .4), (3, 76, .9), (4, 72, 1.4), (5.5, 71, .4), (6, 69, 1.8), (8, 74, 1.4), (9.5, 76, .4), (10, 77, .9), (11, 74, .9), (12, 71, 1.4), (13.5, 74, .4), (14, 76, 1.8), (16, 77, 1.4), (17.5, 76, .4), (18, 74, .9), (19, 72, .9), (20, 76, 1.4), (21.5, 74, .4), (22, 72, 1.8), (24, 71, .9), (25, 74, .9), (26, 68, .9), (27, 71, .9), (28, 69, 2.6)]
def tango(c, a, e, g=1., lead="accordion", lg=.42, dbl=False):
    for i in range(int((e-a)/4)+1):
        r, ch = CH[i % 8]
        for q in (0, 1, 2, 3, 3.5):
            x = a+i*4+q
            if x < e-.05: c.p(note("contrabass_pizz" if r >= 40 else "jazz_bass", r if q != 3.5 else r-1 if r > 45 else r+1, .45*c.b, .9), x, .7*g); [c.p(note("violins_spic" if m > 59 else "violas_pizz", m, .16, .85), x, .24*g*(1.2 if q in (0, 3.5) else .8), -.25) for m in ch]; [c.p(note("upright", m, .14, .7), x, .12*g, .25) for m in ch]
        for q in ((3.5,) if not dbl else (.5, 1.5, 2.5, 3.5)):
            if a+i*4+q < e-.05: c.p(hit("snare2", "taps", .7), a+i*4+q, .3*g, .2)
    if lead: seq(c, lambda m, d: note(lead, m, d, .8, .02), TH, lg*g, .05, a, 32, e)
c = Cue(N, 0, A("idea"), B, .25, .5); tango(c, 0, c.n, .9); c.out(M, -22, .04)
g = X("a3", .42); c = Cue(N, A("idea"), A("dead"), B, .25, .5); c.at(hit("clash", "short", .8, .8), max(0, g-c.t0), .35); tango(c, 0, c.n, 1.); seq(c, lambda m, d: note("violins", m+12, d, .6, .05), TH, .2, -.2, 0, 32); c.out(M, -21, .1)
d = X("b1", .55); c = Cue(N, A("dead"), d, B, .3); [c.p(note("contrabass_pizz", m, .6, .8), q, .6) for q, m in ((0, 45), (1, 44), (2, 43), (3, 42), (4, 41), (5, 40), (6, 40)) if q < c.n-.1]; c.out(M, -26, .004)
c = Cue(N, d+.3, A("burn")+.15, 60, .8, 1.8); L_ = c.t1-c.t0; [c.at(note("organ_soft", m, L_, .6, .05), 0, .25) for m in (57, 60, 64, 69)]; [c.at(note("tubular_bells", m, 2., .6), t, .3) for t, m in ((0, 69), (1., 64)) if t < L_-.3]; c.out(M, -24, .4)
h = X("c1", .66); c = Cue(N, A("burn"), h, B, .25); tango(c, 0, c.n, .8, None); seq(c, lambda m, d: note("electric_guitar", m, d, .9), [(0, 57, .4), (.5, 60, .4), (1, 64, .4), (1.5, 69, 1.4), (4, 57, .4), (4.5, 60, .4), (5, 62, .4), (5.5, 65, 1.4)], .5, .2, 0, 8); c.out(M, -22, .01)
c = Cue(N, h+.02, A("why"), B, .4, 1.); c.at(note("violins_trem", 77, c.t1-c.t0, .9), 0, .3); c.at(note("violins_trem", 76, c.t1-c.t0, .9), 0, .3); c.at(sub(1.2, 28), 0, .7); c.out(M, -22, .05)
c = Cue(N, A("why")+.65, A("differ"), 84, .4, 1.); seq(c, lambda m, d: note("violin", m, d, .6, .08), [(0, 76, 1.8), (2, 74, .9), (3, 72, .9), (4, 71, 1.8), (6, 69, 2)], .4); [c.p(note("upright", m, 1., .5), q, .25) for q in range(0, int(c.n), 2) for m in CH[(q//2) % 8][1]]; c.out(M, -27, .1)
c = Cue(N, A("differ"), A("fault")+.02, B, .22); n = c.n; tango(c, 0, n, .7, None); seq(c, lambda m, d: note("clarinet", m, d*.8, .6), TH, .3, .1, 0, 32); c.out(M, -25, .01)
c = Cue(N, A("angry"), A("angry")+.8, B, .3); c.at(riser(.8, 200, 7000), 0, .5); c.at(note("cellos_spic", 40, .2, .9), 0, .5); c.at(note("cellos_spic", 41, .2, .9), .4, .5); c.out(M, -23, .01)
c = Cue(N, A("angry")+.8, DUR, 168, .22, .5); c.at(hit("clash", None, 1., 1.4), 0, .5); tango(c, 0, c.n, 1.1, "accordion", .5, True); seq(c, lambda m, d: note("violins", m+12, d, .8, .02), TH, .28, -.2, 0, 32); c.out(M, -19.5, .05)
done(M)
