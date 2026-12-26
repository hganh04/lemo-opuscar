"""Original score of episode 13 -> out/score.wav. Nu-disco for Tết at 118, D major pentatonic, no words: four on the floor, octave bass, clavinet plucks, đàn tranh on the hook, flute, violins, lion-dance rims.
Yên's own notes (episode 9) sit inside the hook, bars 3-4; at the mirror they are alone, on an upright and a monochord; at the bow they get the beat; when she leaves they lose it, one player after another."""
import json
from band import *
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
B = 118; b = 60/B
HOOK = [(0, 78, .5), (.75, 81, .5), (1.5, 83, .75), (2.5, 81, .4), (3, 78, .5), (3.5, 76, .5), (4, 78, .75), (5, 74, .5), (5.5, 76, .5), (6, 78, .5), (6.5, 81, 1.2),
        (8, 81, .5), (8.5, 83, .5), (9, 86, 1.), (10, 83, .5), (10.5, 81, .75), (11.5, 78, .5), (12, 76, .75), (12.75, 74, .5), (13.5, 76, .5), (14, 74, 1.5)]
YEN = [(0, 69, 1), (1, 71, .5), (1.5, 74, 1.5), (3, 71, 1), (4, 69, 1.5), (5.5, 66, .5), (6, 64, 2), (8, 62, 1), (9, 64, .5), (9.5, 66, 1.5), (11, 69, 1), (12, 71, 1.5), (13.5, 69, .5), (14, 66, 2)]
CH = [(43, 62, 67, 71), (45, 61, 64, 69), (42, 61, 66, 69), (47, 62, 66, 71)]; CD = [(38, 62, 66, 69), (47, 62, 66, 71), (43, 62, 67, 71), (45, 61, 64, 69)]
def clav(d, m, v=1.): n = int((d+.08)*SR); t = np.arange(n)/SR; f = float(mf(m)); return I.sweeplp(I.saw(f*t)+.6*np.sign(np.sin(2*np.pi*f*t)), 500+4800*np.exp(-t/.05))*np.clip(t/.002, 0, 1)*np.exp(-t/.13)*np.clip((d+.08-t)/.05, 0, 1)*v*.3
def fbass(d, m, v=1.): n = int((d+.05)*SR); t = np.arange(n)/SR; f = float(mf(m)); x = I.saw(f*t)*.7+np.sin(2*np.pi*f*t); return np.tanh(I.sweeplp(x, 260+1500*np.exp(-t/.06))*1.2)*np.clip(t/.004, 0, 1)*np.clip((d+.05-t)/.04, 0, 1)*v*.62
def bau(d, m, v=1., bend=-2):
    n = int((d+.5)*SR); t = np.arange(n)/SR; f = float(mf(m))*2**((bend*np.exp(-t/.07)+.22*np.sin(2*np.pi*5.2*t)*np.clip((t-.25)/.3, 0, 1))/12); p = 2*np.pi*np.cumsum(f)/SR; return (np.sin(p)+.32*np.sin(2*p)*np.exp(-t/.5)+.12*np.sin(3*p)*np.exp(-t/.25))*np.clip(t/.012, 0, 1)*np.exp(-t/(.6+d*.7))*np.clip((d+.5-t)/.35, 0, 1)*v*.55
def tr(d, m, v=.75): return note("dan_tranh", m, max(d, .5), v)
def tkick(m, v=1.):   # a kick that lands on the root of the chord, so that it is in tune with the bass
    t = T(.36); m = m-12 if m > 45 else m; m = m+12 if m < 30 else m; f = float(mf(m)); return (np.sin(2*np.pi*np.cumsum(f+95*np.exp(-t/.032))/SR)*np.exp(-t/.16)+.3*hp(I.nz(len(t)), 2000)*np.exp(-t/.003))*v
def drums(c, a, e, g=1., kick=1., clap=1., hats=1., lion=1., ch=None):
    ch = ch or CH
    for q in np.arange(a, e-.01, 1): kick and c.p(tkick(ch[int((q-a)//4) % 4][0]), q, .95*g*kick); hats and c.p(hat(1, True), q+.5, .24*g*hats, .15) if q+.5 < e else 0
    for q in np.arange(a+1, e-.01, 2): clap and c.p(I.clap(1), q, .55*g*clap, .05); clap and c.p(I.snare(.6), q, .3*g*clap)
    for q in np.arange(a, e-.01, .25): hats and c.p(hat(1), q, (.07 if q % .5 else .1)*g*hats, .25)
    for x in np.arange(a, e-.01, 4):      # the lion's drummer plays the rim
        for q in (.75, 1.5, 2.75, 3.25, 3.5): lion and x+q < e and c.p(I.wood(79 if q < 3 else 74), x+q, .3*g*lion, -.35)
        for q in (3.5, 3.75): lion and x+q < e and c.p(I.tom(50, 1), x+q, .4*g*lion, -.2)
def bassl(c, a, e, g=.7, ch=CH, off=0):
    for i in range(int(np.ceil((e-a)/4))):
        r = ch[(i+off) % 4][0]-(12 if ch[(i+off) % 4][0] > 45 else 0)
        for q, m, d in ((0, 0, .4), (.5, 12, .3), (1, 0, .4), (1.5, 12, .3), (2, 0, .4), (2.5, 12, .25), (2.75, 7, .2), (3, 0, .3), (3.5, 12, .3)):
            if a+i*4+q < e-.05: c.p(fbass(d*c.b, r+m), a+i*4+q, g)
def comp_(c, a, e, g=.3, ch=CH, off=0, ins=clav):
    for i in range(int(np.ceil((e-a)/4))):
        for q in (.5, .75, 1.5, 2.25, 2.5, 3.5):
            if a+i*4+q < e-.05: [c.p(ins(.18, m), a+i*4+q, g, .25) for m in ch[(i+off) % 4][1:]]
def pads(c, a, e, g=.2, ch=CH, off=0, v=.6, att=.2, up=12):
    for i in range(int(np.ceil((e-a)/4))):
        if a+i*4 < e-.2: [c.p(note("violas" if m+up < 72 else "violins", m+up, min(4, e-a-i*4)*c.b*1.05, v, att), a+i*4, g, -.3+.3*j) for j, m in enumerate(ch[(i+off) % 4][1:])]
def tune(c, a, e, T_=HOOK, ins=tr, g=.5, tp=0, sp=1., skip=0, pan=0.):
    x = a
    while x < e-.2:
        for q, m, d in T_:
            q = (q-skip)*sp
            if q < 0 or x+q > e-.15: continue
            c.p(ins(min(d*sp, e-x-q)*c.b, m+tp), x+q, g, pan)
        x += (16-skip)*sp
S_ = lambda i, v=.75, a=0.: (lambda d, m: note(i, m, d+.05, v, a))
def full(c, a, e, g=1., off=0, lead=True, ch=CH): drums(c, a, e, g, ch=ch); bassl(c, a, e, .7*g, ch, off); comp_(c, a, e, .3*g, ch, off); pads(c, a, e, .17*g, ch, off); lead and (tune(c, a, e, HOOK, tr, .62*g), tune(c, a, e, HOOK, S_("flute", .7), .24*g, 0, pan=.2))
def fall(c, sec, g=.35, up=False): P_ = [62, 64, 66, 69, 71, 74, 76, 78, 81, 83, 86, 88, 90]; P_ = P_ if up else P_[::-1]; [c.at(tr(.7, m, .6), sec+i*.03, g, -.4+.06*i) for i, m in enumerate(P_)]
# 0 · "Thầy có người yêu rồi!": straight in, then the floor holds back for the evidence
c = Cue(N, 0, A("hello")+.1, B, .16, .35); n = c.n; k0 = (X("b5", .42)-c.t0)/b; kw = (V["b4"]-.05-c.t0)/b; c.at(hit("clash", None, .8, 1.6), .02, .35); fall(c, .02, .4, True); drums(c, 0, kw, .85); bassl(c, 0, kw, .65); tune(c, 0, kw, HOOK, tr, .5); bassl(c, kw, k0, .5); [c.p(I.wood(79), q, .25, -.3) for q in np.arange(np.ceil(kw), k0, 1)]; [c.p(note("violins_pizz", m, .2, .7), q+j, .3, .2) for q in np.arange(np.ceil(kw), k0-2, 4) for j, m in ((.5, 74), (1.5, 78), (2.5, 81))]; full(c, k0, n, 1.); c.at(hit("clash", None, .8, 1.6), k0*b, .3); c.out(M, -22.5, .02)
# 1 · a child talks to nobody: a clock of plucks, no floor under it
c = Cue(N, A("hello")+.2, A("through")+1.5, B, .3, .6); n = c.n; bassl(c, 4, n, .4); [c.p(clav(.2, m), q+j, .34, .2) for q in np.arange(0, n-.3, 2) for j, m in ((0, 78), (.75, 81), (1.5, 83))]; [c.p(I.wood(79), q, .22, -.3) for q in np.arange(1, n, 2)]; tune(c, 4, n, HOOK, S_("glockenspiel", .5), .16); c.at(riser(1.1, 400, 8000), c.t1-c.t0-1.12, .3); c.out(M, -25.5, .02)
# through the lens: air, two of her notes
c = Cue(N, A("through")+1.6, A("ghost")+.2, 60, .8, 2.); d = c.t1-c.t0; [c.at(bau(1., m), s_, .5) for s_, m in ((.35, 69), (.8, 71))]; c.at(note("violins_trem", 81, d, .4, .3), 0, .1); c.out(M, -29, .3)
# 2 · a ghost?
c = Cue(N, V["b2"]-.05, X("b3", .5), B, .2, .5); n = c.n; bassl(c, 0, n, .45); [c.p(I.wood(74), q, .25, -.3) for q in np.arange(.5, n, 1)]; [c.p(note("violins_pizz", m, .25, .7), q, .32, .2) for q, m in ((1, 74), (1.5, 76), (3, 73), (5, 74), (5.5, 78), (7, 73)) if q < n]; c.out(M, -27, .1)
c = Cue(N, X("b3", .45), A("slide")+.2, 60, .8, 2.); d = c.t1-c.t0; c.at(note("upright", 69, 2., .4), .1, .5); c.at(note("upright", 66, 2.2, .38), .75, .5); c.at(note("violas", 59, d, .35, .4), 0, .18); c.out(M, -28.5, .5)
# 3 · the notebook, one em at a time: the beat adds a part with every year
c = Cue(N, A("slide")+.3, A("disco"), B, .16, .35); n = c.n; k1, k2, k3, k4 = [(x-c.t0)/c.b for x in (V["c1"], X("c1", .42), V["c2"], X("c3", .45))]
[c.p(tkick(43), q, .8) for q in np.arange(0, k3, 1)]; [c.p(note("violins_pizz", m, .2, .7), q+j, .28, .2) for q in np.arange(0, k3-1, 4) for j, m in ((1.5, 71), (2.5, 74), (3, 73))]; bassl(c, k1, k3-.3, .5); [c.p(hat(1, True), q+.5, .2, .2) for q in np.arange(np.ceil(k2), k3-.5, 1)]; drums(c, k3, n, .85); bassl(c, k3, n, .65); comp_(c, k3, n, .3); [c.p(I.snare(1), q, .12+.35*(q-k4)/max(.1, n-k4)) for q in np.arange(k4, n, .25)]; c.at(riser(1.1, 400, 9000), (n-.02)*c.b-1.1, .35); c.out(M, -24, .01)
# 4 · thirty-one girlfriends: everybody on the floor
c = Cue(N, A("disco"), Z("disco"), B, .16, .35); n = c.n; full(c, 0, n, 1.); tune(c, 0, n, HOOK, S_("violins", .85), .3, 0); [c.at(I.brass(.16, ms, 1, 4200), q*b, .35) for q, ms in ((0, (67, 71, 74)), (.75, (67, 71, 74)), (4, (69, 73, 76)), (4.75, (69, 73, 76)), (7.5, (69, 73, 76)))]; c.at(hit("clash", None, .9, 2.), 0, .4); fall(c, 0, .4); c.out(M, -19.3, .003)
# 5 · caught: the needle is off; a bass that pretends not to be there
c = Cue(N, A("caught")+.75, V["d2"]-.1, B, .25, .6); n = c.n; [c.p(note("jazz_bass", m, .4, .8), q, .7) for x in np.arange(0, n, 8) for q, m in ((x, 38), (x+1.5, 38), (x+2, 41), (x+3.5, 42), (x+4, 33), (x+5.5, 33), (x+6, 35), (x+7, 37)) if q < n-.2]; [c.p(I.wood(79), q, .18, .3) for q in np.arange(1, n, 2)]; c.out(M, -27.5, .05)
c = Cue(N, V["d2"]-.1, A("quiz"), B, .18, .4); n = c.n; k = (X("d2", .3)-c.t0)/b; bassl(c, 0, k, .45); drums(c, k, n, .5, lion=.7); bassl(c, k, n, .5); comp_(c, k, n, .28); tune(c, k, n, HOOK, S_("kalimba", .7), .4); c.out(M, -25.5, .03)
# 6 · five seconds
q0 = A("quiz"); go = X("q1")+.15; c = Cue(N, q0, Z("quiz"), B, .12); gg = (go-q0)/b; drums(c, 0, gg-1, .5); bassl(c, 0, gg-1, .5)
for i in range(5): t_ = go-q0+i; m = 74+(0, 2, 4, 7, 9)[i]; c.at(tkick(38+(0, 2, 4, 7, 9)[i]), t_, .8); c.at(I.clap(1), t_+.5, .4); c.at(tr(.5, m), t_, .6); c.at(tr(.4, m+12), t_+.5, .35); c.at(fbass(.35, 38+(0, 2, 4, 7, 9)[i]), t_, .6); [c.at(hat(1), t_+j*(.25 if i < 3 else .125), .12+.03*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .3); c.out(M, -22.8, .03)
c = Cue(N, A("rule"), A("whoem")-.02, B, .18, .4); n = c.n; drums(c, 0, n, .55); bassl(c, 0, n, .5); comp_(c, 0, n, .28); tune(c, 0, n, HOOK, tr, .45); c.out(M, -25, .1)
# 7 · whose receipts: a slow build out of one note
c = Cue(N, X("e1")+.1, V["e2"], 60, .4, 1.); d = c.t1-c.t0; c.at(note("violins_trem", 74, d, .4), 0, .15); c.at(note("contrabass", 35, d, .5, .4), 0, .3); c.out(M, -30, .2)
c = Cue(N, V["e2"], A("crowd"), B, .25, .6); n = c.n; [c.p(tkick(CH[int(q//4) % 4][0]), q, .6) for q in np.arange(0, n, 1)]; bassl(c, 0, n, .5, CH); pads(c, 0, n, .22, CH, 0, .6, .5); [c.p(I.snare(1), q, .06+.32*(q-(n-5))/5) for q in np.arange(max(0, n-5), n, .25)]; c.at(riser(1.6, 300, 9000), n*b-1.62, .35); c.out(M, -25.5, .01)
c = Cue(N, A("crowd"), V["f1"]-.15, B, .18, .4); n = c.n; full(c, 0, n, 1.); tune(c, 0, n, HOOK, S_("violins", .85), .34); c.at(hit("clash", None, .9, 2.), 0, .4); fall(c, 0, .4, True); c.out(M, -21, .02)
# 8 · not he: 1996
c = Cue(N, X("f1", .45), A("past"), 60, .6, 1.4); d = c.t1-c.t0; c.at(note("upright", 47, 2., .45), 0, .5); c.at(note("upright", 66, 2., .45), .5, .5); c.at(note("violas", 62, d, .35, .4), 0, .15); c.out(M, -28, .5)
c = Cue(N, A("past")+.1, A("here"), 76, .6, 1.5); n = c.n; [c.p(note("upright", m, 1.6, .45), q, .55) for i in range(int(n//4)+1) for q, m in ((i*4, CD[i % 4][0]), (i*4+1, CD[i % 4][1]), (i*4+2, CD[i % 4][2]), (i*4+3, CD[i % 4][3])) if q < n-.4]; [c.p(note("clarinet", m, d_*c.b, .5, .08), q, .26) for q, m, d_ in ((2, 69, 1), (3, 71, .5), (3.5, 74, 2), (8, 71, 1), (9, 69, 1.5), (12, 66, 2)) if q+d_ < n]; c.at(note("cellos", 50, c.t1-c.t0-1, .35, 1.), .8, .14); c.out(M, -26.5, .6)
# 9 · "chị này nè": a pulse, then nothing for four seconds
c = Cue(N, A("here")+.2, X("g1", .45), B, .2, .4); n = c.n; [c.p(note("violins_pizz", m, .2, .7), q, .35) for q, m in ((0, 74), (1, 76), (2, 78), (3, 81), (4, 83)) if q < n]; bassl(c, 0, n, .4); c.out(M, -27.5, .03)
c = Cue(N, A("halves")+.2, A("mirror")+.2, 60, .7, 1.8); d = c.t1-c.t0; c.at(note("violins", 81, d-.4, .3, 1.2), .3, .12); [c.at(note("upright", m, 2.4, .42), s_, .6) for s_, m in ((.3, 62), (1.4, 66), (2.45, 69), (2.45, 50), (2.45, 74))]; c.out(M, -26.5, .5)
# 10 · her notes, alone
p0 = X("g2")+.35; c = Cue(N, p0, A("share")+.2, 72, .75, 2.); n = c.n; tune(c, .4, n, YEN, lambda d, m: bau(d, m), .6); tune(c, .4, n, YEN, lambda d, m: note("upright", m-12, d+.6, .42), .4); [c.p(note("cellos", m, 4*c.b, .4, .6), q, .16) for q, m in ((.4, 50), (4.4, 47), (8.4, 43)) if q < n-1]; c.out(M, -24.5, .6)
c = Cue(N, A("share")+.3, V["h2"]-.1, 80, .6, 1.6); n = c.n; [c.p(note("upright", m, 1.6, .45), q, .5) for i in range(int(n//4)+1) for q, m in ((i*4, CD[i % 4][0]), (i*4+1, CD[i % 4][1]), (i*4+2, CD[i % 4][2]), (i*4+3, CD[i % 4][3])) if q < n-.3]; tune(c, 0, n, YEN, S_("violin", .5, .08), .26, 0, skip=4); c.at(note("violas", 57, c.t1-c.t0, .35, .8), 0, .12); c.out(M, -26, .3)
# 11 · cô Yên: the same notes, with a floor under them
g0 = X("h2", .5); c = Cue(N, V["h2"]-.1, g0, 60, .5, 1.); d = c.t1-c.t0; c.at(riser(min(1.3, d), 300, 7000), max(0, d-1.32), .3); c.at(note("violins", 81, d, .4, .6), 0, .14); c.out(M, -28, .02)
c = Cue(N, g0, X("h3")+.7, B, .28, .7); n = c.n; h3 = (V["h3"]-.1-c.t0)/b; c.at(hit("clash", None, .9, 2.4), 0, .4); fall(c, 0, .4, True); drums(c, 0, h3, .9, ch=CD); drums(c, h3, n, .45, clap=.5, lion=.5, ch=CD[int(h3//4) % 4:]+CD[:int(h3//4) % 4]); bassl(c, 0, n, .62, CD); comp_(c, 0, h3, .26, CD); pads(c, 0, n, .24, CD); tune(c, 0, n, YEN, S_("violins", .85, .03), .5, 12); tune(c, 0, n, YEN, tr, .55, 12); tune(c, 0, n, YEN, S_("flute", .7), .24, 12, pan=.2); c.out(M, -21.3, .6)
# 12 · the players leave one by one
c = Cue(N, A("ember")+.1, Z("leave")-.1, 76, .65, 1.8); n = c.n; e2 = (X("i2")-c.t0)/c.b
[c.p(note("upright", m, 1.7, .45), q, .5) for i in range(int(n//4)+1) for q, m in ((i*4, CD[i % 4][0]), (i*4+1, CD[i % 4][1]), (i*4+2, CD[i % 4][2]), (i*4+3, CD[i % 4][3])) if q < e2]; pads(c, 2, e2+2, .2, CD, 0, .45, .7, 0); tune(c, 4, n-1, YEN, lambda d, m: bau(d, m), .55); tune(c, e2-.5, n-.5, YEN, S_("violin", .5, .1), .3, 12); c.at(note("violins", 86, max(1., (n-e2)*c.b-1), .3, 1.2), e2*c.b+.6, .12); c.out(M, -23.5, .7)
c = Cue(N, A("names")+.1, Z("names")-.05, 76, .6, 1.5); n = c.n; [c.p(note("glockenspiel", m, 1.4, .4), q, .3) for q, m in ((0, 81), (1, 83), (1.5, 86), (3, 83), (4, 81), (5.5, 78), (6, 76), (8, 74)) if q < n-.5]; [c.p(note("upright", m, 2., .4), q, .45) for q, m in ((0, 43), (2, 62), (4, 45), (6, 61)) if q < n-.5]; c.at(note("cellos", 50, n*c.b, .35, .8), 0, .16); c.out(M, -27, .003)
# 13 · a new operator
c = Cue(N, V["j2"]-.05, V["j4"]-.1, B, .16, .35); n = c.n; full(c, 0, n, .9); c.out(M, -24.5, .03)
c = Cue(N, V["j4"]-.1, X("j5")+.45, B, .18, .4); n = c.n; bassl(c, 0, n, .5); drums(c, 0, n, .4, clap=.4, lion=.8); [c.p(note("violins_pizz", m, .25, .8), q, .3, -.2) for q, m in ((1, 74), (3, 78), (5, 81), (7, 83), (9, 81), (11, 78)) if q < n]; c.out(M, -26.5, .02)
c = Cue(N, X("j5")+.5, DUR, B, .18, .4); n = c.n; full(c, 0, n, 1.); c.at(hit("clash", None, .8, 1.8), 0, .3); c.out(M, -21.5, .02)
k = int(.25*SR); M[-k:] *= np.linspace(1, 0, k)[:, None]
import soundfile as sf
M = M/max(1, np.abs(M).max()/.97); (H/"out").mkdir(exist_ok=True); sf.write(H/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB")
names = ["dan_tranh", "flute", "violins_trem", "violins_pizz", "violins", "violin", "violas", "cellos", "contrabass", "clarinet", "glockenspiel", "kalimba", "jazz_bass", "upright", "clash"]; (H/"out/instr_credits.txt").write_text("\n".join(S.credits(names)))
