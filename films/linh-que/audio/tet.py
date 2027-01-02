"""tet.py — the Tết remix band, instrumental: lion-dance drums and cymbals, a festival shawm (kèn), bamboo flute with grace notes, đàn tranh, two-string fiddle, monochord,
over club low end (vinahouse) or a cha-cha-cha section. Every tune is written for the series; no existing song is quoted."""
from band import *
class C2(Cue):
    """a cue that can duck everything written so far under a kick: write tunes and chords, pump, then write drums"""
    def pump(s, a, e, depth=.62, every=1., tau=.13):
        t = np.arange(len(s.bus.b))/SR-s.o; q = t/s.b; on = (q >= a) & (q < e); ph = ((q-a) % every)*s.b; g = np.where(on, 1-depth*np.exp(-ph/tau), 1.); s.bus.b *= g[:, None]
# ———— melody instruments ————
@functools.lru_cache(None)
def ken(d, m, v=1., scoop=1.1):   # the shawm of a village festival: a loud nasal reed that slides up into the note and shakes
    n = int((d+.07)*SR); t = np.arange(n)/SR; p = m-scoop*np.exp(-t/.035)+.22*np.clip((t-.1)/.12, 0, 1)*np.sin(2*np.pi*6.4*t); ph = np.cumsum(mf(p))/SR; x = sum(np.sin(2*np.pi*k*ph)*a for k, a in ((1, .5), (2, .9), (3, 1.), (4, .8), (5, .62), (6, .4), (7, .3), (8, .2), (10, .1)))
    x = np.tanh(x*.55)+.03*bp(I.nz(n), 2000, 7000); return hp(lp(x, 6200), 500)*I.env(n, d, .012, .12, .78, .05)*v*.55
@functools.lru_cache(None)
def bau(d, m, v=1., frm=None, vib=.35):
    n = int((d+1.1)*SR); t = np.arange(n)/SR; fr = m-2 if frm is None else frm; p = m+(fr-m)*np.exp(-t/.055)+vib*np.clip((t-.22)/.3, 0, 1)*np.sin(2*np.pi*5.3*t)*np.exp(-t/3.5); ph = np.cumsum(mf(p))/SR
    x = np.sin(2*np.pi*ph)+.34*np.sin(4*np.pi*ph)*np.exp(-t/.9)+.16*np.sin(6*np.pi*ph)*np.exp(-t/.4)+.25*bp(I.nz(n), 1500, 5000)*np.exp(-t/.006); return x*np.clip(t/.004, 0, 1)*np.exp(-t/(1.5+d*.6))*np.clip((d+1.1-t)/.5, 0, 1)*v*.55
@functools.lru_cache(None)
def lead(d, m, v=1., cut=5200):   # the synth everybody knows from a wedding tent: seven saws, short filter
    n = int((d+.12)*SR); t = np.arange(n)/SR; x = sum(I.saw(I.osc(float(mf(m+dt)), n)+hash((m, k)) % 97/97) for k, dt in enumerate((-.19, -.11, -.05, 0, .06, .12, .2)))/4; return hp(I.sweeplp(x, 500+cut*np.exp(-t/.16)), 180)*I.env(n, d, .004, .16, .5, .09)*v
PENT = {}
def grace(m, sc): return max((x for o in range(-1, 2) for x in [s+12*(m//12+o) for s in sc] if x < m), default=m-2)
def tranh(c, q, m, d, g=.6, pan=-.15, orn=False, sc=(0, 2, 5, 7, 9)):
    if orn: c.p(note("dan_tranh", grace(m, sc), .12, .6), q-.1, g*.55, pan); c.p(note("dan_tranh", m, .12, .6), q-.05, g*.4, pan)
    c.p(note("dan_tranh", m, max(d*c.b, .5), .9), q, g, pan)
def sao(c, q, m, d, g=.4, pan=.2, orn=False, sc=(0, 2, 5, 7, 9)):
    if orn: c.p(note("flute", grace(m, sc), .07, .7), q-.12, g*.7, pan); c.p(note("flute", m, .06, .7), q-.05, g*.6, pan)
    c.p(note("flute", m, d*c.b*.98+.04, .8, .012), q, g, pan)
def play(c, a, e, TH, ins, g=.5, tr=0, sp=1., skip=0., L=32, sc=(0, 2, 5, 7, 9)):
    x = a
    while x < e-.15:
        for q, m, d in TH:
            q = (q-skip)*sp; d = d*sp
            if q < 0 or x+q > e-.12: continue
            dd = min(d, e-x-q); o = d >= .99*sp; mm = m+tr
            if ins == "tranh": tranh(c, x+q, mm, dd, g, -.15, o, sc)
            elif ins == "sao": sao(c, x+q, mm, dd, g, .2, o, sc)
            elif ins == "ken": c.p(ken(round(dd*c.b*.94, 3), mm), x+q, g, .08)
            elif ins == "lead": c.p(lead(round(dd*c.b*.9, 3), mm), x+q, g)
            elif ins == "bau": c.p(bau(round(dd*c.b, 3), mm), x+q, g, .05)
            elif ins == "erhu": c.p(note("erhu", mm, dd*c.b*1.04+.04, .75, .05), x+q, g, -.05)
            elif ins == "brass": c.p(I.brass(dd*c.b*.85, (mm, mm-12), 1, 4200), x+q, g)
            elif ins == "nylon": c.p(note("guitar_nylon", mm, dd*c.b+.9, .62), x+q, g, -.05)
            else: c.p(note(ins, mm, dd*c.b*(1.05 if ins not in ("upright", "marimba", "xylophone") else 1)+(.4 if ins == "upright" else .04), .72, .01 if ins in ("trumpet", "accordion", "clarinet", "piccolo") else 0), x+q, g, .1)
        x += (L-skip)*sp
def gliss(c, sec, sc, lo=62, up=True, g=.35, n=16, dt=.026): P = [x for x in range(lo, lo+40) if x % 12 in sc][:n]; P = P if up else P[::-1]; [c.at(note("dan_tranh", m, .7, .55+.02*i), sec+i*dt, g, -.4+.8*i/len(P)) for i, m in enumerate(P)]
# ———— the lion's drum ————
@functools.lru_cache(None)
def bigdrum(k=0, v=1.): x = I.tom((41, 45, 50)[k], 1.); y = np.asarray(S.hit("toms", ("low_mallet", "low_mallet", "high_mallet")[k], vel=.85, dur=.45), float); n = max(len(x), len(y)); return (np.pad(x, (0, n-len(x)))*.8+np.pad(y, (0, n-len(y)))*.7)*v
@functools.lru_cache(None)
def xap(long=False): return hp(np.asarray(S.hit("clash", "crash" if long else "short", vel=.8, dur=1.6 if long else .2), float), 700)
LION = [(0, 0, 1), (.5, 1, .55), (.75, 1, .55), (1, 0, .9), (1.5, 2, .7), (2, 0, 1), (2.25, 1, .5), (2.5, 1, .6), (2.75, 1, .5), (3, 2, .9), (3.5, 2, .7)]
def lion(c, a, e, g=.5, cym=.3, wood=.35):
    x = a
    while x < e-1e-6:
        for q, k, v in LION:
            if x+q < e: c.p(bigdrum(k), x+q, g*v, .15)
        for q in (.5, 1.5, 2.5, 3.5):
            if cym and x+q < e: c.p(xap(), x+q, cym, -.25)
        for q in (0, .75, 1.5, 2.5, 3.25):
            if wood and x+q < e: c.p(I.wood(88), x+q, wood*.6, -.35)
        x += 4
def drumroll(c, a, e, g0=.15, g1=.7): n = max(1, int((e-a)*4)); [c.p(bigdrum((0, 1, 2, 1)[i % 4]), a+i*.25, g0+(g1-g0)*i/n, .1) for i in range(n)]
# ———— vinahouse ————
@functools.lru_cache(None)
def hardkick(m=29): t = T(.3); return np.tanh(1.9*np.sin(2*np.pi*np.cumsum(float(mf(m))+190*np.exp(-t/.02))/SR)*np.exp(-t/.12))*.9+.4*hp(I.nz(len(t)), 2500)*np.exp(-t/.004)     # tuned to the root
@functools.lru_cache(None)
def donk(d, m, v=1.):   # the rubber bass between the kicks
    n = int((d+.05)*SR); t = np.arange(n)/SR; f = mf(m)*(1+.9*np.exp(-t/.014)); p = np.cumsum(f)/SR; x = np.sin(2*np.pi*p+1.7*np.sin(2*np.pi*p)*np.exp(-t/.06))+.35*I.saw(p); return np.tanh(lp(x, 1900)*1.5)*I.env(n, d, .003, .09, .5, .04)*v*.7
def vina(c, a, e, ch, g=1., clap=.6, hats=.28, bass=.55, kick=1., root=29):
    for q in np.arange(a, e-1e-6, 1):
        if kick: c.p(hardkick(root), q, .68*g*kick)
        c.p(hat(1, True), q+.5, hats*g, .2)
        for k in (.25, .75): c.p(hat(1), q+k, hats*.45*g, -.2)
        r = ch[int((q-a)//4) % len(ch)][0]; r = r-12 if r > 43 else r
        for k, o, v in ((.25, 0, .55), (.5, 0, 1.), (.75, 12, .8)):
            if q+k < e: c.p(donk(round(.2*c.b, 3), r+o), q+k, bass*g*v)
    for q in np.arange(a+1, e-1e-6, 2): c.p(I.clap(1), q, clap*g); c.p(I.snare(1), q, clap*.35*g)
def pads(c, a, e, ch, g=.2, tr=0, step=4, v=.6, att=.2):
    for i in range(int((e-a)/step)+1):
        if a+i*step < e-.3: [c.p(note("cellos" if m < 55 else "violas" if m < 62 else "violins", m, min(step, e-a-i*step)*c.b*1.08, v, att), a+i*step, g, -.3+.2*j) for j, m in enumerate([x+tr for x in ch[i % len(ch)]])]
def stabs(c, a, e, ch, g=.16, tr=0, pat=(.5, 1.5, 2.25, 3.5)):
    for x in np.arange(a, e-1e-6, 4):
        for q in pat:
            if x+q < e: [c.p(lead(round(.16*c.b, 3), m+12+tr), x+q, g, .2) for m in ch[int((x-a)//4) % len(ch)][1:]]
def build(c, sec, d, g=.4): c.at(riser(d, 260, 9500), sec, g); n = 16; [c.at(I.snare(1), sec+d*(1-(1-i/n)**1.0)*1., (.08+.3*i/n)*g*2) for i in range(n)]
# ———— cha-cha-cha ————
@functools.lru_cache(None)
def guiro(long=True): d = .2 if long else .09; t = T(d); return bp(I.nz(len(t)), 2200, 7500)*(np.sin(2*np.pi*(34 if long else 40)*t*(1+.8*t/d)) > .1)*np.sin(np.pi*np.clip(t/d, 0, 1))**.5
def hitc(n, v=.8): return hit("conga", n, v, .5)
def cha(c, a, e, ch, g=1., kick=.75, cow=.34, conga=.6, bass=.75, gui=.3, chacha=.5):
    x = a
    while x < e-1e-6:
        r = ch[int((x-a)//4) % len(ch)][0]; r = r-12 if r > 43 else r
        for q in (0, 1, 2, 3):
            if x+q < e: c.p(I.kick(1), x+q, kick*g*(1 if q % 2 == 0 else .75)); c.p(hit("cowbell", None, .7, .25), x+q, cow*g*(1 if q % 2 == 0 else .6), .3); c.p(guiro(True), x+q, gui*g, -.3)
            for k in (.5, .75):
                if x+q+k < e: c.p(guiro(False), x+q+k, gui*.7*g, -.3)
        for q, n, v in ((.5, "muted", .5), (1, "quinto", .9), (1.5, "muted", .5), (2, "conga", .5), (2.5, "muted", .5), (3, "tumba", .9), (3.5, "tumba", .9)):
            if x+q < e: c.p(hitc(n, v), x+q, conga*g, .2)
        for q in (3, 3.5, 4):       # cha, cha, cha
            if x+q < e: c.p(hit("claves", None, .8, .2), x+q, chacha*g*.6, -.1); c.p(I.brush(.8, .09), x+q, chacha*g*.5, .1)
        for q, o, d in ((0, 0, .9), (1.5, 7, .45), (2, 12, .9), (3, 7, .45), (3.5, 0 if False else 5, .4)):
            if x+q < e: c.p(note("electric_bass", r+o if r+o < 55 else r+o-12, d*c.b, .85), x+q, bass*g); c.p(sub(max(.12, d*c.b*.8), r+o-(12 if r+o > 44 else 0), .8, 0, 1.6, .25), x+q, bass*.4*g)
        x += 4
def montuno(c, a, e, ch, ins="accordion", g=.2, tr=0):
    for x in np.arange(a, e-1e-6, 4):
        k = ch[int((x-a)//4) % len(ch)][1:]
        for q in (.5, 1.5, 2.5, 3, 3.5):
            if x+q < e: [c.p(note(ins, m+12+tr, .16 if q != 3.5 else .3, .75), x+q, g, .25) for m in k]
def horns(c, q, ms, g=.35, d=.22): [c.p(note("trumpet", m, d, .9), q, g, .25) for m in ms]; c.p(I.brass(d, [m-12 for m in ms], 1, 4200), q, g*.8, .1); c.p(note("trombone", ms[0]-12, d, .9), q, g*.7)
