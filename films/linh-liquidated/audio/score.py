"""Original score of episode 8 -> out/score.wav. Jersey club at 140 in D minor: five kicks to the bar, chopped vowels, and an office bell for a tune.
Every rewind is the band heard backwards. The first morning has no music at all. Khoa's thousand mornings are for felt piano and a ticking hat; the flood is the same club in F major."""
import json
from band import *
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
B = 140; b = 60/B; ev = lambda ty: [e["t"] for e in E["ev"] if e["type"] == ty]
MIN = [(38, 57, 60, 65, 69), (34, 58, 62, 65, 69), (31, 58, 62, 65, 70), (33, 57, 62, 64, 69)]     # Dm7 Bbmaj7 Gm9 A7sus
MAJ = [(41, 57, 60, 65, 72), (36, 55, 60, 64, 72), (38, 57, 60, 65, 69), (34, 58, 62, 65, 70)]     # F C Dm Bb
BELL = [(0, 86), (.75, 81), (1.5, 84), (2.5, 81), (4, 82), (4.75, 81), (5.5, 77), (7, 79), (8, 86), (8.75, 81), (9.5, 84), (10.5, 88), (12, 86), (13, 84), (14, 81), (15, 76)]
BELLM = [(0, 84), (.75, 81), (1.5, 84), (2.5, 89), (4, 88), (4.75, 84), (5.5, 79), (7, 84), (8, 81), (8.75, 84), (9.5, 86), (10.5, 89), (12, 91), (13, 89), (14, 86), (15, 84)]
def bell(m, v=1., d=1.1):   # an office clock's chime: inharmonic, dry, with a wooden knock in front
    t = T(d); f = float(mf(m)); return (np.sin(2*np.pi*f*t)*np.exp(-t/.34)+.5*np.sin(2*np.pi*2.01*f*t)*np.exp(-t/.16)+.32*np.sin(2*np.pi*2.99*f*t+.4)*np.exp(-t/.09)+.2*np.sin(2*np.pi*5.4*f*t)*np.exp(-t/.03))*v*.55
def vox(d, m, v=1., vow=0, scoop=2.):   # a vowel cut out of nobody's song
    n = int((d+.04)*SR); t = np.arange(n)/SR; f = mf(m-scoop*np.exp(-t/.03)+.12*np.sin(2*np.pi*5.8*t)); x = I.saw(np.cumsum(f)/SR)+.6*I.saw(np.cumsum(f*1.007)/SR)+.05*nz_(n); F_ = [(330, 820, 2500), (720, 1150, 2700), (480, 1750, 2600)][vow]
    y = sum(bp(x, c*.86, c*1.16)*g for c, g in zip(F_, (1, .75, .28))); return y/np.abs(y).max()*np.clip(t/.008, 0, 1)*np.clip((d+.04-t)/.035, 0, 1)*v*.6
nz_ = lambda n: rng.standard_normal(n)
def ksnap(v=1.): t = T(.3); return np.tanh(2.6*(np.sin(2*np.pi*np.cumsum(50+150*np.exp(-t/.022))/SR)*np.exp(-t/.12)))*v*.95+.25*np.pad(hp(nz_(int(.012*SR)), 2500), (0, int(.3*SR)-int(.012*SR)))[:len(t)]*v
def bedsq(v=1., up=0): t = T(.11); return bp(I.saw(np.cumsum(mf(88+up+3*np.sin(np.pi*t/.11)))/SR), 900, 5200)*np.sin(np.pi*t/.11)*v*.35   # the club's squeaky spring
JK = (0, 1, 2, 2.75, 3.5)
def club(c, a, e, g=1., clap=.55, hats=.2, sq=.5, kick=JK):
    x = a
    while x < e-1e-6:
        for q in kick:
            if x+q < e-1e-6: c.p(ksnap(1), x+q, .95*g)
        for q in (1, 3):
            if x+q < e-1e-6 and clap: c.p(I.clap(1), x+q, clap*g); c.p(hit("claps", None, .7), x+q, clap*.4*g)
        for i in range(8):
            if x+i*.5 < e-1e-6 and hats: c.p(hat(1, i % 2 == 1 and i % 4 == 3), x+i*.5, hats*g*(1 if i % 2 else .55), .22)
        for q, u in ((.5, 0), (.75, 3), (2.5, 0), (3.75, 5)):
            if x+q < e-1e-6 and sq: c.p(bedsq(1, u), x+q, sq*g, -.25)
        x += 4
def low(c, a, e, ch=MIN, g=.8, pat=(0, .75, 1.5, 2.75, 3.5)):
    x = a
    while x < e-1e-6:
        r = ch[int(x//4) % 4][0]
        for q in pat:
            if x+q < e-1e-6: c.p(sub(.32, r+(12 if q in (1.5,) else 0), 1, tau=.2), x+q, g)
        x += 4
def tune(c, a, e, notes=BELL, g=.5, tr=0, fn=bell):
    L = 16
    for k in range(int((e-a)//L)+1):
        for q, m in notes:
            if a+k*L+q < e-1e-6: c.p(fn(m+tr), a+k*L+q, g, .12)
def chops(c, a, e, ch=MIN, g=.42):
    x = a
    while x < e-1e-6:
        C_ = ch[int(x//4) % 4]
        for i, (q, d) in enumerate(((.5, .2), (1.25, .16), (1.75, .2), (3, .16), (3.25, .3))):
            if x+q < e-1e-6: c.p(vox(d*b*2, C_[1+(i*2) % 4]+(12 if i % 2 else 0), 1, i % 3), x+q, g, -.18+.09*i)
        x += 4
def pads(c, a, e, ch=MIN, g=.4, cut=1500, L=4):
    x = a
    while x < e-1e-6: d = min(L, e-x); c.p(I.pad(d*c.b, ch[int(x//4) % 4][1:], 1, cut, .08), x, g); x += L
def stabs(c, a, e, ch=MIN, g=.4):
    x = a
    while x < e-1e-6:
        for q in (0, 1.5, 2.75):
            if x+q < e-1e-6: c.p(I.rhodes(.22, ch[int(x//4) % 4][1], 1)+I.rhodes(.22, ch[int(x//4) % 4][3], .8)+I.rhodes(.22, ch[int(x//4) % 4][4], .7), x+q, g)
        x += 4
def felt(d, m, v=.6): x = note("piano", m, d, v); return lp(x, 1900)*1.15
def backwards(t0, t1, ch=MIN, lv=-19):   # what the band sounds like when a minute is given back
    n = max(.3, t1-t0); c = Cue(N, 0, n, B, wet=.1); k = int(np.ceil(n/b)); club(c, 0, k, .9); low(c, 0, k, ch); tune(c, 0, k, BELL, .6); y = I.Bus(int((t1+1)*SR)); tmp = np.zeros((int((n+.2)*SR), 2)); c.out(tmp, lv, .02); tmp = tmp[:int(n*SR)][::-1]
    r = np.linspace(1.35, .8, len(tmp)); idx = np.clip(np.cumsum(r)*len(tmp)/r.sum(), 0, len(tmp)-1).astype(int); z = tmp[idx]; f = int(.02*SR); z[:f] *= np.linspace(0, 1, f)[:, None]; z[-f:] *= np.linspace(1, 0, f)[:, None]; a = int(t0*SR); M[a:a+len(z)] += z[:N-a]
bt = lambda c: (c.t1-c.t0)/c.b

# —— under the tea ——
c = Cue(N, 0, Z("drown"), B, wet=.5, tau=.7); pads(c, 0, bt(c), MIN, .7, 520); [c.p(lp(bell(m-12), 1500), q, .7) for q, m in ((0, 86), (1, 81), (2, 84), (3, 76), (4.5, 81), (6, 74))]; [c.at(lp(thump_ := ksnap(1), 300), .4+.62*i, .8) for i in range(6)]; c.out(M, -23, .05)
backwards(A("drain"), Z("drain"), MIN, -18)
# —— the offer: snaps, a soft organ stab, half the kicks ——
t0 = A("guess"); c = Cue(N, t0, Z("sign"), B, wet=.14); n = bt(c); stabs(c, 0, n, MIN, .5); club(c, 8, n, .55, 0, .14, 0, (0, 1, 2.75)); low(c, 0, n, MIN, .5, (0, 2.75)); [c.p(hit("claps", None, .5), q+1, .22) for q in range(0, int(n)-1, 2)]; tune(c, 16, n, BELL, .22, -12, lambda m: I.vibes(.3, m, .5)); c.out(M, -25, .05)
# —— running ——
def drop(a, z, ch=MIN, lv=-17.5, tn=BELL, lead=0, cut=.05):
    c = Cue(N, a, z, B, wet=.12); n = bt(c); club(c, 0, n); low(c, 0, n, ch); chops(c, 0, n, ch); tune(c, lead, n, tn, .42); stabs(c, 0, n, ch, .22); c.p(xcrash(.5), 0, .5); c.out(M, lv, cut)
drop(A("dash"), V["c1"]-.05, MIN, -17.5)
c = Cue(N, V["c1"]-.05, X("c1"), B, wet=.1); n = bt(c); club(c, 0, n, .7, .4, .2, .3); low(c, 0, n, MIN, .6); c.out(M, -23.5, .03)
drop(X("c1"), Z("dash"), MIN, -17)
c = Cue(N, V["c2"]+.02, Z("late"), B, wet=.3); c.at(I.vibes(1, 62, .5)+I.vibes(1, 69, .4), 0, .5); c.at(I.vibes(1, 61, .5)+I.vibes(1, 68, .4), .7, .5); c.out(M, -30, .1)
rw = ev("rewind"); backwards(rw[1] if len(rw) > 1 else A("pay")+1.2, Z("pay"), MIN, -17)
c = Cue(N, A("again"), Z("again"), B, wet=.1); n = bt(c); club(c, 0, n, .7, .3, .2, .5, (0, 1, 2, 2.75, 3.5)); low(c, 0, n, MIN, .5); c.out(M, -22, .03)
drop(A("loops"), Z("loops"), MIN, -16.5)
c = Cue(N, A("luck"), Z("luck"), B, wet=.12); n = bt(c); low(c, 0, n, MIN, .8, (0,)); club(c, 0, n, .6, .4, 0, .4); c.out(M, -22, .03)
# —— the count: the same tune with the air let out ——
c = Cue(N, A("count"), Z("count"), 70, wet=.4, tau=.6); [c.p(lp(bell(m-12), 1800), q*.5, .5) for q, m in BELL if q*.5 < bt(c)]; pads(c, 0, bt(c), [(38, 50, 53, 57, 60)]*4, .4, 420); c.out(M, -28, .1)
t0 = X("d2", .98); c = Cue(N, t0, Z("wall"), B, wet=.4, tau=.7); d = Z("wall")-t0; c.at(I.trem(d, (50, 57, 62, 65, 69, 76), 1, 7, 2400, 11), 0, .6); c.at(riser(d, 200, 5000, .5), 0, .5); [c.at(bell(74+i, .5), d*(1-(1-i/20)**.6), .3) for i in range(20)]; c.out(M, -19, .02)
# —— quiz ——
c = Cue(N, A("who")+.1, Z("who"), 70, wet=.4, tau=.6); pads(c, 0, bt(c), [(38, 50, 53, 57, 60)]*4, .4, 420); [c.p(I.pizz(.2, m), q, .5) for q, m in enumerate((50, 57, 53, 56, 50, 57, 53, 56, 50, 57)) if q < bt(c)-.3]; c.out(M, -28, .1)
c = Cue(N, A("quiz"), X("q1")+.15, B, wet=.12); n = bt(c); stabs(c, 0, n, MIN, .5); club(c, 0, n, .5, 0, .16, .3, (0, 2.75)); c.out(M, -27, .05)
go = X("q1")+.2; c = Cue(N, go, go+5., 120, wet=.15); [c.p(I.pizz(.2, m), q*.5, .6, .2*(-1)**q) for q, m in enumerate((62, 69, 65, 69, 62, 69, 66, 69, 62, 70, 65, 70, 64, 70, 67, 70, 69, 73, 76, 79))]; [c.p(sub(.3, 38, 1, tau=.16), q, .6) for q in range(10)]; [c.p(I.hat(1), q*.25, .16) for q in range(40)]; c.at(riser(4.9, 300, 5000, .4), 0, .4); c.out(M, -22, .04)
c = Cue(N, A("rule"), Z("viet"), B, wet=.16); n = bt(c); stabs(c, 0, n, MAJ, .45); club(c, 0, n, .5, 0, .14, .2, (0, 1, 2.75)); low(c, 0, n, MAJ, .45, (0, 2.75)); tune(c, 8, n, BELLM, .2, -12, lambda m: I.vibes(.3, m, .5)); c.out(M, -26, .06)
# —— lying in wait ——
c = Cue(N, A("trap"), V["e1"]-.05, B, wet=.2); n = bt(c); [c.p(I.pizz(.2, m), q, .7) for q, m in ((0, 50), (1, 53), (2, 57), (2.75, 56), (3.5, 57), (4, 50), (5, 53), (6, 58), (6.75, 57), (7.5, 56)) if q < n]; [c.p(hat(1), q*.5, .16) for q in range(int(n*2))]; [c.p(ksnap(1), q, .4) for q in np.arange(0, n, 2)]; c.at(riser(1.1, 300, 5000, .4), max(0, (c.t1-c.t0)-1.1), .5); c.out(M, -23, .02)
c = Cue(N, A("mask")+.7, Z("dont"), B, wet=.4, tau=.7); d = c.t1-c.t0; c.at(I.trem(d, (50, 53, 57, 63), 1, 1, 1500, 9), 0, .5); [c.at(sub(.4, 26, 1), i*.86, .5) for i in range(int(d/.86))]; c.out(M, -25, .05)
# —— the reason ——
PN = [(0, 62), (0, 74), (1, 69), (2, 72), (3, 69), (4, 58), (4, 74), (5, 70), (6, 69), (7, 65), (8, 55), (8, 70), (9, 74), (10, 79), (11, 77), (12, 57), (12, 76), (13, 73), (14, 69), (15, 64)]
c = Cue(N, A("because")+.1, Z("because"), 72, wet=.55, tau=.9); [c.p(felt(1.8, m, .5), q, .8, -.1) for q, m in PN if q < bt(c)-.4]; c.out(M, -26, .35)
# "first": nothing. The street, and her shoes
def slow(t0, t1, ch, notes, bpm=76, lv=-24, tick=0, strs=0, rise=0, tail=.3):
    c = Cue(N, t0, t1, bpm, wet=.5, tau=.8); n = bt(c); [c.p(felt(2., m+(0), .55), q+16*k, .8, -.12) for k in range(int(n//16)+1) for q, m in notes if q+16*k < n-.3]
    if strs: [c.p(I.lp(I.pad(min(4, n-x)*c.b, tuple(p+0 for p in ch[int(x//4) % 4][1:]), 1, 1400, .9), 2400), x, strs*(1+rise*x/n)) for x in np.arange(0, n, 4)]; [c.p(I.bass(min(4, n-x)*c.b, ch[int(x//4) % 4][0], .7, 500), x, strs*.6) for x in np.arange(0, n, 4)]
    if tick: [c.p(hat(1), q*.25, tick*(.5+q*.25/n*rise)*(1 if q % 4 == 0 else .5), .2) for q in range(int(n*4))]
    c.out(M, lv, tail)
# fourteen million mornings in under three seconds: every bell of the film at once, running away; then hardly anything, and one note
slow(A("ask")+.1, Z("ask")-.4, MIN, PN, 72, -28)
t0 = A("scan"); c = Cue(N, t0-.3, t0, B, wet=.2); c.at(riser(.3, 400, 6000, .6), 0, .6); c.out(M, -22, .01); c = Cue(N, t0, t0+2.2, B, wet=.4, tau=.7); d = c.t1-c.t0; c.at(I.trem(d, (38, 50, 56, 62, 69), 1, 9, 2600, 13), 0, .5); c.at(riser(d-.4, 160, 8000, .6), .4, .55); [c.at(bell((86, 81, 84, 88, 74, 79)[i % 6]+(12 if i > 26 else 0), .35+.02*i, .7), .3+(d-.32)*(1-(1-i/40)**.62), .34, .4*(-1)**i) for i in range(40)]; [c.at(sub(.3, 26, 1), .55+i*.5*.93**i, .6) for i in range(6)]; c.out(M, -19.5, .01)
c = Cue(N, t0+2.2, A("one"), B, wet=.6, tau=1.2); c.at(sub(.7, 26, 1), 0, .8); c.at(lp(bell(62, 1., 2.), 1400), 0, .5); c.out(M, -25, .05)
t0 = A("one"); c = Cue(N, t0, Z("one"), 72, wet=.35, tau=.7); d = c.t1-c.t0; y_ = X("m3", .14)-t0; c.at(I.pad(d, (38, 45, 50), 1, 420, .5), 0, .4); c.at(felt(2.2, 57, .4), .3, .5); c.at(felt(2.4, 74, .6), y_, .8); c.at(felt(2.4, 62, .5), y_, .6); c.at(bell(86, .4, 1.4), y_, .3); c.out(M, -26, .02)
# "real": nothing. Birds, and her face
slow(A("deal")+.5, Z("deal"), MIN, PN, 76, -26, 0, .2)
slow(A("thousand"), Z("thousand"), MIN, [(q*.5, m+(12 if q % 2 else 0)) for q, m in enumerate((62, 65, 69, 72, 62, 65, 69, 74, 58, 62, 65, 70, 58, 62, 65, 77, 55, 62, 65, 70, 55, 62, 67, 74, 57, 62, 64, 69, 57, 61, 64, 76))], 80, -21, .5, .4, 1.2, .3)
slow(A("four")+.2, Z("four")-.2, MAJ, [(0, 65), (0, 72), (1, 69), (2, 76), (3, 74), (4, 60), (4, 72), (5, 67), (6, 69), (8, 62), (8, 77), (9, 74), (10, 72), (11, 69)], 70, -25, 0, .22, 0, .5)
# —— four seconds ——
c = Cue(N, A("strike"), ev("clockHit")[-1]-.02 if ev("clockHit") else Z("strike"), B, wet=.35, tau=.6); d = c.t1-c.t0; [c.at(sub(.5, 26, 1), x*d, .9) for x in (0, .25, .5, .75)]; c.at(I.trem(d, (50, 56, 62, 65, 71), 1, 5, 2800, 14), 0, .4); c.at(riser(d, 150, 7000, .6), 0, .6); [c.at(bell(74, .8), x*d, .5) for x in (0, .25, .5, .75)]; c.out(M, -19, .01)
# his name: the strings hold their breath with her and stop when she does; then "silence": nothing
c = Cue(N, V["f6"]-.1, X("f6")+.12, B, wet=.6, tau=1.1); d = c.t1-c.t0; c.at(I.trem(d, (50, 57, 62, 65, 69, 77), 1, 6, 3200, 13), 0, .5); c.at(sub(min(1.6, d), 26, 1), 0, .8); c.at(I.pad(d, (38, 50, 53), 1, 700, .3), 0, .4); c.out(M, -23, .04)
c = Cue(N, A("blank")+.3, Z("noprice"), 72, wet=.55, tau=.9); n = bt(c); [c.p(felt(2.4, m, .4), q, .7) for q, m in ((0, 50), (2, 57), (4, 62), (5.5, 65), (7, 61), (9, 50), (10, 62)) if q < n-.5]; c.at(I.pad(c.t1-c.t0, (38, 45, 50), 1, 260, .8), 0, .3); c.out(M, -28, .1)
# —— argument, clause by clause ——
c = Cue(N, A("argue"), Z("argue"), B, wet=.14); n = bt(c); low(c, 0, n, MIN, .8, (0, 1.5)); club(c, 0, n, .7, 0, .2, 0, (0, 2)); club(c, 8, n, .4, .7, .2, .5); [c.p(I.trem(4*b, MIN[int(x//4) % 4][1:], 1, 0, 1200+300*x/4, 9.33), x, .35) for x in np.arange(0, n, 4)]; c.at(riser(1.6, 300, 7000, .5), c.t1-c.t0-1.6, .5); c.out(M, -22, .02)
c = Cue(N, A("lever")+.2, X("g4"), B, wet=.3); c.at(I.vibes(1, 65, .5)+I.vibes(1, 72, .5), 0, .5); c.at(I.vibes(1, 69, .5)+I.vibes(1, 76, .5), .55, .5); c.out(M, -28, .1)
c = Cue(N, A("refund"), Z("refund"), B, wet=.2); d = c.t1-c.t0; n = bt(c); x = 0
while x < n-.05: st_ = 1 if x < n*.45 else .5 if x < n*.75 else .25; c.p(ksnap(1), x, .6+.4*x/n); c.p(I.snare(1), x, .5*x/n); c.p(vox(.09, 65+int(x/n*12), 1, int(x) % 3), x, .4); x += st_
c.at(riser(d, 150, 9000, .9), 0, .8); c.at(I.pad(d, (53, 60, 65, 69), 1, 1500, d*.8), 0, .5); c.out(M, -18.5, .01)
# —— the flood ——
drop(A("burst"), Z("reach"), MAJ, -17.5, BELLM, 0, .25)
c = Cue(N, Z("reach"), Z("half")-.05, B, wet=.2); n = bt(c); club(c, 0, n, .7, .4, .16, .3); low(c, 0, n, MAJ, .6); stabs(c, 0, n, MAJ, .3); tune(c, 0, n, BELLM, .3, -12); c.out(M, -23.5, .3)
c = Cue(N, A("prof"), Z("prof"), 80, wet=.4, tau=.7); n = bt(c); [c.p(I.rhodes(3.6*c.b, m, .7), x, .3) for x in np.arange(0, n-.5, 4) for m in MAJ[int(x//4) % 4][1:]]; [c.p(bell(m-12, .6), q, .4) for q, m in BELLM if q < n-.3]; [c.p(I.brush(.8), q+1, .15) for q in range(0, int(n)-1, 2)]; c.out(M, -26, .3)
c = Cue(N, A("lease"), Z("quiet"), B, wet=.14); n = bt(c); stabs(c, 0, n, MAJ, .5); club(c, 0, n, .5, 0, .14, .3, (0, 1, 2.75)); low(c, 0, n, MAJ, .5, (0, 2.75)); c.out(M, -25, .02)
# —— hush: three tiny notes, a wait, and one more cup ——
c = Cue(N, V["j3"]-.1, DUR, B, wet=.3); [c.p(I.pizz(.2, m), q, .5) for q, m in ((0, 65), (1, 69), (2, 72))]; [c.p(I.pizz(.15, m), q, .3) for q, m in ((4, 72), (5, 69), (6, 65))]; c.out(M, -31, .3)
p = np.abs(M).max(); sf_ = M/max(1, p/.95)
import soundfile as sf; (H/"out").mkdir(exist_ok=True); sf.write(H/"out/score.wav", sf_.astype(np.float32), SR); print("score", round(DUR, 1), "s peak", round(float(p), 2))
(H/"out/instr_credits.txt").write_text(S.credits(["piano", "claps"]) if isinstance(S.credits(["piano"]), str) else "\n".join(S.credits(["piano", "claps"])), "utf-8")
