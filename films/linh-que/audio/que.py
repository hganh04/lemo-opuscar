"""que.py — the music of the season "Đồng bào" (episodes 15 to 20, second writing). One melody of eight bars, "khúc quê", written for it: D pentatonic. Every episode has its own band and its own
speed for the joke, and comes home to this melody when somebody is loved: guitar for the father (15), electric piano for the friends (16), monochord for the mother (17), piano in three for the teacher (18),
bamboo flute for the alley (19), everybody for the country (20). FILM=<episode folder>"""
from mus15 import *
import tet
from tet import bau, lead, ken, bigdrum, xap, gliss, grace
QUE = [(0, 74, 1.5), (1.5, 78, .5), (2, 81, 2), (4, 83, 1), (5, 81, .5), (5.5, 78, .5), (6, 76, 2), (8, 74, 1), (9, 76, .5), (9.5, 78, 1.5), (11, 81, 1), (12, 78, 1), (13, 76, 1), (14, 74, 2),
       (16, 81, 1.5), (17.5, 83, .5), (18, 86, 2), (20, 83, 1), (21, 81, .5), (21.5, 78, .5), (22, 81, 2), (24, 78, 1), (25, 76, .5), (25.5, 74, 1.5), (27, 71, 1), (28, 76, 1.5), (29.5, 78, .5), (30, 74, 2)]
CD = [(38, 57, 62, 66), (43, 59, 62, 67), (47, 59, 62, 66), (45, 57, 61, 64)]                 # D  G  Bm  A
CM = [(47, 62, 66, 71), (43, 59, 62, 67), (38, 57, 62, 66), (45, 57, 61, 64)]                 # Bm G  D  A: the same house with the lamp off
USEDI.update(("dan_tranh", "flute"))
def ep(d, m, v=.6):   # an electric piano with some glass in it
    n = int((d+1.1)*SR); t = np.arange(n)/SR; f = float(mf(m)); return (np.sin(2*np.pi*f*t+np.sin(2*np.pi*14*f*t)*np.exp(-t/.05)*.8*v)*np.exp(-t/1.5)+.4*np.sin(2*np.pi*f*t+1.2*np.exp(-t/.6)*np.sin(2*np.pi*f*1.003*t))*np.exp(-t/2.))*np.clip(t/.002, 0, 1)*np.clip((d+1.1-t)/.6, 0, 1)*v*.6*(1+.05*np.sin(2*np.pi*4.6*t))
NY = lambda m, d: note("guitar_nylon", m, max(d, .4)+.8, .62)
EP = lambda m, d: ep(d, m)
PI_ = lambda m, d: note("upright", m, max(d, .4)+.6, .62)
MB = lambda m, d: mbox(m, d, .8)
BAU = lambda m, d: bau(round(max(d, .3), 3), m-12)
SAO = lambda m, d: note("flute", m, d+.04, .8, .012)
TR = lambda m, d: note("dan_tranh", m, max(d, .5), .85)
ACC = lambda m, d: note("accordion", m, d+.03, .7, .01)
VI = lambda m, d: note("violins", m, d*1.05, .62, .12)
CE = lambda m, d: note("cellos", m, d*1.05, .7, .1)
HO = lambda m, d: note("french_horn", m, d*1.03, .75, .05)
HM = lambda m, d: note("accordion", m, d+.02, .5, .03)
def khuc(c, a, e, f, g=.5, tp=0, sp=1., q0=0., q1=32., pan=0., orn=0):   # the melody, from its beat q0 to q1; sp 2: twice as wide
    x = a
    while x < e-.3:
        for q, m, d in QUE:
            if not q0 <= q < q1: continue
            y = x+(q-q0)*sp
            if y < e-.2: orn and d >= 1.5 and c.p(f(grace(m+tp, (2, 4, 6, 9, 11)), .09), y-.1, g*.5, pan); c.p(f(m+tp, min(d*sp, e-y)*c.b), y, g, pan)
        x += (q1-q0)*sp
def gay(c, a, e, ch=CD, f=NY, g=.4, step=.5, L=4, pan=-.12, up=0):   # broken chords of a ballad
    for i, q in enumerate(np.arange(a, e-.1, step)): k = ch[int((q-a)//L) % len(ch)]; m = (k[0]+12, k[1], k[2], k[3], k[2]+12, k[3], k[2], k[1])[i % 8]; c.p(f(m+up, step*2*c.b), q, g*(1 if i % 8 == 0 else .7), pan)
def day_(c, a, e, ch=CD, g=.22, L=4, v=.5, att=.4, up=0): pads(c, a, e, [x[1:] for x in ch], L, g, ("cellos", "violas", "violins"), v, att, up)
def tr(c, a, e, ch=CD, g=.5, L=4, f=None): f = f or U("contrabass", .8); [c.p(f(ch[i % len(ch)][0], min(L, e-x)*c.b*.98), x, g) for i, x in enumerate(np.arange(a, e-.2, L))]
def chai(c, a, e, g=1.):   # brushes, soft kick
    for x in np.arange(a, e-.01, 4):
        for q, v in ((0, .6), (2.5, .4)): x+q < e and c.p(kck(.7), x+q, v*g)
        for q in (1, 3): x+q < e and (c.p(I.brush(1, .2), x+q, .45*g), c.p(snr(.35), x+q, .2*g))
        for q in np.arange(0, 4, .5): x+q < e and c.p(hat(1), x+q, .09*g, .25)
def home(a, b, bpm=66, lead_=NY, lv=-22, q0=0., gtr=NY, strings=.2, low=.35, tp=0, drums=0, sp=1., second=None, wet=.45, ch=CD, pick=.34, q1=32., gl=.55):   # the scene in which somebody is loved
    if b-a < .6: return
    c = Cue(N, a, b, bpm, wet, .9); n = c.n; gay(c, 0, n, ch, gtr, pick); strings and day_(c, 0, n, ch, strings); low and tr(c, 0, n, ch, low); khuc(c, 0, n, lead_, gl, tp, sp, q0, q1, .08, 1)
    if second: khuc(c, 0, n, second, gl*.6, tp-12, sp, q0, q1, -.2)
    if drums: chai(c, 0, n, drums)
    c.out(M, lv, .25)
def bed(a, b, ch=(50, 57), lv=-30, cut=420): drone(a, b, ch[0], lv, (0, ch[1]-ch[0]), cut)
def nhip(t, k=0, g=.9): c = Cue(N, max(0, t), min(DUR, t+1.5), 60, .4, .8); c.at(bigdrum(k), 0, g); c.out(M, -15, .3)   # one stroke of a big drum
def heart_(a, b, bpm=70, lv=-26): c = Cue(N, a, b, bpm, .1, .3); [(c.p(kck(.8, 30, .2), q, .9), c.p(kck(.6, 30, .16), q+.28, .6)) for q in np.arange(0, c.n-.4, 1)]; c.out(M, lv, .1)
