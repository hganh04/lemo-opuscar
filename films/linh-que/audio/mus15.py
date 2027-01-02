"""mus15.py — what the scores of episodes 15 to 20 share: a cue from shot to shot, walking and sliding basses, drum kits, a mafia tremolo, an organ that can be played fast. FILM=<episode folder>"""
from mus import *
U = lambda i, v=.8, a=0.: (lambda m, d: note(i, m, d+.05, v, a))
P_ = lambda i, v=.8: (lambda m, d: pl(i, m, d, v))
def cue(a, b, bpm, wet=.22, tau=.6): c = Cue(N, a, b, bpm, wet, tau); return c, c.n
def trem(i="nylon_guitar", v=.7, r=11.): return lambda m, d: sum_at([(k/r, pl(i, m, .16, v*(.75+.25*(k % 2)))) for k in range(max(1, int(d*r)))], d+.2)
def sum_at(xs, d):
    n = int(d*SR)+SR//4; y = np.zeros(n)
    for t, x in xs: a = int(t*SR); x = x[:max(0, n-a)]; y[a:a+len(x)] += x
    return y
def kck(v=1., m=36, tau=.16): t = T(.4); f = float(mf(m)); return (np.sin(2*np.pi*np.cumsum(f+130*np.exp(-t/.028))/SR)*np.exp(-t/tau)+.25*hp(I.nz(len(t)), 2000)*np.exp(-t/.003))*v
def hkick(v=1.): t = T(.34); return np.tanh(3.6*np.sin(2*np.pi*np.cumsum(48+210*np.exp(-t/.022))/SR)*np.exp(-t/.13))*v*.9   # hard techno
def snr(v=1.): return I.snare(v)
def four(c, a, e, g=1., clap=.5, hats=.3, k=kck):
    for q in np.arange(a, e-.01, 1): c.p(k(1), q, .95*g); hats and q+.5 < e and c.p(hat(1, True), q+.5, .22*g*hats*3, .2)
    for q in np.arange(a+1, e-.01, 2): clap and c.p(I.clap(1), q, clap*g)
    for q in np.arange(a, e-.01, .25): hats and c.p(hat(1), q, (.12 if q % .5 else .2)*g*hats, .3)
def swing(c, a, e, g=1., back=1):   # a brushed kit that leans
    for x in np.arange(a, e-.01, 1):
        c.p(hat(1), x, .16*g, .25); x+.66 < e and c.p(hat(1), x+.66, .1*g, .25)
        if int(round(x-a)) % 2 == 0: c.p(kck(.8), x, .6*g)
        elif back: c.p(snr(.6), x, .4*g); c.p(I.brush(1, .2), x, .35*g)
def drill(c, a, e, g=1., k8=None):   # 3-3-2 hats, late snare, sliding 808
    for x in np.arange(a, e-.01, 4):
        for q in (0, .75, 1.5, 2.25, 3, 3.5): x+q < e and c.p(hat(1), x+q, .22*g, .25)
        for i in range(3): x+2.25+i/6 < e and c.p(hat(1), x+2.25+i/6, .15*g, -.2)
        for q in (1.5, 3.25): x+q < e and (c.p(I.clap(1), x+q, .5*g), c.p(snr(.8), x+q, .35*g))
        for q in (0, 1.25, 2.5): x+q < e and c.p(kck(1), x+q, .8*g)
    if k8:
        for x in np.arange(a, e-.01, 4*len(k8)):
            for i, r in enumerate(k8):
                for q, d, s in ((0, 1.1, 0), (1.25, 1., 0), (2.5, .7, 7), (3.25, .6, -5)): x+i*4+q < e and c.p(sub(d*c.b, r, 1, s, 2.6, .5), x+i*4+q, .7*g)
def bassl(c, a, e, roots, pat=(0, 1.5, 3), f=None, L=4, g=.6, up=(0, 7, 12)):
    f = f or U("jazz_bass", .85)
    for i, x in enumerate(np.arange(a, e-.01, L)):
        r = roots[i % len(roots)]
        for j, q in enumerate(pat): x+q < e-.05 and c.p(f(r+up[j % len(up)], .8*c.b), x+q, g)
def pads(c, a, e, ch, L=4, g=.3, ins=("cellos", "violas", "violins"), v=.55, att=.25, up=0):
    for i, x in enumerate(np.arange(a, e-.05, L)):
        for j, m in enumerate(ch[i % len(ch)]): d = min(L, e-x)*c.b*1.04; c.p(note(ins[min(j, len(ins)-1)], m+up, d, v, att), x, g, -.3+.3*j)
def arps(c, a, e, ch, f, step=.5, L=4, g=.4, pat=(0, 1, 2, 3, 2, 1), up=0, pan=0.):
    for k, x in enumerate(np.arange(a, e-.05, step)): h = ch[int((x-a)//L) % len(ch)]; i = pat[k % len(pat)]; c.p(f(h[i % len(h)]+12*(i//len(h))+up, step*c.b*1.6), x, g*(1 if k % 2 == 0 else .75), pan)
def stab(c, q, ms, g=.6, d=.35, op=3800): c.p(I.brass(d, ms, 1, op), q, g); c.p(I.timp(min(ms)-24 if min(ms) > 50 else min(ms)-12), q, g*.9)
def rise(c, a, e, g=.35): c.p(riser((e-a)*c.b, 260, 8500), a, g)
def hitall(t, ms, g=.9, d=.5):   # one orchestral hit, outside any cue
    c = Cue(N, max(0, t), min(DUR, t+1.6), 60, .5, .9); c.at(I.brass(d, ms, 1, 4200), 0, g); c.at(I.timp(min(ms)-12), 0, g); c.at(note("tubular_bells", ms[-1]+12, 1.2, .8), 0, .3*g); c.at(xcrash(.6, 1.4), 0, .35*g); c.out(M, -16, .3)
def drone(a, b, m=38, lv=-30, up=(0, 7), cut=420):
    if b-a < .15: return
    c = Cue(N, a, b, 60, .5, 1.2); c.at(I.pad(b-a, [m+u for u in up], 1, cut, min(.6, (b-a)/3)), 0, .8); c.out(M, lv, .3)
def shiverS(a, b, ms, lv=-24, rise_=0):   # strings that know something
    if b-a < .15: return
    c = Cue(N, a, b, 60, .5, 1.); c.at(I.trem(b-a, ms, 1, rise_, 3000, 12), 0, .7); [c.at(note("violins_trem", m, b-a, .6, .3), 0, .4, -.3+.3*i) for i, m in enumerate(ms)]; c.out(M, lv, .15)
wood = I.wood
vv = lambda k: V[k]
inX = lambda k, u: V[k]+D[k]*u
