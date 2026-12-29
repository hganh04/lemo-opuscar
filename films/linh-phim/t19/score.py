"""Episode 19, Survival clause -> out/score.wav. A child's tune on a recorder that is a little flat, claves and a triangle that count; then hard techno at 150 when they run, the same tune screamed by a saw. The clause that lives gets brass and an electric guitar.
On the stairs a music box waltzes. When the narrator is recognised there is nothing but a ringing ear."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus15 import *
B = 150; TU = [(0, 69, 1), (1, 69, .5), (1.5, 72, .5), (2, 71, 1), (3, 69, 1), (4, 67, 1), (5, 64, 1), (6, 65, 1.5), (8, 69, 1), (9, 69, .5), (9.5, 72, .5), (10, 74, 1), (11, 72, 1), (12, 71, 1), (13, 68, 1), (14, 69, 1.5)]
def rec_(m, d): return I.recorder(d*.92, m-.22+.1*np.sin(m), 1.)*.8
def toy(c, a, e, g=.6):
    seq(c, rec_, TU, g, .1, a, 16, e); [c.p(hit("claves", None, .8) if False else wood(86 if i % 8 in (0, 3, 6) else 79), a+i*.5, .5 if i % 8 in (0, 3, 6) else .2, -.2) for i in range(int((e-a)*2))]
def scr(m, d): n = int((d+.03)*SR); t = np.arange(n)/SR; f = float(mf(m)); return np.tanh(2.6*I.sweeplp(I.saw(f*t)+I.saw(f*1.01*t)+.6*np.sign(np.sin(np.pi*f*t)), 900+4200*np.exp(-t/.12)))*np.clip((d+.03-t)/.03, 0, 1)*.4
def rum(c, a, e, r=33, g=1.):
    for q in np.arange(a, e-.05, .25):
        if q % 1: c.p(np.tanh(2.4*sub(.12, r, 1, 0, 4, .08)), q, .4*g)
def tech(c, a, e, g=1., ld=1, roots=(33, 33, 29, 31)):
    for q in np.arange(a, e-.01, 1): c.p(hkick(1), q, 1.*g); q+.5 < e and c.p(hat(1, True), q+.5, .3*g, .2)
    for q in np.arange(a+1, e-.01, 2): c.p(I.clap(1), q, .45*g)
    for k, x in enumerate(np.arange(a, e-.01, 4)): rum(c, x, min(e, x+4), roots[k % 4], g)
    if ld: seq(c, lambda m, d: scr(m, min(d, .3)), TU, .5*g, .1, a, 16, e)
c, n = cue(0, inX("a1", .72), 92, .7, 1.4); toy(c, 0, n, .7); c.out(M, -23, .02); hitall(inX("a1", .72)+.28, (45, 51, 57, 63), .9)
shiverS(inX("a1", .72)+.6, A("title"), (76, 77), -25)
c, n = cue(A("title")+.14, A("rule")-.04, 126, .4, 1.); toy(c, 0, n, .7); four(c, 0, n, .7, .4, .3); c.out(M, -21, .05); hitall(A("title")+.14, (57, 64, 69), .5)
c, n = cue(A("rule"), inX("a3", .45), 60, .6, 1.4); [c.at(I.timp(33), t, .7) for t in np.arange(0, 9, .8)]; c.at(I.pad(max(.5, inX("a3", .45)-A("rule")), (33, 39), 1, 420, .3), 0, .5); c.out(M, -25, .05); hitall(inX("a3", .45), (45, 51, 57), .5)
c, n = cue(A("sneeze"), A("sneeze")+.74, 60, .5); c.at(I.trem(.74, (81, 82), 1, 1.5, 3000, 14), 0, .5); c.out(M, -24, .02)
c, n = cue(A("recipe"), A("run")-.3, 92, .6, 1.4); bassl(c, 0, n, [33, 33, 29, 28], (0, 1, 2, 3), U("contrabass_pizz", .9), 4, .6, (0, 7, 12, 7)); toy(c, 0, n, .25); c.out(M, -25, .1)
c, n = cue(A("run"), inX("c1", .8), B, .2); tech(c, 0, n); c.out(M, -20.5, .01); hitall(inX("c1", .8)+.26, (45, 51, 57, 63), .8); shiverS(inX("c1", .8)+.5, Z("run"), (81, 82), -26)
c, n = cue(A("trip"), X("c2")-.14, B, .3); c.at(I.trem(max(.4, X("c2")-.14-A("trip")), (69, 75), 1, 3., 3000, 14), 0, .5); [c.p(hkick(1), q, .8) for q in np.arange(0, n, 1)]; c.out(M, -22.5, .01)
c, n = cue(A("who"), A("lock"), 75, .5, 1.2); [c.p(sub(.8, m, 1, 0, 2.4, .5), q, .7) for q, m in ((0, 33), (1.5, 33), (2.5, 36), (4, 33), (5.5, 33), (6.5, 31))]; [c.p(I.hat(1), q, .15) for q in np.arange(0, n, .5)]; [c.p(note("electric_guitar", m, .8, .5), q, .3, .2) for q, m in ((.5, 57), (3, 60), (4.5, 57))]; c.out(M, -24.5, .05)
c, n = cue(A("lock"), A("lock")+1.3, B, .3); rise(c, 0, n, .7); [c.p(snr(1), q, .2+.5*q/n) for q in np.concatenate([np.arange(0, n/2, .5), np.arange(n/2, n, .25)])]; c.out(M, -21.5, .01)
c, n = cue(vv("d1")-.05, A("armor"), 75, .4); c.p(note("contrabass_pizz", 33, .6, .8), 0, .5); c.out(M, -28, .2)
HB = [(57, 64, 69, 73), (53, 60, 69, 72), (55, 62, 67, 71), (57, 64, 69, 76)]
def hero(c, a, e, g=1.):
    tech(c, a, e, .85*g, 0, (33, 29, 31, 33)); [c.p(I.brass(.9 if q % 4 == 0 else .4, HB[int((q-a)//4) % 4], 1, 4400), q, .5*g) for q in np.sort(np.concatenate([np.arange(a, e-.2, 4), np.arange(a+1.5, e-.2, 4), np.arange(a+3, e-.2, 4)]))]; seq(c, lambda m, d: np.tanh(3*note("electric_guitar", m, d, .95))*.5, [(0, 69, 1), (1, 73, .5), (1.5, 76, 1.5), (3, 74, .5), (3.5, 73, .5), (4, 72, 1), (5, 69, .5), (5.5, 77, 1.5), (7, 76, 1), (8, 74, 1), (9, 71, .5), (9.5, 74, 1.5), (11, 79, 1), (12, 76, 3.5)], .55*g, .1, a, 16, e)
c, n = cue(inX("d2", .55)+.1, A("mean"), B, .3, 1.); hero(c, 0, n, 1.); c.out(M, -18.5, .05)
c, n = cue(A("mean"), A("walk"), B, .2); tech(c, 0, n, .7, 0); c.out(M, -24.5, .03)
c, n = cue(A("walk"), A("stairs"), 100, .3, 1.); [c.p(hkick(1), q, .9) for q in np.arange(0, n, 1)]; [c.p(snr(1), q, .6) for q in np.arange(1, n, 2)]; [c.p(np.tanh(3.5*note("electric_guitar", m, .5, .95))*.5, q, .6) for i in range(int(n//4)+1) for q, m in ((i*4, 45), (i*4+.75, 45), (i*4+1.5, 48), (i*4+2.5, 50), (i*4+3, 48)) if q < n-.1]; [c.p(sub(.4, m, 1, 0, 3, .3), q, .6) for q, m in ((0, 33), (1.5, 36), (2.5, 38), (4, 33), (5.5, 36))if q < n]; c.out(M, -19.5, .04)
WZ = [(0, 76, 1), (1, 79, 1), (2, 84, 1), (3, 83, 2), (5, 79, 1), (6, 77, 1), (7, 81, 1), (8, 86, 1), (9, 84, 3), (12, 76, 1), (13, 79, 1), (14, 88, 1), (15, 86, 2), (17, 81, 1), (18, 83, 1), (19, 79, 1), (20, 74, 1), (21, 72, 3)]; WC = [(48, (64, 67)), (43, (65, 71)), (50, (65, 69)), (48, (64, 67)), (45, (64, 69)), (50, (66, 69)), (43, (65, 71)), (48, (64, 67))]
def walz(c, a, e, g=.5):
    for i in range(int((e-a)//3)+1):
        r, h = WC[i % 8]; x = a+i*3
        if x < e-.1: c.p(note("violins_pizz", r+12, .4, .7), x, g*.8)
        for q in (1, 2): x+q < e-.1 and [c.p(note("violins_pizz", m, .3, .5), x+q, g*.4) for m in h]
    seq(c, lambda m, d: mbox(m, d, .8), WZ, g, .15, a, 24, e)
c, n = cue(A("stairs"), X("e3")+.03, 150, .6, 1.4); walz(c, 0, n); c.out(M, -25, .02)
c, n = cue(A("open")+.1, inX("f1", .72), 150, .6, 1.4); walz(c, 0, n, .45); c.out(M, -26, .02); shiverS(inX("f1", .8), X("f2"), (76, 77, 82), -25)
c, n = cue(A("flee"), Z("flee"), 190, .4); [c.p(note("bassoon_stac", m, .15, .8), q, .5) for q, m in zip(np.arange(0, n, .5), (57, 56, 55, 54, 53, 52, 51, 50)*3)]; c.out(M, -25, .02)
c, n = cue(A("next"), inX("g2", .42), B, .2); tech(c, 0, n, .7, 0); c.out(M, -25, .02); c, n = cue(inX("g2", .42), A("end"), B, .3, 1.); hero(c, 0, n, .9); c.out(M, -21.5, .03)
c, n = cue(A("end"), Z("end")-.02, B, .2); tech(c, 0, n, .9); c.out(M, -22.5, .01)
c, n = cue(A("know")+.5, X("k3")+.45, 60, .9, 2.4); c.at(I.pad(max(.6, X("k3")-A("know")-.1), (33, 34), 1, 300, 1.), 0, .5); [c.at(rec_(m, 1.2), t, .25, .2) for t, m in ((.4, 69), (1.5, 72), (2.6, 71))]; c.out(M, -28, .02)
c, n = cue(X("k3")+.66, DUR, 60, .8, 1.6); c.at(braam(.8, (33, 40, 45)), 0, .9); c.out(M, -19, .1)
done(M)
