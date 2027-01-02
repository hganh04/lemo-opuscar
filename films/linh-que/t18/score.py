"""Episode 18, Time-barred -> out/score.wav. A waltz for an upright piano, 84, and a watch that ticks on its beats: one-two-three, like a bell rope. It limps when she is late. When the class stands up the waltz
gets a side drum, horns and strings, and turns into a school song nobody has ever heard and everybody seems to know."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from que import *
B = 84
W3 = [(38, 57, 62, 66), (47, 59, 62, 66), (43, 59, 62, 67), (45, 57, 61, 64), (42, 57, 61, 66), (47, 59, 62, 66), (40, 59, 62, 67), (45, 57, 61, 64)]   # D Bm G A F#m Bm Em A
Q3 = [(0, 74, 2), (2, 78, 1), (3, 81, 2), (5, 83, 1), (6, 81, 1), (7, 78, 1), (8, 76, 1), (9, 76, 3), (12, 74, 2), (14, 76, 1), (15, 78, 2), (17, 81, 1), (18, 78, 1), (19, 76, 1), (20, 78, 1), (21, 74, 3)]      # the melody of the season, in three
tk = lambda v=.4: I.wood(96, v)
def val(c, a, e, g=1., mel=PI_, tick=1, st=0, up=0, h0=0, gm=.5, drum=0, oct_=0):
    for i, x in enumerate(np.arange(a, e-.05, 3)):
        k = W3[(i+h0) % 8]; c.p(PI_(k[0]+up, 2), x, .5*g, -.15)
        for q in (1, 2): x+q < e-.05 and [c.p(PI_(m+up, .5), x+q, .2*g, -.1) for m in k[1:]]
        if tick: [x+q < e and c.p(tk(), x+q, (.3 if q else .5)*tick*g, .3) for q in (0, 1, 2)]
        if drum:
            c.p(kck(.8), x, .6*drum); [x+q < e and c.p(snr(.4), x+q, .28*drum) for q in (1, 2, 2.5)]; i % 4 == 3 and [x+2+j/4 < e and c.p(snr(.3+.1*j), x+2+j/4, .3*drum) for j in range(4)]
    st and [c.p(note(("cellos", "violas", "violins")[min(j, 2)], m+up, min(3, e-x)*c.b*1.05, .55, .2), x, st, -.3+.3*j) for i, x in enumerate(np.arange(a, e-.1, 3)) for j, m in enumerate(W3[(i+h0) % 8][1:])]
    mel and seq(c, mel, [(q, m+up+oct_, d) for q, m, d in Q3], gm*g, .12, a, 24, e)
def sec(a, b, lv=-24, bpm=B, wet=.35, **k): c, n = cue(a, b, bpm, wet, .8); n > .4 and val(c, 0, n, **k); c.out(M, lv, .1)
sec(A("hook")+.1, Z("none")+.1, -25, 76, .45, mel=MB, gm=.4, tick=.7)
c, n = cue(A("title")+.12, A("bar")-.06, B, .35, .9); val(c, 0, n, 1.1, PI_, 1, .3); [c.p(I.brass(.9, k, 1, 2800), q, .22) for q, k in ((0, (62, 66, 69)), (3, (59, 62, 66)))]; c.out(M, -21, .08)
c, n = cue(A("bar")+.2, Z("bar"), 112, .3); [(c.p(note("contrabass_pizz", (38, 45)[int(q) % 2], .4, .8), q, .5), c.p(snr(.4) if int(q) % 2 else kck(.7), q, .35)) for q in np.arange(0, n-.1, 1)]; seq(c, ACC, [(0, 74, .5), (.5, 78, .5), (1, 81, 1), (2, 79, .5), (2.5, 78, .5), (3, 76, 1)], .28, .1, 0, 4, n); c.out(M, -25.5, .05)
sec(A("mean")+.1, Z("mean"), -26, mel=None, tick=1); c, n = cue(A("pale")+.35, Z("owe")-.1, 60, .5, 1.2); gay(c, 0, n, CM, PI_, .34, 1.); day_(c, 0, n, CM, .12); c.out(M, -27, .3)
c, n = cue(A("watch")+.1, A("watch")+1.5, B, .5); val(c, 0, n, .9, MB, 0, gm=.5); c.out(M, -25, .05); bed(A("watch")+2, Z("watch")+.3, (38, 44), -32)
sec(A("who")+.1, Z("blame"), -27, 76, mel=None, tick=0, h0=1); sec(A("took")+.1, Z("took")+.1, -25.5, 72, .5, mel=MB, gm=.35, st=.18, tick=0)
c, n = cue(A("mine")+.1, Z("moved")+.1, 58, .55, 1.3); gay(c, 0, n, CM, PI_, .36, 1.); day_(c, 0, n, CM, .25); khuc(c, max(0, (A("moved")-A("mine"))/c.b-.2), n, CE, .35, -12, 1., 8, 16); c.out(M, -25, .25)
c, n = cue(A("quiz")+.05, X("q1")+.12, B, .25); val(c, 0, n, .9, None); c.out(M, -26, .05); c, n = cue(X("q1")+.15, Z("quiz"), 120, .2); [c.p(note("violins_pizz", 62+(i % 4)*3, .2, .7), q, .35) for i, q in enumerate(np.arange(0, n, .5))]; c.out(M, -26, .05)
sec(A("rule")+.1, Z("rule"), -26, gm=.4); sec(A("gate")+.3, Z("gate")+.1, -25.5, 70, .45, mel=NY, gm=.4, tick=0, st=.12)
c, n = cue(A("meet")+.3, Z("late"), 54, .6, 1.4); gay(c, 0, n, CM, PI_, .32, 1.); c.p(CE(50, 3), max(0, (X("d4")-A("meet")-.2)/c.b), .5); day_(c, max(0, (A("late")-A("meet"))/c.b), n, CM, .2); c.out(M, -26.5, .3)
c, n = cue(A("law")+.1, V["d7"]-.1, 60, .5, 1.); gay(c, 0, n, CM, NY, .3, 1.); c.out(M, -29, .2); c, n = cue(V["d7"]-.1, Z("law")+.1, 66, .5, 1.2); gay(c, 0, n, CD, PI_, .36); day_(c, 0, n, CD, .3); c.p(HO(62, 2), max(0, (X("d7")-V["d7"])/c.b), .4); c.out(M, -24.5, .25)
sec(A("call")+.05, Z("seek"), -22.5, 168, .3, mel=PI_, st=.22, drum=.6, tick=.5); sec(A("an")+.1, Z("an"), -25.5, 152, .25, mel=ACC, gm=.28, drum=.5, tick=0)
sec(A("dawn")+.15, Z("dawn")+.1, -25.5, 76, .5, mel=MB, gm=.4, tick=0, st=.15)
c, n = cue(A("y1")+.05, Z("y1")+.4, 84, .5, 1.2); [c.p(HO(m, 2.2), 0, .3) for m in (50, 57, 62)]; c.p(bigdrum(0), 0, .8); day_(c, 0, n, CD, .25, 3); c.out(M, -22, .3)
c, n = cue(A("r2")+.3, V["f4"]-.1, 84, .5); day_(c, 0, n, CD, .2, 3); c.out(M, -28, .2); c, n = cue(V["f4"]-.05, Z("r2")+.3, 84, .5, 1.2); [c.p(HO(m, 2.2), 0, .32) for m in (55, 59, 62, 67)]; c.p(bigdrum(0), 0, .9); day_(c, 0, n, CD[1:], .3, 3); c.out(M, -21.5, .3)
c, n = cue(V["f6"]-.05, A("all")+.05, 84, .5, 1.); [c.p(HO(m, 2.2), 0, .34) for m in (57, 61, 64, 69)]; c.p(bigdrum(0), 0, 1.); day_(c, 0, n, CD[3:], .32, 3); rise(c, max(0, n-2), n, .3); c.out(M, -21, .1)
c, n = cue(A("all")+.02, Z("all")+.35, 100, .45, 1.6); val(c, 0, n, 1.1, VI, 0, .42, 0, 0, .55, .9); seq(c, HO, [(q, m-12, d) for q, m, d in Q3], .5, -.2, 0, 24, n); [c.p(bigdrum(i % 2), x, .6) for i, x in enumerate(np.arange(0, n-.5, 3))]; c.out(M, -18.5, .4)
c, n = cue(V["f7"]+.2, A("give")+.2, 50, .6, 1.4); c.p(PI_(62, 3), 0, .5); c.p(PI_(69, 3), 1.2, .4); day_(c, max(0, (A("y32")-V["f7"])/c.b), n, CM, .22); c.out(M, -27, .3)
home(A("give")+.3, V["f10"]-.3, 54, PI_, -25.5, 0, PI_, .22, .3, 0, 0, 1., None, .55, CM, .28)
home(V["f10"]-.25, Z("knew")+.05, 56, VI, -23.5, 0, PI_, .3, .4, 0, 0, 1., CE, .55)
sec(A("sit")+.1, Z("sit")+.2, -20, 84, .5, mel=VI, st=.4, drum=.5, tick=0, h0=0)
home(A("write")+.1, Z("write")+.1, 64, PI_, -25, 0, PI_, .2, .35, 0, .3)
sec(A("next")+.05, Z("next"), -24, 112, mel=PI_, drum=.4); sec(A("end"), DUR-.05, -22.5, B, .4, mel=MB, gm=.45, st=.15, tick=1)
done(M)
