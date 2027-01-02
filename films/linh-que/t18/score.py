"""Episode 18, Time-barred -> out/score.wav. An organ and a clock in A minor at 120: a pattern of our own that never stops climbing, one tick a second outside, four in the bar. The bar plays slow neon synths; each cup speeds them up.
Behind the shelf the organ opens its whole throat; when she files in time the drums come in; the street at dusk is the same pattern on a piano."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus15 import *
B = 120; CH = [(57, 60, 64, 71), (53, 60, 64, 69), (55, 59, 62, 69), (52, 59, 64, 67)]            # Am(9) F G Em
ORG = lambda v=.7: U("organ", v, .01)
def orgarp(c, a, e, g=.35, step=.25, up=12, v=.7, L=4, pat=(0, 2, 1, 3, 2, 3)): arps(c, a, e, CH, ORG(v), step, L, g, pat, up)
def orgpad(c, a, e, g=.35, L=4, ins=("organ_soft", "organ_soft", "organ_soft", "organ_soft"), v=.7):
    for i, x in enumerate(np.arange(a, e-.05, L)):
        for m in (CH[i % 4][0]-12,)+CH[i % 4]: c.p(note(ins[0], m, min(L, e-x)*c.b*1.05, v, .08), x, g)
def tick(a, e, per=1., g=.5, lv=-27):
    c = Cue(N, a, e, 60, .4, .8); [c.at(wood(88 if i % 2 else 84), i*per, g) for i in range(int((e-a)/per)+1) if i*per < e-a-.02]; c.out(M, lv, .05)
MEL = [(0, 76, 3), (3, 74, 1), (4, 72, 4), (8, 74, 3), (11, 76, 1), (12, 71, 4), (16, 76, 3), (19, 79, 1), (20, 81, 4), (24, 79, 3), (27, 74, 1), (28, 76, 4)]
def synth(m, d): n = int((d+.12)*SR); t = np.arange(n)/SR; f = float(mf(m)); return lp(I.saw(f*t)+I.saw(f*1.007*t)+.5*np.sign(np.sin(np.pi*f*t)), 1900)*np.exp(-t/.5)*np.clip(t/.004, 0, 1)*np.clip((d+.12-t)/.1, 0, 1)*.4
c, n = cue(.1, A("title"), B, .8, 2.); orgpad(c, 0, n, .4, 4); orgarp(c, 4, n, .16, .5, 12, .5); c.out(M, -23.5, .02)
c, n = cue(A("title")+.12, A("room")-.02, B, .9, 2.4); orgpad(c, 0, n, .55, 2, v=.95); orgarp(c, 0, n, .35, .25, 12, .9); [c.p(I.timp(33), q, .7) for q in np.arange(0, n, 2)]; c.out(M, -20.5, .1); hitall(A("title")+.14, (57, 64, 69, 72), .5)
c, n = cue(A("room")+.3, A("bar"), B, .4, 1.); arps(c, 0, n, CH, U("piano", .5), .5, 4, .4, (0, 1, 2, 3, 2, 1), 12); c.out(M, -27, .1); tick(A("room")+.3, A("bar"), 1.)
for i, t in enumerate((.54, 1.1, 1.66)): cc = Cue(N, A("books")+t, A("books")+t+1., 60, .8, 1.6); cc.at(note("piano", (33, 32, 28)[i], 1.2, .9), 0, .7); cc.at(note("organ_soft", (69, 68, 64)[i], 1., .5, .1), 0, .3); cc.out(M, -21, .3)
c, n = cue(A("bar"), A("free"), B, .3); four(c, 0, n, .5, 0, .3); arps(c, 0, n, CH, synth, .5, 4, .5, (0, 2, 3, 1), 0); c.out(M, -24.5, .1)
NC = [(45, 57, 60, 64), (41, 57, 60, 65), (43, 59, 62, 67), (40, 55, 59, 64)]
def neon(c, a, e, g=1., sp=1.):
    for i, x in enumerate(np.arange(a, e-.05, 2*sp)): h = NC[(i//2) % 4]; [c.p(synth(m+12, .9*c.b*sp), x+(j*.02), .35*g, -.2+.2*j) for j, m in enumerate(h[1:])]; c.p(sub(.8*c.b*sp, h[0]-12, 1, 0, 2.2, .5), x, .7*g)
    for q in np.arange(a, e-.01, sp): c.p(kck(.8), q, .5*g) if int(round((q-a)/sp)) % 2 == 0 else c.p(snr(.6), q, .35*g)
    for q in np.arange(a, e-.01, .5*sp): c.p(hat(1), q, .12*g, .3)
c, n = cue(A("free"), A("small")+.25, 88, .5, 1.2); neon(c, 0, n); c.out(M, -25, .05)
c, n = cue(A("small")+.25, A("small")+1.05, 88, .6, 1.2); c.at(I.trem(.8, (69, 70), 1, 1., 2600, 13), 0, .4); c.out(M, -25, .02); hitall(A("small")+1.05, (57, 63, 69), .5)
c, n = cue(A("three"), A("sip1"), 88, .5, 1.2); neon(c, 0, n); c.out(M, -25, .05)
for k, id_ in enumerate(("sip1", "sip2", "sip3")):
    g_ = X("d%d" % (k+1))+.02; c, n = cue(A(id_), g_, 88+k*14, .5, 1.2); neon(c, 0, n, .7); c.out(M, -27, .05); c, n = cue(g_-.05, Z(id_), 132+k*30, .4, 1.); orgarp(c, 0, n, .4, .25, 12+k*2, .8); four(c, 0, n, .8, 0, .4); rise(c, 0, n, .4); c.out(M, -21.5+k*.7, .04)
c, n = cue(A("msg1")+.1, A("wave"), 72, .8, 2.2); orgpad(c, 0, n, .35, 4, v=.55); seq(c, U("piano", .55), [(q, m, d) for q, m, d in MEL], .55, .1, 0, 32, n); c.out(M, -24, .1)
c, n = cue(A("wave"), Z("wave"), B, .7, 1.8); [c.p(note("organ", m, n*c.b, .95, .3), 0, .4) for m in (33, 45, 57, 60, 64, 69, 76)]; [c.p(I.timp(33), q, .8) for q in np.arange(0, n, 1)]; rise(c, 0, n, .4); c.out(M, -21.5, .02)
c, n = cue(A("clerk")+.05, inX("f1", .35), 60, .4); [c.at(wood(84), t, .5) for t in np.arange(0, 3, .5) if t < (inX("f1", .35)-A("clerk")-.1)]; c.out(M, -28, .02); drone(inX("f1", .4), A("mean"), 33, -28)
c, n = cue(A("mean"), Z("mean"), B, .5, 1.2); orgarp(c, 0, n, .3, .5, 0, .6); orgpad(c, 0, n, .25); c.out(M, -25.5, .1); tick(A("mean"), Z("mean"), .5, .5, -28)
c, n = cue(A("fall"), vv("g1")-.05, B, .9, 2.4); orgpad(c, 0, n, .5, 2, v=.9); orgarp(c, 0, n, .22, .25, 24, .7); c.out(M, -23, .1)
c, n = cue(vv("g1"), A("duck"), B, .8, 2.); orgpad(c, 0, n, .4, 2, v=.8); orgarp(c, 0, n, .3, .25, 12, .8); [c.p(I.timp(33), q, .5) for q in np.arange(0, n, 2)]; c.out(M, -22.5, .1)
c, n = cue(A("duck")+.1, X("g3")+.08, B, .7, 1.6); orgarp(c, 0, n, .3, .25, 24, .6); four(c, 0, n, .5, 0, .3); rise(c, 0, n, .3); c.out(M, -23.5, .02)
def hope(c, a, e, g=1.): four(c, a, e, .8*g, .45, .35); orgarp(c, a, e, .25*g, .25, 12, .7); pads(c, a, e, [(45, 60, 64, 69), (41, 57, 65, 72), (48, 60, 67, 76), (43, 59, 67, 74)], 4, .35*g); bassl(c, a, e, [33, 29, 36, 31], (0, .5, 1, 1.5, 2, 2.5, 3, 3.5), lambda m, d: sub(.2, m, 1, 0, 2.6, .2), 4, .5*g, (0, 12))
c, n = cue(A("tag")+.32, inX("h1", .5), B, .4); [c.p(note("piano", m, 1.2, .7), q, .5) for q, m in ((0, 69), (1, 72), (2, 76), (3, 81))]; c.out(M, -25, .1)
c, n = cue(inX("h1", .5), A("back"), B, .35, 1.); hope(c, 0, n); seq(c, U("trumpet", .8, .02), [(q/2, m, d/2) for q, m, d in MEL], .35, .1, 0, 16, n); c.out(M, -21, .15)
c, n = cue(A("back")+.1, A("next"), 76, .7, 1.8); arps(c, 0, n, [(57, 64, 72, 76), (53, 60, 69, 72), (48, 60, 67, 76), (55, 62, 71, 74)], U("piano", .5), .5, 4, .45, (0, 1, 2, 3, 2, 1), 0); pads(c, 0, n, [(45, 60, 64, 69), (41, 57, 65, 72), (48, 60, 67, 76), (43, 59, 67, 74)], 4, .25); seq(c, U("violin", .7, .1), MEL, .4, .1, 4, None, n); c.out(M, -23, .3)
c, n = cue(A("next"), Z("next"), B, .4); orgarp(c, 0, n, .3, .5, 12, .6); four(c, 0, n, .5, 0, .3); c.out(M, -25.5, .1)
c, n = cue(A("end"), DUR-.12, B, .35, 1.); hope(c, 0, n, 1.); c.out(M, -22.5, .03)
done(M)
