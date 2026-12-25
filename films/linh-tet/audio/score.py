"""Original score of episode 10 -> out/score.wav. Tết: one tune in D major pentatonic for zither, monochord and bamboo flute over a light Vietnamese house groove at 124.
Fast in the flower market, alone on the monochord for the teacher, three notes of a music box for Mum. From the lane to the battery there is no music at all; then all of it."""
import json
from band import *
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
B = 124; b = 60/B
TH = [(0, 81, .5), (.5, 83, .5), (1, 86, 1), (2, 83, .5), (2.5, 81, .5), (3, 78, 1), (4, 76, .5), (4.5, 78, .5), (5, 81, 1), (6, 78, .5), (6.5, 76, .5), (7, 74, 1), (8, 71, .5), (8.5, 74, .5), (9, 76, 1), (10, 78, .5), (10.5, 81, .5), (11, 83, 1), (12, 81, 1.5), (13.5, 78, .5), (14, 76, 2),
      (16, 81, .5), (16.5, 83, .5), (17, 86, 1), (18, 88, .5), (18.5, 86, .5), (19, 83, 1), (20, 78, .5), (20.5, 81, .5), (21, 83, 1), (22, 86, .5), (22.5, 83, .5), (23, 81, 1), (24, 83, .5), (24.5, 81, .5), (25, 78, 1), (26, 76, .5), (26.5, 74, .5), (27, 76, 1), (28, 74, 3)]
CH = [(38, 57, 62, 66), (35, 59, 62, 66), (43, 59, 62, 67), (45, 57, 61, 64), (38, 57, 62, 66), (35, 59, 62, 66), (43, 59, 62, 67), (38, 57, 62, 66)]     # D Bm G A | D Bm G D
def bau(d, m, v=1., frm=None, vib=.35):   # the monochord: one string, a stick that bends it; each note leans into the next
    n = int((d+1.1)*SR); t = np.arange(n)/SR; fr = m-2 if frm is None else frm; p = m+(fr-m)*np.exp(-t/.055)+vib*np.clip((t-.22)/.3, 0, 1)*np.sin(2*np.pi*5.3*t)*np.exp(-t/3.5); ph = np.cumsum(mf(p))/SR
    x = np.sin(2*np.pi*ph)+.34*np.sin(4*np.pi*ph)*np.exp(-t/.9)+.16*np.sin(6*np.pi*ph)*np.exp(-t/.4)+.25*bp(rng.standard_normal(n), 1500, 5000)*np.exp(-t/.006); return x*np.clip(t/.004, 0, 1)*np.exp(-t/(1.5+d*.6))*np.clip((d+1.1-t)/.5, 0, 1)*v*.55
def tranh(c, q, m, d, v=.8, g=.6, pan=-.15, orn=False):
    if orn: c.p(note("dan_tranh", m+2 if (m-74) % 12 in (0, 2, 7) else m+3, .12, v*.7), q-.09, g*.55, pan)
    c.p(note("dan_tranh", m, max(d*c.b, .5), v), q, g, pan)
def gliss(c, sec, up=True, g=.35, lo=62, n=16, dt=.028):
    P5 = [x+12*o for o in range(3) for x in (62, 64, 66, 69, 71)]; P5 = [x for x in P5 if x >= lo][:n]; P5 = P5 if up else P5[::-1]; [c.at(note("dan_tranh", m, .7, .55+.02*i), sec+i*dt, g, -.4+.8*i/len(P5)) for i, m in enumerate(P5)]
def drum(v=1., m=43): return I.tom(m, 1.)*v+.35*hit("toms", "low_mallet", .8)[:int(.5*SR)][:len(I.tom(m, 1.))]*v if False else I.tom(m, 1.)*v
def lan(c, a, e, g=.5):   # festival drum figure, light
    x = a
    while x < e-1e-6:
        for q, v, m in ((0, 1, 43), (.75, .6, 47), (1, .8, 43), (1.5, .5, 50), (2, 1, 43), (2.5, .6, 47), (2.75, .5, 50), (3, .9, 47), (3.5, .6, 50)):
            if x+q < e: c.p(I.tom(m, 1.), x+q, g*v, .2)
        for q in (1, 3):
            if x+q < e: c.p(I.wood(86), x+q, g*.6, -.3)
        x += 4
def house(c, a, e, g=1., clap=.5, hats=.2, bass=.62, tr=0):
    for q in np.arange(a, e-1e-6, 1): c.p(I.kick(1), q, .95*g); c.p(hat(1, True), q+.5, hats*g, .2); c.p(hat(1), q+.25, hats*.5*g, -.2); c.p(hat(1), q+.75, hats*.5*g, -.2)
    for q in np.arange(a+1, e-1e-6, 2): c.p(I.clap(1), q, clap*g)
    for i in range(int((e-a)*2)):
        q = a+i*.5; r = CH[int((q-a)//4) % 8][0]+tr
        if i % 2: c.p(I.bass(.36*c.b*2*.5, r+(12 if i % 8 == 7 else 0), 1, 1900), q, bass*g)
def chords(c, a, e, g=.14, ins="uku", tr=0):
    for i in range(int((e-a)*2)):
        q = a+i*.5; ch = CH[int((q-a)//4) % 8]
        if i % 8 in (1, 3, 4, 6): [c.p(note("ukulele", m+12+tr, .22, .7), q+j*.02, g, .3) for j, m in enumerate(ch[1:])] if ins == "uku" else [c.p(I.arp(.1, m+12+tr), q, g) for m in ch[1:]]
def tune(c, a, e, ins="tranh", g=.6, tr=0, sp=1., skip=0., orn=True):
    x = a
    while x < e-.2:
        for q, m, d in TH:
            q = (q-skip)*sp; d *= sp
            if q < 0 or x+q > e-.15: continue
            dd = min(d, e-x-q)
            if ins == "tranh": tranh(c, x+q, m+tr, dd, .85, g, -.15, orn and d >= 1*sp)
            elif ins == "bau": c.p(bau(dd*c.b, m+tr), x+q, g, .05)
            elif ins == "flute": c.p(note("flute", m+tr, dd*c.b+.15, .75, .03), x+q, g, .25)
            elif ins == "brass": c.p(I.brass(dd*c.b, (m+tr-12, m+tr-5), 1, 4200), x+q, g)
            else: c.p(note(ins, m+tr, dd*c.b*1.1, .75, .06), x+q, g, .1)
        x += (32-skip)*sp
def pads(c, a, e, g=.2, tr=0, step=4, v=.6):
    for i in range(int((e-a)/step)+1):
        if a+i*step < e-.3: [c.p(note("cellos" if m < 55 else "violas" if m < 62 else "violins", m, min(step, e-a-i*step)*c.b*1.08, v, .25), a+i*step, g, -.3+.2*j) for j, m in enumerate([x+tr for x in CH[i % 8]])]
RIP = A("cal")+.5
# 1 · a page is torn off
c = Cue(N, 0, RIP+.02, B, .2); d = c.t1; [c.at(note("dan_tranh", 74+(i % 2)*2, .3, .5+.03*i), i*.07, .4, -.3) for i in range(int(d/.07))]; c.at(note("violins_trem", 81, d, .7), 0, .2); c.out(M, -23, .01)
c = Cue(N, RIP+.28, A("grace"), B, .4, .8); c.at(hit("gong", None, .8, 2.2), 0, .6); c.at(sub(1., 26), 0, .7); c.at(note("violins_trem", 80, .9, .7), .1, .2); [c.at(note("violins_pizz", m, .25, .8), .95+i*.13, .4, -.2) for i, m in enumerate((86, 83, 81, 78, 76, 74))]; c.out(M, -23, .1)
# 2 · the graceful period, in her opinion
z0 = X("a5")-.1; c = Cue(N, A("grace"), A("no30"), 108, .25, .5); n = c.n; gliss(c, .05, True, .3); tune(c, 1, n, "tranh", .55, 0); [c.p(note("violins_pizz", m, .25, .7), q+k, .24, .25) for q in np.arange(1, n, 4) for k, m in ((0, 62), (1, 69), (2, 66), (3, 69)) if q+k < n]; [c.p(I.wood(88 if int(q) % 2 else 84), q, .28, .3) for q in np.arange(1, n, 1)]; [c.p(note("flute", m, d_*c.b, .6, .03), q, .25, .3) for q, m, d_ in ((3.5, 93, .5), (7.5, 90, .5), (11.5, 88, .5)) if q < n]; c.out(M, -24.5, .03)
c = Cue(N, A("no30"), z0, 108, .2); n = c.n; [c.p(note("violins_pizz", m, .25, .6), q, .4) for q, m in ((0, 62), (1, 61), (2, 60), (3, 59), (4, 58), (5, 57)) if q < n]; c.out(M, -29, .02)
c = Cue(N, z0, A("last"), B, .5, 1.); d = c.t1-c.t0; c.at(riser(max(.4, d), 200, 8000), 0, .4); c.at(sub(1.2, 26), 0, .9); [c.at(note("violins_trem", m, d, .8), 0, .2) for m in (74, 75)]; c.out(M, -22, .01)
c = Cue(N, A("last"), A("market"), B, .15); n = c.n; e0 = n % 1; [c.p(I.kick(1), q, .8) for q in np.arange(e0, n, 1)]; [c.p(I.tom(47 if int(q*4) % 4 else 43, 1.), q, .3+.35*q/n) for q in np.arange(e0, n, .25)]; [c.p(I.bass(.12, 38, 1, 900), q, .5) for q in np.arange(e0+.5, n, 1)]; c.at(riser(1.5, 300, 9000), c.t1-c.t0-1.5, .4); c.out(M, -22.5, .01)
# 3 · the flower market: everything
c = Cue(N, A("market"), A("bus"), B, .18, .4); n = c.n; c.at(hit("clash", None, 1., 1.8), 0, .5); gliss(c, 0, True, .4); house(c, 0, n); lan(c, 0, n, .42); tune(c, 0, n, "tranh", .72); tune(c, 0, n, "flute", .34, 0); chords(c, 0, n, .16); c.out(M, -19.2, .02)
bs = X("b3")-.1; c = Cue(N, A("bus"), bs, B, .2); n = c.n; [c.p(I.kick(1), q, .85) for q in np.arange(0, n, 1)]; [c.p(I.bass(.14, 35 if q < 4 else 31, 1, 1100), q+.5, .55) for q in np.arange(0, n, 1)]; [c.p(note("dan_tranh", (71, 74, 78, 74)[i % 4], .3, .7), i*.5, .4) for i in range(int(n*2))]; c.at(note("violins_trem", 83, c.t1-c.t0, .7), 0, .18); c.out(M, -21.5, .004)     # and it stops
c = Cue(N, bs+1.0, A("troi"), 60, .7, 1.6); c.at(bau(2.6, 69, 1., 74), 0, .8); c.at(bau(1.6, 66, 1., 69), max(1.2, A("yell")-bs-1.), .6); c.out(M, -29, .3)
# 4 · Heaven
c = Cue(N, A("troi"), A("owe"), 96, .45, 1.); n = c.n; c.at(hit("gong", None, 1., 3.), 0, .9); [c.p(hit("gran_cassa", None, .9), q, .6) for q in np.arange(0, n, 4)]; [c.p(I.tom(m, 1.), x+q, .5) for x in np.arange(0, n, 4) for q, m in ((0, 40), (1.5, 43), (2, 40), (3, 43), (3.5, 45)) if x+q < n]; [c.p(note("cellos", m, 4*c.b, .7, .1), i*4, .3) for i in range(int(n/4)+1) for m in ((38, 45) if i % 2 == 0 else (36, 43)) if i*4 < n-.3]; [c.p(note("horn", m, d_*c.b, .8, .05), q, .28, .3) for q, m, d_ in ((.5, 62, 1.5), (2, 64, 1), (3, 62, 1), (4, 57, 3), (8, 62, 1.5), (9.5, 66, 1), (10.5, 64, 1), (12, 62, 2)) if q < n-.4]; c.out(M, -23.5, .05)
c = Cue(N, A("owe"), A("missed"), 60, .6, 1.4); d = c.t1-c.t0; c.at(note("contrabass", 38, d, .5, .3), 0, .4); c.at(note("cellos", 45, d, .5, .4), 0, .3); c.out(M, -28, .1)
# 5 · Mum: three notes
BOX = lambda c, sec, g=.5, tr=0: [c.at(pl("music_box", m+tr, 1.8, .7), sec+i*.36, g, -.1+.1*i) for i, m in enumerate((81, 83, 86))]
c = Cue(N, V["d2"]-.2, A("quiz"), 60, .6, 1.2); d = c.t1-c.t0; [BOX(c, s_, .5, tr) for s_, tr in ((0, 0), (2.4, -3), (V["d3"]-c.t0-.1, 0)) if s_ < d-1]; c.at(pl("music_box", 78, 2., .6), X("d3")-c.t0+.9, .5); c.out(M, -29, .3)
# 6 · five seconds, and article 354
q0 = A("quiz"); go = X("e1")+.15; c = Cue(N, q0, Z("quiz"), B, .12); gg = (go-q0)/b; [c.p(I.bass(.16, 38 if q % 4 < 2 else 35, 1, 1100), q+.5, .5) for q in np.arange(0, gg-.5, 1)]; [c.p(I.kick(1), q, .6) for q in np.arange(0, gg, 1)]; [c.p(hat(1), q, .16, .2) for q in np.arange(0, gg, .5)]
for i in range(5): t_ = go-q0+i; c.at(I.bass(.3, 38+(0, 2, 4, 7, 9)[i], 1, 1800), t_, .7); c.at(note("dan_tranh", 74+(0, 2, 4, 7, 9)[i], .4, .9), t_, .6); c.at(note("dan_tranh", 74+(0, 2, 4, 7, 9)[i], .3, .6), t_+.5, .35); [c.at(hat(1), t_+j*(.25 if i < 3 else .125), .13+.03*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .3); c.out(M, -22.5, .03)
c = Cue(N, A("rule"), A("ask")-.05, B, .18); n = c.n; house(c, 0, n, .7, .4, .16, .5); tune(c, 0, n, "tranh", .5, 0, 1., 0); chords(c, 0, n, .13); c.out(M, -24, .15)
# 7 · the station: nothing at all while he tells it; then one string
c = Cue(N, X("f5")+1.35, A("helmet")+.3, 62, .7, 1.7); n = c.n; d = c.t1-c.t0; prev = 74
for q, m, d_ in ((0, 69, 1), (1, 71, 1), (2, 74, 2), (4, 71, .5), (4.5, 69, .5), (5, 66, 2), (7, 64, 1)):
    if q < n-.3: c.p(bau(d_*c.b, m, 1., prev), q, .7); prev = m
c.at(note("cellos", 50, d, .35, 1.), 1.2, .14); c.out(M, -27, .5)
# 8 · forty kilometres an hour
c = Cue(N, V["f7"]+.1, A("zero")+.25, 104, .2); n = c.n; [c.p(I.kick(1), q, .55) for q in np.arange(0, n, 1)]; [c.p(note("dan_tranh", m, .3, .7), i*.5, .36, -.2) for i in range(int(n*2)) for m in ((62, 69, 74, 69, 59, 66, 74, 66, 55, 62, 71, 62, 57, 64, 73, 64)[i % 16]+12,)]; [c.p(I.wood(84), q+.5, .22, .3) for q in np.arange(0, n, 1)]; [c.p(note("jazz_bass", m, .8*c.b, .8), q, .5) for i, q in enumerate(np.arange(0, n, 2)) for m in ((38, 38, 35, 35, 43, 43, 45, 45)[i % 8],)]; tune(c, 4, n, "flute", .22, 0); c.out(M, -25, .6)
# 9 · midnight on the road: light, no sound; then far away
c = Cue(N, A("zero")+2.6, A("lane")+.6, 62, .7, 1.8); n = c.n; pads(c, 0, n-.6, .17, 0, 4, .45); prev = 74
for q, m, d_ in ((1.5, 81, 1), (2.5, 78, 1), (3.5, 76, 1.5), (5, 74, 1), (6, 71, 1), (7, 69, 2.5)):
    if q < n-1: c.p(bau(d_*c.b, m-12, 1., prev-12), q, .6); prev = m
c.out(M, -26.5, .9)
# 10 · home: not a note, until she is told she is not late
hg = X("h6", .6); c = Cue(N, hg, A("tick")+.4, 60, .7, 1.6); d = c.t1-c.t0; BOX(c, .1, .5); [c.at(note("violas", m, d, .35, 1.2), .6, .16) for m in (57, 62)]; c.at(note("cellos", 38+12, d, .4, 1.2), .4, .2); c.out(M, -28.5, .8)
T2 = A("tick")+1.35+2*.72; c = Cue(N, T2, A("save")+.02, B, .5, 1.); d = c.t1-c.t0; c.at(riser(max(.3, d), 300, 9000), 0, .4); gliss(c, max(0, d-.5), True, .4); c.out(M, -23, .01)
c = Cue(N, A("save"), A("boom"), B, .3, .7); n = c.n; d = c.t1-c.t0; pads(c, 0, n, .24, 0, 4, .7); [c.p(I.tom(43 if int(q*2) % 2 == 0 else 47, 1.), q, .2+.4*q/n) for q in np.arange(n % .5, n, .5)]; [c.p(note("dan_tranh", (74, 78, 81, 86)[i % 4], .3, .6), n % .25+i*.25, .15+.25*i/(n*4)) for i in range(int(n*4))]; c.at(riser(1.8, 300, 9000), d-1.8, .4); c.out(M, -23.5, .01)
def full(t0, t1, lv, tail=.05, skip=0, tr=0):
    c = Cue(N, t0, t1, B, .22, .5); n = c.n; c.at(hit("clash", None, 1., 2.2), 0, .55); c.at(hit("gran_cassa", None, 1.), 0, .8); gliss(c, 0, True, .4); house(c, 0, n, .95, .55, .2, .6, tr); lan(c, 0, n, .5); tune(c, 0, n, "tranh", .62, tr, 1., skip); tune(c, 0, n, "violins", .34, tr, 1., skip); tune(c, 0, n, "flute", .28, tr, 1., skip); tune(c, 0, n, "brass", .3, tr, 1., skip); pads(c, 0, n, .2, tr, 4, .8); chords(c, 0, n, .13, tr=tr); c.out(M, lv, tail)
full(A("boom"), A("gate"), -17.8, .5)
# 11 · the bowl
c = Cue(N, A("gate")+.2, A("meal"), 66, .6, 1.5); n = c.n; pads(c, 0, n, .16, 0, 4, .45); prev = 74; m0 = (A("mother")+1.0-c.t0)/c.b
for q, m, d_ in ((0, 81, 1), (1, 83, 1), (2, 86, 2.6), (4.6, 83, .6), (5.2, 81, 1.4), (6.6, 78, 2)):
    if m0+q < n-.4: c.p(bau(d_*c.b, m-12, 1., prev-12), m0+q, .62); prev = m
BOX(c, A("mother")+2.1-c.t0, .35); c.out(M, -26, .5)
c = Cue(N, A("meal"), A("doors"), 108, .22); n = c.n; tune(c, 0, n, "tranh", .5); [c.p(note("ukulele", m, .3, .65), q+k, .2, .25) for q in np.arange(0, n, 4) for k in (0, 1, 2, 3) for m in [x+12 for x in CH[int(q//4) % 8][1:]] if q+k < n]; [c.p(note("jazz_bass", CH[int(q//4) % 8][0], .8*c.b, .8), q, .5) for q in np.arange(0, n, 2)]; [c.p(I.wood(86), q+.5, .18, .3) for q in np.arange(0, n, 1)]; c.out(M, -25, .1)
# 12 · four doors, one table
c = Cue(N, A("doors"), A("toast"), B, .3, .6); n = c.n; pads(c, 0, n, .22, 0, 4, .7); st4 = (Z("doors")-A("doors"))/4; [c.at(I.kick(1), i*st4, 1.) for i in range(4)]; [c.p(I.kick(1), q, .6) for q in np.arange(0, n, 1)]; [c.p(I.clap(1), q, .3) for q in np.arange(n % 1+n//2, n, 1)]; tune(c, 0, n, "tranh", .45); tune(c, 0, n, "violins", .22); c.at(riser(1.6, 300, 9000), c.t1-c.t0-1.6, .35); [c.p(I.snare(1), n-2+i*.25, .1+.05*i) for i in range(8)]; c.out(M, -22, .02)
full(A("toast"), A("para"), -19.2, .5, 16)
# 13 · next season
ct = X("k1", .55); c = Cue(N, A("para")+.1, A("end"), 108, .2); n = c.n; [c.p(note("violins_pizz", m, .25, .8), q, .4, -.2) for q, m in ((0, 74), (1, 78), (2, 81), (3, 83), (4, 86), (5, 83), (6, 81)) if q < n-.2]; c.at(hit("triangle", None, .6, 1.), max(0, ct-c.t0), .4); c.out(M, -26, .05)
c = Cue(N, A("end"), DUR, B, .2, .5); n = c.n; house(c, 0, n, .8, .45, .18, .55); tune(c, 0, n, "tranh", .6, 0, 1., 16); chords(c, 0, n, .13); [c.at(np.sin(2*np.pi*np.cumsum(mf(98-24*np.linspace(0, 1, int(1.7*SR))))/SR)*np.linspace(.2, 1, int(1.7*SR)), .25, .07)]; c.out(M, -21, .02)
k = int(.25*SR); M[-k:] *= np.linspace(1, 0, k)[:, None]
import soundfile as sf
M = M/max(1, np.abs(M).max()/.97); sf.write(H/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB")
names = ["dan_tranh", "violins_trem", "violins_pizz", "violins", "violas", "cellos", "contrabass", "flute", "horn", "ukulele", "jazz_bass", "gong", "clash", "gran_cassa", "triangle", "toms", "claps"]; (H/"out/instr_credits.txt").write_text("\n".join(S.credits(names)))
