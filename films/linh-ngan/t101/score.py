"""10.1: the last morning of the year, by a man with a clean guitar. Bolero, A minor, 92, tremolo lead over a nylon guitar and bongos; when the brakes work it turns into a cha-cha-cha in A major."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 92; CH = [(45, (57, 60, 64)), (50, (57, 62, 65)), (43, (59, 62, 67)), (48, (60, 64, 67)), (41, (57, 60, 65)), (50, (57, 62, 65)), (52, (56, 59, 64)), (45, (57, 60, 64))]
TH = [(0, 76, 1.5), (1.5, 74, .5), (2, 72, 1), (3, 71, .5), (3.5, 72, .5), (4, 74, 2.5), (7, 72, .5), (7.5, 74, .5), (8, 71, 1.5), (9.5, 72, .5), (10, 74, 1), (11, 71, 1), (12, 72, 3), (16, 69, 1.5), (17.5, 72, .5), (18, 77, 1.5), (19.5, 76, .5), (20, 74, 2.5), (23, 72, .5), (23.5, 71, .5), (24, 68, 1.5), (25.5, 71, .5), (26, 76, 1), (27, 74, 1), (28, 69, 3)]
def lead(m, d):   # a clean guitar whose player shakes every long note
    x = note("electric_guitar", m, max(d, .4)+.35, .75); n = len(x); t = np.arange(n)/SR; w = np.arange(n)+(.0019*SR)*np.sin(2*np.pi*5.4*t)*np.clip((t-.12)/.2, 0, 1)*.6; return np.interp(np.clip(w, 0, n-1), np.arange(n), x)*(1-.22*np.clip(t/.3, 0, 1)*(.5+.5*np.sin(2*np.pi*5.4*t)))
def bol(c, a, e, g=1., l=.5, per=1.):
    for i in range(int((e-a)/4)+1):
        r, ch = CH[i % 8]; x = a+i*4
        for q, m in ((0, r), (1, ch[0]), (1.5, ch[1]), (2, ch[2]), (2.5, ch[1]), (3, ch[2]), (3.5, ch[0])):
            if x+q < e-.05: c.p(note("guitar_nylon", m, .7, .75), x+q, .42*g, -.25)
        for q in (0, 2.5, 3):
            if x+q < e-.05: c.p(note("jazz_bass", r if q != 2.5 else r+7 if r < 46 else r-5, .8*c.b, .75), x+q, .5*g)
        if per:
            for q, h, v in ((0, "conga", .5), (.5, "muted_conga", .35), (.75, "muted_conga", .3), (1, "high_conga", .5), (2, "conga", .5), (2.5, "muted_conga", .35), (3, "high_conga", .5), (3.5, "low_conga", .5)):
                if x+q < e-.05: c.p(hit("world_perc", h, .6), x+q, .3*v*per*g, .25)
            for q in np.arange(0, 4, .5):
                if x+q < e-.05: c.p(hit("world_perc", "maracas_fw", .5), x+q, .1*per*g, .4)
    if l: seq(c, lead, TH, l*g, .1, a, 32, e)
c = Cue(N, .5, A("ear"), B, .3, .7); bol(c, 0, c.n, 1., .5, .6); c.out(M, -25, .01)
c = Cue(N, V["a2"], A("teach"), 60, .4); [c.at(note("electric_guitar", m, .8, .9), 0, .4) for m in (57, 63)]; c.out(M, -26, .05)
c = Cue(N, A("teach"), A("who")+.02, B, .3, .7); bol(c, 0, c.n, 1., .5, 1.); c.out(M, -25.5, .01)
c = Cue(N, X("c1")+.5, A("okay"), 66, .5, 1.3); bol(c, 0, c.n, .8, 0, 0); seq(c, lambda m, d: note("cellos", m-12, d, .5, .15), [(0, 76, 2), (2, 74, 2), (4, 72, 2), (6, 71, 2)], .25, .1); c.out(M, -27, .1)
c = Cue(N, V["c3"], A("ride"), B, .35, .8); bol(c, 0, c.n, 1., .45, .6); c.out(M, -26, .05)
CC = [(45, (57, 61, 64)), (50, (57, 62, 66)), (52, (56, 59, 64)), (45, (57, 61, 64))]
def cha(c, a, e, g=1.):
    for i in range(int((e-a)/4)+1):
        r, ch = CC[i % 4]; x = a+i*4
        for q, m in ((0, r), (1.5, r+7 if r < 46 else r-5), (2, r+12 if r < 40 else r), (3, r)):
            if x+q < e-.05: c.p(note("electric_bass", m, .6*c.b, .9), x+q, .6*g)
        for q in (1, 1.5, 3, 3.5):
            if x+q < e-.05: [c.p(note("guitar_nylon", m+12, .16, .85), x+q+j*.012, .26*g, -.3) for j, m in enumerate(ch)]
        for q, h, v in ((0, "conga", .6), (1, "high_conga", .5), (2, "conga", .6), (3, "low_conga", .7), (3.5, "low_conga", .7)):
            if x+q < e-.05: c.p(hit("world_perc", h, .7), x+q, .4*v*g, .25)
        for q in np.arange(0, 4, 1):
            if x+q < e-.05: c.p(hit("cowbell", None, .6, .2), x+q, .16*g, .3); c.p(I.kick(1), x+q, .5*g)
        for q in np.arange(0, 4, .5):
            if x+q < e-.05: c.p(hit("world_perc", "maracas_bw", .6), x+q, .15*g, -.35)
TC = [(0, 76, .4), (.5, 76, .4), (1, 73, .9), (2, 76, .4), (2.5, 78, .4), (3, 76, .9), (4, 74, .4), (4.5, 74, .4), (5, 71, .9), (6, 74, .4), (6.5, 76, .4), (7, 74, .9), (8, 71, .4), (8.5, 73, .4), (9, 74, .4), (9.5, 76, .4), (10, 78, .4), (10.5, 76, .4), (11, 74, .9), (12, 73, .9), (13, 71, .4), (13.5, 69, 1.9)]
c = Cue(N, A("ride")+.6, DUR, 126, .2); n = c.n; cha(c, 0, n); seq(c, lead, TC, .5, .1, 0, 16); w = (A("wish")-c.t0)/c.b; seq(c, lambda m, d: note("accordion", m, d, .8, .01), TC, .3, -.2, np.ceil(w/4)*4, 16); seq(c, lambda m, d: note("trumpet_stac", m, d, .8), [(3, (73, 76), .2), (3.5, (73, 76), .3), (7, (71, 74), .2), (7.5, (71, 74), .3)], .25, .3, np.ceil(w/4)*4, 8); c.out(M, -20.5, .1)
done(M)
