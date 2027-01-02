"""Episode 16, Under duress -> out/score.wav. Trip-hop, 84: a lazy drum loop, a bass that comes late, an electric piano and a telephone that never stops ringing in it. The chase is the same bass at 168.
The joke of the milk-tea shop and the fear of room 9 are one loop with the lights on or off. When somebody asks the other one's name, the electric piano plays the melody of the season."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from que import *
B = 84
CH = [(38, 60, 64, 65, 69), (34, 57, 60, 62, 65), (43, 58, 62, 65, 69), (45, 55, 61, 64, 70)]      # Dm9 Bbmaj9 Gm9 A7b9
RING = [(0, 86, .2), (.25, 81, .2), (.5, 86, .2), (.75, 81, .2), (2.5, 86, .2), (2.75, 81, .2)]
bell_ = lambda m, d: note("glockenspiel", m, .25, .6)
def loop(c, a, e, g=1., keys=1, ring=0, dark=0):
    for i, x in enumerate(np.arange(a, e-.05, 4)):
        k = CH[i % 4]
        for q, v in ((0, 1), (.75, .5), (2.5, .9), (3.75, .5)): x+q < e and c.p(kck(1, 34), x+q, .75*v*g)
        for q in (1, 3): x+q+.04 < e and (c.p(snr(.9), x+q+.04, .55*g), c.p(I.clap(1), x+q+.05, .16*g))
        for q in np.arange(0, 4, .5): x+q < e and c.p(hat(1), x+q+(.09 if q % 1 else 0), (.16 if q % 1 else .1)*g, .25)
        for q, m, d in ((0, 0, 1.2), (1.6, 0, .4), (2.5, 7, .8), (3.4, 10, .4)): x+q < e-.1 and c.p(sub(d*c.b, k[0]+m-(12 if k[0]+m > 47 else 0), 1, 0, 2., .5), x+q, .5*g)
        if keys: [c.p(EP(m-(12 if dark else 0), 1.6), x+.02*j, .17*g, -.2+.1*j) for j, m in enumerate(k[1:])]; x+2.6 < e and [c.p(EP(m-(12 if dark else 0), .5), x+2.6, .1*g, .2) for m in k[2:]]
        if ring: [x+q < e and c.p(bell_(m-(5 if i % 2 else 0), d), x+q, .2*g*ring, .35) for q, m, d in RING]
def sec(a, b, lv=-23, g=1., keys=1, ring=0, dark=0, wet=.3): c, n = cue(a, b, B, wet, .6); n > .4 and loop(c, 0, n, g, keys, ring, dark); c.out(M, lv, .06)
def pulse(a, b, lv=-27, m=26):   # the line is open: a synth that counts
    c, n = cue(a, b, 168, .25, .4); [c.p(sub(.16, m+12*(i % 8 == 6), 1, 0, 3.2, .5), q, .45 if i % 4 else .7) for i, q in enumerate(np.arange(0, n-.3, 1))]; c.out(M, lv, .05)
bed(0, Z("hook"), (38, 45), -28); pulse(.3, Z("hook")-.5, -28)
c, n = cue(A("title")+.12, A("dress")-.06, B, .35, .9); loop(c, 0, n, 1.1, 1, 1); [c.p(I.brass(.3, k, 1, 3000), q, .28) for q, k in ((0, (62, 65, 69)), (2.5, (60, 64, 67)), (4, (58, 62, 65)))]; c.out(M, -21, .06)
sec(A("dress")+.1, Z("laugh")-.1, -25, 1., 1); c, n = cue(Z("laugh")-.1, A("gone")+.1, B, .3); [c.p(EP(m, .5), i*.33, .4) for i, m in enumerate((74, 69, 65))]; c.out(M, -25, .1)
sec(inX("b3", .5)-.2, A("coba")-.1, -26.5, .8, 1, .6, 1)
c, n = cue(A("coba")+.3, Z("coba"), 126, .25); [c.p(note("violins_pizz", (62, 65, 69, 68)[i % 4]+(0 if i % 8 < 4 else -4), .2, .7), q, .4) for i, q in enumerate(np.arange(0, n-.1, .5))]; [c.p(note("contrabass_pizz", (38, 34)[int(q//4) % 2], .4, .8), q, .5) for q in np.arange(0, n-.1, 2)]; c.out(M, -26.5, .05)
sec(A("text2"), Z("hack")-.1, -25.5, .9, 1, .6, 1)
for q in ("can1", "ask", "can2"): pulse(A(q)+.05, Z(q)-.02, -28, 26 if q != "ask" else 29); bed(A(q), Z(q)+.1, (38, 44) if q != "ask" else (41, 48), -31)
heart_(A("say")+.1, Z("say"), 92, -25); shiverS(A("say")+.3, Z("say"), (69, 70), -31, 1.); pulse(A("can3")+.05, X("d5"), -28, 26)
sec(A("got")+.15, Z("got"), -26, .8, 1, .4, 1)
c, n = cue(A("key")+.05, inX("e2", .72)+.08, 84, .3); rise(c, max(0, n-3.2), n, .5); heart = [c.p(kck(.9, 30, .2), q, .7) for q in np.arange(0, n-.4, 1)]; c.p(EP(62, 1.5), .3, .4); c.out(M, -25, .1); hitall(inX("e2", .72)+.1, (50, 57, 62, 65), .9)
c, n = cue(A("mean")+.1, Z("sos"), B, .4, .9); day_(c, 0, n, [CH[0][:4], CH[1][:4], CH[2][:4], CH[3][:4]], .34, 4, .6, .25); [c.p(sub(.5, (26, 34, 31, 33)[int(q//4) % 4], 1, 0, 2, .5), q, .4) for q in np.arange(0, n-.3, 1)]; loop(c, max(0, (A("sos")-A("mean"))/c.b-.1), n, .9, 0); c.out(M, -25, .1)
c, n = cue(A("quiz")+.05, X("q1")+.12, B, .25); loop(c, 0, n, .8, 0); c.out(M, -27, .05); c, n = cue(X("q1")+.15, Z("quiz"), 120, .2); [c.p(note("violins_pizz", 62+(i % 4)*3, .2, .7), q, .35) for i, q in enumerate(np.arange(0, n, .5))]; c.out(M, -26, .05)
sec(A("rule")+.1, Z("rule"), -26.5, .9, 1); bed(A("where"), inX("f2", .45), (38, 45), -29); hitall(inX("f2", .5), (50, 56, 62, 65), .8)
c, n = cue(inX("f2", .6), A("burst")+.3, 168, .25, .5); [c.p(sub(.2, (26, 26, 29, 26, 31, 26, 29, 32)[i % 8], 1, 0, 3.2, .5), q, .5) for i, q in enumerate(np.arange(0, n-.1, .5))]
for x in np.arange(0, n-.1, 4): [x+q < n and c.p(kck(1), x+q, .8) for q in (0, 1.5, 2.5)]; [x+q < n and c.p(snr(1), x+q, .6) for q in (1, 3, 3.75)]; [x+q < n and c.p(hat(1), x+q, .16, .3) for q in np.arange(0, 4, .25)]
arps(c, 0, n, [(62, 65, 69, 74), (62, 65, 70, 74)], TR, .5, 8, .3); rise(c, max(0, n-6), n, .4); c.out(M, -21.5, .05)
heart_(A("hush")+.05, A("sit")+.1, 100, -25); shiverS(A("hush")+.1, Z("hush"), (74, 75), -30, .8)
sec(A("sit")+.5, inX("g4", .6), -24, 1.1, 1, 0, 1); shiverS(inX("g4", .62), A("fall")+.9, (69, 70, 73), -27, 2.)
bed(A("fall")+1.1, A("help")+.5, (38, 45), -30)
home(A("help")+.5, X("g8")+.66, 56, EP, -25, 16, EP, .18, .3, -12, 0, 1., None, .5, CM, .3)
c, n = cue(A("police")+.15, Z("police"), B, .35); loop(c, 0, n, .8, 1); day_(c, 0, n, [CH[1][:4], CH[2][:4]], .25); c.out(M, -25.5, .1)
home(A("home")+.1, Z("home")+.2, 60, VI, -21.5, 0, EP, .32, .45, 0, 0, 1., CE, .5)
home(A("why"), Z("both")+.1, 63, EP, -24.5, 0, EP, .22, .35, 0, .5, 1., None, .4)
sec(A("pass")+.05, Z("pass"), -25, .9, 1, .5); sec(A("next")+.05, Z("next"), -23.5, 1., 1); sec(A("end"), DUR-.05, -22.5, 1., 1, .6, 0, .4)
done(M)
