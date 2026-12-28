"""Episode 4: dembow at 96, D minor, written for this film. The tune is a question of four bars. In the kingdom of empty promises nobody answers it; wherever something is given back, a second instrument does. The class has clarinet and pizzicato, the king brass in three, the castle a harpsichord; three worlds get one bar each, a tone higher every time. Back home there is no music at all, until thầy has said yes."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 96; b = 60/B; U = lambda i, v=.8, a=0., tr=0: (lambda m, d: note(i, m+tr, d+.04, v, a))
CH = [(38, (57, 62, 65)), (34, (58, 62, 65)), (41, (57, 60, 65)), (36, (55, 60, 64))]; MJ = [(38, (57, 62, 66)), (43, (59, 62, 67)), (45, (57, 61, 64)), (38, (57, 62, 66))]
Q_ = [(0, 74, .4), (.75, 77, .4), (1.5, 81, .7), (2.5, 80, .3), (2.75, 81, .5), (3.5, 77, .4), (4, 79, .4), (4.75, 76, .4), (5.5, 77, .7), (6.5, 74, .8)]          # the question
A_ = [(8, 69, .4), (8.75, 74, .4), (9.5, 77, .7), (10.5, 76, .3), (10.75, 77, .5), (11.5, 74, .4), (12, 76, .4), (12.75, 73, .4), (13.5, 74, 1.4)]                    # the answer
up = lambda ns: [(q, {65: 66, 77: 78, 80: 81, 72: 73, 76: 76}.get(m, m), d) for q, m, d in ns]   # the same in major
def dem(c, a, e, g=1., kick=1., sn=1., bass=1., ch=CH, sh=1.):   # boom-ch-boom-chick
    for x in np.arange(a, e-.01, 4.):
        r = ch[int((x-a)//4) % 4][0]
        for q in range(4): kick and x+q < e and c.p(I.kick(1), x+q, .82*g*kick)
        for q in (.75, 1.5, 2.75, 3.5): sn and x+q < e and (c.p(I.snare(.9), x+q, .34*g*sn, .06), c.p(I.wood(72), x+q, .22*g*sn, -.2))
        for q in np.arange(0, 4, .5): sh and x+q < e and c.p(I.brush(1, .06), x+q, (.24 if q % 1 else .13)*g*sh, .3)
        for q, m, d in ((0, 0, .65), (.75, 0, .5), (1.5, 7, .4), (2, 0, .6), (2.75, 0, .5), (3.5, 5, .4)): bass and x+q < e-.05 and c.p(sub(d*c.b, r+m, .9, drive=2.4, tau=.4), x+q, .55*g*bass)
def pluckc(c, a, e, g=.3, ch=CH, ins=("violas_pizz", "violins_pizz")):
    for i in range(int(np.ceil((e-a)/4))):
        ms = ch[i % 4][1]
        for j, q in enumerate((.5, 1.25, 2.5, 3.25)): a+i*4+q < e-.05 and [c.p(PZ(m+(12 if j % 2 else 0)), a+i*4+q, g*.7, -.3+.2*k) for k, m in enumerate(ms[:2] if j % 2 else ms[1:])]
PZ = lambda m, v=.75: pl("harp", m, .35, v)*.9
def pad(c, a, e, g=.16, ch=CH, ins="violas"):
    for i in range(int(np.ceil((e-a)/4))): a+i*4 < e-.3 and [c.p(note(ins, m, min(4, e-a-i*4)*c.b, .5, .25), a+i*4, g, -.25+.25*j) for j, m in enumerate(ch[i % 4][1])]
def tune(c, a, e, lead="clarinet", ans="marimba", g=.5, tr=0, maj=False): seq(c, U(lead, .8, .01, tr), up(Q_) if maj else Q_, g, .06, a, 16, e); ans and seq(c, U(ans, .85, 0, tr), up(A_) if maj else A_, g, -.12, a, 16, e)
# 1 · class: she slams the desk
c = Cue(N, .17, A("sip")+.05, B, .16); n = c.n; [c.p(note("cellos_spic", 38, .3, 1), 0, .7), c.p(note("violins_spic", 74, .25, 1), 0, .4), c.p(I.timp(38, 1), 0, .5)]; dem(c, 0, n, .8, bass=.9); tune(c, 0, n, "clarinet", None, .5); c.out(M, -24, .02)
c = Cue(N, A("sip")+.3, A("gasp"), B, .16); n = c.n; dem(c, 0, n, .5, kick=.5, bass=.8); pluckc(c, 0, n, .26); tune(c, 0, n, "bassoon", None, .4, -12); c.out(M, -27.5, .003)
c = Cue(N, A("sue")+.1, A("write"), B, .16); n = c.n; dem(c, 0, n, .65, kick=.8); pluckc(c, 0, n, .28); [c.p(note("violins_spic", m, .12, .8), q*.5, .22, -.15) for q in range(int(n*2)) for m in (CH[int(q//8) % 4][1][q % 3]+12,)]; c.out(M, -25.5, .05)
c = Cue(N, A("write")+.05, A("guess")+.1, B, .2); n = c.n; [c.p(note("contrabass", CH[int(q//4) % 4][0], .5, .8), q, .5) for q in np.arange(0, n, 2)]; pluckc(c, 0, n, .3); tune(c, 0, n, "clarinet", None, .4, -12); c.out(M, -28, .1)
gs = X("a6", .56); c = Cue(N, A("guess")+.15, gs, B, .25, .5); n = c.n; [c.p(PZ(m), q, .5, .1) for q, m in ((0, 74), (.5, 77), (1, 81), (2, 80), (2.5, 81)) if q < n-.1]; [c.p(I.wood(76), q, .16, .3) for q in np.arange(0, n, 1)]; c.out(M, -29.5, .05)
# title
ti = A("title")+.28; c = Cue(N, ti, Z("title"), B, .2, .5); n = c.n; dem(c, 0, n, 1.05); pluckc(c, 0, n, .3); pad(c, 0, n, .14); tune(c, 0, n, "clarinet", "marimba", .5); seq(c, U("trumpet", .7), Q_, .24, .2, 0, 16, n); c.at(hit("clash", None, .85, 1.8), 0, .4); c.out(M, -20.5, .003)
# 2 · the circle opens
c = Cue(N, A("circle")+.1, A("open")+.05, B, .2); n = c.n; pluckc(c, 0, n, .28); [c.p(note("contrabass", 38, .5, .7), q, .4) for q in np.arange(0, n, 1.5)]; c.at(riser(1.7, 300, 5200), c.t1-c.t0-1.72, .3); c.out(M, -27.5, .02)
c = Cue(N, A("open")+.05, A("pWide")-.02, 120, .4, 1.4); n = c.n; [c.p(note("harp", 50+(0, 3, 7, 10, 14, 17, 21, 24, 26, 29)[i % 10], 1.4, .8), i*.25, .4, -.3+.06*(i % 10)) for i in range(int(n*4))]; [c.at(note("violins", m, c.t1-c.t0, .6, .8), 0, .16) for m in (74, 77, 80)]; [c.p(I.tom(38+i % 5, 1), i*.5, .3+.03*i) for i in range(int(n*2))]; c.at(riser(2.2, 200, 9000), c.t1-c.t0-2.22, .5); c.out(M, -21.5, .02)
# 3 · the king, in three: a grand question, and never an answer
KG = 108; T3 = [(0, 62, 1.8), (2, 65, .9), (3, 69, 2.4), (6, 67, 1.8), (8, 65, .9), (9, 64, 2.4), (12, 65, 1.8), (14, 69, .9), (15, 74, 2.6)]
def court(c, a, e, g=1.): 
    for i in range(int(np.ceil((e-a)/3))):
        r, ms = CH[i//2 % 4]; a+i*3 < e-.1 and (c.p(note("contrabass", r, .6, .9), a+i*3, .55*g), c.p(I.timp(r, 1), a+i*3, .32*g)); [a+i*3+q < e-.1 and c.p(note("violas_pizz", m, .18, .7), a+i*3+q, .3*g, -.2+.2*j) for q in (1, 2) for j, m in enumerate(ms)]
c = Cue(N, A("pWide")+.2, V["c3"]-.35, KG, .4, 1.4); n = c.n; [c.p(note("trumpet", m, .16, .9), q, .4) for q, m in ((0, 69), (.33, 69), (.66, 69))]; c.p(note("trumpet", 74, .8, .95), 1, .5); court(c, 1, n); seq(c, U("horn", .85, .02), T3, .4, .1, 2, 18, n); seq(c, U("trombone", .7, .02, -12), T3, .24, -.1, 2, 18, n); c.out(M, -24, .02)
c = Cue(N, X("c3", .55), A("pKhoa"), 60, .4, 1.); [c.at(note("bassoon", m, .4, .8, .02), s, .45) for s, m in ((0, 57), (.22, 56), (.44, 55), (.66, 50))]; c.out(M, -27, .05)
c = Cue(N, A("pKhoa")+.03, A("pSnail")+.9, B, .2, .5); n = c.n; [c.p(note("violins_spic", 74+(0, 1)[i % 2]+12*(i % 4 == 3), .1, .9), i*.25, .3, -.15) for i in range(int(n*4))]; [c.p(note("cellos_spic", 38+(0, 0, 3, 1)[i % 4], .2, .95), i*.5, .42, .1) for i in range(int(n*2))]; c.out(M, -25.5, .003)
c = Cue(N, A("pSnail")+.95, A("quiz")+.05, 60, .5, 1.6); [c.at(note("tuba", m, .5, .9, .02), s, .5) for s, m in ((.05, 38), (.35, 37), (.65, 33))]; c.out(M, -25, .2)
# the quiz every episode has: a clock that climbs
go = X("d1")+.15; c = Cue(N, A("quiz"), Z("quiz"), B, .14); gg = (go-A("quiz"))/b; dem(c, 0, gg-.4, .5, kick=.6); pluckc(c, 0, gg-.4, .22)
for i in range(5): t_ = go-A("quiz")+i; m = 62+(0, 3, 5, 7, 10)[i]; c.at(I.kick(1), t_, .85); c.at(I.snare(.9), t_+.5, .3); c.at(note("marimba", m, .4, .9), t_, .7); c.at(note("marimba", m+12, .3, .8), t_+.5, .45); c.at(sub(.5, m-24, .9), t_, .5); [c.at(I.brush(1, .06), t_+j*(.25 if i < 3 else .125), .2+.04*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .3); c.out(M, -23, .03)
c = Cue(N, A("reason")+.03, A("cTilt")-.25, B, .25, .6); n = c.n; seq(c, U("horn", .5, .05), Q_, .4, .1, 0, 16, n); [c.p(note("cellos", CH[int(q//4) % 4][0]+12, 3.6*b, .5, .3), q, .3) for q in np.arange(0, n, 4)]; [c.p(I.wood(70), q, .14, .3) for q in np.arange(1, n, 2)]; c.out(M, -28, .1)
# 4 · the castle: a harpsichord asks, a flute answers
CA = 112; c = Cue(N, A("cTilt")+.02, A("cScale"), CA, .3, .8); n = c.n
for i in range(int(np.ceil(n/4))): r, ms = MJ[i % 4]; [i*4+q < n-.1 and c.p(note("harpsichord", m+12, .5, .7), i*4+q, .26, -.25) for q, m in ((0, r), (.5, ms[0]), (1, ms[1]), (1.5, ms[2]), (2, ms[1]+12), (2.5, ms[2]), (3, ms[1]), (3.5, ms[0]))]; i*4 < n-.2 and c.p(note("contrabass", r, .6, .7), i*4, .4)
seq(c, lambda m, d: note("harpsichord", m, d+.2, .85), up(Q_), .4, .1, 2, 16, n); seq(c, U("flute", .75, .02, 12), up(A_), .32, .2, 2, 16, n); [c.p(I.brush(1, .06), q, .16, .3) for q in np.arange(1, n, 2)]; c.out(M, -25, .05)
c = Cue(N, A("cScale")+.02, A("cSneeze"), CA, .25, .7); n = c.n; [c.p(note("harpsichord", MJ[int(q//4) % 4][1][int(q*2) % 3]+12, .4, .55), q, .22, -.2) for q in np.arange(0, n, .5)]; [c.p(note("contrabass", MJ[int(q//4) % 4][0], .5, .7), q, .4) for q in np.arange(0, n, 2)]; c.out(M, -28.5, .05)
hs = X("e4", .74); c = Cue(N, A("cSneeze")+.05, hs, 60, .3); L_ = c.t1-c.t0; [c.at(note("violins", m, L_, .55, .7), 0, .2) for m in (76, 77)]; [c.at(note("cellos_spic", 38, .2, .6+.05*i), i*.24, .3+.02*i) for i in range(int(L_/.24))]; c.out(M, -28, .003)
c = Cue(N, hs+.12, A("stone")-.1, 60, .4, 1.); [c.at(note("harp", 86-i*2, .8, .8), i*.06, .3, -.4+.05*i) for i in range(16)]; c.out(M, -25, .1)
# 5 · three worlds, one bar each, a tone higher every time
for k, (sh, ld, an) in enumerate((("stone", "bassoon", "marimba"), ("sea", "clarinet", "glockenspiel"), ("orbit", "flute", "music_box"))):
    c = Cue(N, A(sh)+.02, Z(sh)-(.02 if k < 2 else .2), 104, .18); n = c.n; tr = 2*k; ch = [(r+tr, tuple(m+tr for m in ms)) for r, ms in MJ]; dem(c, 0, n, .95, ch=ch); pluckc(c, 0, n, .26, ch)
    [c.p(note(ld, m+tr+(-12 if k == 0 else 0), .3, .9), q, .5, .1) for q, m in ((0, 74), (.75, 78), (1.5, 81)) if q < n]; [c.p(note(an, m+tr, .35, .9), q, .5, -.15) for q, m in ((2, 81), (2.75, 78), (3.25, 74), (4, 74)) if q < n-.1]; k == 0 and [c.p(I.tom(40, 1), q, .5) for q in (0, .75, 1.5, 2.75) if q < n]; c.out(M, -22.5, .003)
# 6 · inside the spiral: what it means
c = Cue(N, A("def")+.02, X("g2", .74), B, .4, 1.2); n = c.n; pad(c, 0, n, .2, MJ, "violins"); [c.p(note("harp", MJ[int(q//4) % 4][1][int(q*2) % 3]+12*(int(q) % 2), 1., .6), q, .3, -.3+.1*(int(q*2) % 6)) for q in np.arange(0, n, .5)]; [c.p(sub(1.2, MJ[int(q//4) % 4][0], .8), q, .35) for q in np.arange(0, n, 4)]
seq(c, U("clarinet", .6, .03), up(Q_), .32, .15, 1, 16, n); seq(c, U("marimba", .7), up(A_), .3, -.15, 1, 16, n); c.out(M, -27, .05)
c = Cue(N, X("g2", .74), X("h1")+.1, B, .2, .5); n = c.n; dem(c, 0, n, 1., ch=MJ); pluckc(c, 0, n, .3, MJ); seq(c, U("trumpet", .8), up(A_), .3, .1, -8, None, n); c.at(hit("clash", None, .9, 1.8), 0, .4); c.out(M, -22.5, .1)
# 7 · home: nothing at all. The empty plot: a music box, out of tune, asks the question to a field, and what comes instead of an answer is a ghost. Then nothing again, and a small idea
bo = X("h6")+.42; c = Cue(N, A("ma")+.06, bo+.02, 72, .4, 1.2); n = c.n; [c.p(note("music_box", m, d*c.b+.3, .7)+.45*note("music_box", m+.32, d*c.b+.3, .7), q, .4, .1) for q, m, d in ((0, 74, .4), (.5, 77, .4), (1, 81, .7), (1.75, 80, .5), (2.25, 81, .5)) if q < n-.1]; c.at(note("cellos", 38, c.t1-c.t0, .4, .4), 0, .22); c.out(M, -30, .05)
c = Cue(N, bo, A("caught")-.02, 60, .45, .9); t0_, th = I.theremin([(0, .3, 69), (.3, .34, 81), (.64, .5, 80)], 1., .09, .45); c.at(th, 0, .5, .15); c.at(note("cellos_spic", 38, .25, .9), .14, .4); c.at(note("cellos_spic", 39, .25, .9), .3, .4); c.out(M, -27, .003)
i0 = A("idea")+.6; c = Cue(N, i0, A("yes")+.1, B, .3, .7); n = c.n; [c.p(PZ(m), q, .5, .1) for q, m, d in Q_ if q < n-.1]; [c.p(PZ(m), q+8, .45, .1) for q, m, d in Q_ if q+8 < n-.1]; [c.p(note("contrabass", 38, .4, .6), q, .35) for q in np.arange(4, n, 2)]; c.out(M, -29.5, .05)
sl = A("silence")+1.4; c = Cue(N, sl, A("gotcha")+.05, 60, .5, 1.); c.at(note("violins", 86, c.t1-c.t0, .35, .5), 0, .2); c.out(M, -34, .05)
c = Cue(N, A("gotcha")+.02, A("verdict")+.7, B, .2); n = c.n; dem(c, 0, n, .75, kick=.7, ch=MJ); pluckc(c, 0, n, .28, MJ); seq(c, U("clarinet", .8, .01), up(Q_), .42, .1, 0, 16, n); [c.p(I.snare(1), q, .05+.3*(q-(n-3))/3) for q in np.arange(max(0, n-3), n, .25)]; c.out(M, -25.5, .003)
c = Cue(N, A("verdict")+.75, A("wallet")+.25, B, .22, .5); n = c.n; dem(c, 0, n, 1.15, ch=MJ); pluckc(c, 0, n, .3, MJ); pad(c, 0, n, .16, MJ, "violins"); seq(c, U("clarinet", .9, .01), up(Q_), .45, .1, 0, 16, n); seq(c, U("trumpet", .85), up(A_), .4, -.1, -4, 16, n); seq(c, U("marimba", .9), up(A_), .4, -.2, -4, 16, n); c.at(hit("clash", None, .95, 2.), 0, .45); [c.p(I.clap(1), q, .3, .2) for q in np.arange(1, n, 2)]; c.out(M, -20, .02)
c = Cue(N, A("wallet")+.6, A("wipe")-.02, 84, .4, 1.); n = c.n; [c.p(note("bassoon", m, d*c.b, .7, .02), q, .42) for q, m, d in ((0, 62, .8), (1, 61, .8), (2, 60, .8), (3, 57, 1.6), (5, 50, 1.)) if q < n-.2]; c.out(M, -29, .1)
# 8 · the storm
c = Cue(N, A("wipe")+.05, V["j2"]-.1, B, .4, 1.4); n = c.n; [c.at(note("cellos", m, c.t1-c.t0, .5, 1.2), 0, .26) for m in (38, 45)]; [c.p(note("violas_pizz", 62+(0, 1, 3, 1)[i % 4], .14, .5+.02*(i % 8)), i*.5, .2, -.2) for i in range(int(n*2))]; [c.p(I.timp(38, 1), q, .4) for q in np.arange(0, n, 8)]; seq(c, U("clarinet", .45, .05, -12), Q_, .3, .1, 4, 16, n); c.out(M, -27.5, .1)
c = Cue(N, V["j2"], A("end")+.05, B, .3); n = c.n; [c.p(PZ(m), q, .45, .1) for q, m in ((0, 74), (1, 73), (2, 74), (3, 80)) if q < n-.1]; c.out(M, -31, .1)
E0 = X("j3")+.55; c = Cue(N, A("end")+.05, E0, B, .3, .9); n = c.n; [c.at(note("cellos", m, c.t1-c.t0, .5, .5), 0, .24) for m in (38, 45)]; dem(c, 0, n, .5, kick=.5, bass=.6); c.at(riser(1.6, 300, 8000), c.t1-c.t0-1.62, .4); c.out(M, -26, .003)
c = Cue(N, E0+.62, DUR, B, .22, .5); n = c.n; m1 = max(1., n-1.6); dem(c, 0, m1, 1.05); pluckc(c, 0, m1, .3); seq(c, U("clarinet", .85, .01), Q_, .42, .1, 0, 16, m1); c.at(hit("clash", None, .85, 1.8), 0, .35); c.p(sub(.7, 38, 1.), m1, .7); [c.p(note("marimba", m, .6, .9), m1, .45) for m in (62, 69, 74)]; c.out(M, -21.5, .3)
done(M)
