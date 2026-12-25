"""Original score of episode 7 -> out/score.wav. Synthwave at 128: arpeggios, a gated snare, analogue brass for the hero who isn't one.
One theme (A minor, up to the C and down again). Whenever the other Linh is in the picture the same theme is heard backwards; when the lawyer tells the truth it is a slow song for strings; the class gets it in C major."""
import json
from band import *
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
B = 128; b = 60/B
TH = [(0, 76, .75), (.75, 81, .25), (1, 81, 1), (2, 83, .5), (2.5, 84, 1), (3.5, 83, .5), (4, 79, 1.5), (5.5, 76, .5), (6, 81, 2), (8, 76, .75), (8.75, 81, .25), (9, 81, 1), (10, 83, .5), (10.5, 84, 1), (11.5, 86, .5), (12, 88, 2), (14, 86, .5), (14.5, 84, .5), (15, 83, 1)]
CHD = [(45, 57, 60, 64), (41, 57, 60, 65), (48, 55, 60, 64), (43, 55, 59, 62)]     # Am F C G, one bar each
sn = lambda v=1.: (lambda s: np.concatenate([np.tanh(2.2*np.pad(I.snare(1), (0, int(.02*SR)))+.5*bp(rng.standard_normal(int(.3*SR)), 700, 6000)[:int(.3*SR)]), np.zeros(1200)]))(0)*v*.8   # gated: full, then cut
def lead(d, m, v=1., vib=.12): n = int((d+.25)*SR); t = np.arange(n)/SR; f = mf(m+vib*np.sin(2*np.pi*5.4*t)*np.clip(t/.3, 0, 1)); x = I.saw(I.osc(f, n))+I.saw(I.osc(f*1.006, n)+.3)+.6*I.saw(I.osc(f*.5, n)); return I.sweeplp(x, 900+4200*np.exp(-t/.35))*np.clip(t/.012, 0, 1)*np.clip((d+.25-t)/.22, 0, 1)*v*.22
def arps(c, a, e, g=.14, oc=12, step=.25, pat=(0, 1, 2, 3, 2, 1, 2, 3), tr=0):
    for i in range(int((e-a)/step)): ch = CHD[int(i*step//4) % 4]; c.p(I.arp(.11, ch[pat[i % 8]]+oc+tr+(12 if i % 8 in (3, 7) else 0)), a+i*step, g*(1 if i % 4 == 0 else .72), .35*np.sin(i*.9))
def bass8(c, a, e, g=.55, tr=0, step=.5):
    for i in range(int((e-a)/step)): r = CHD[int(i*step//4) % 4][0]-12+tr; c.p(I.bass(step*c.b*.85, r+(12 if i % 2 else 0), 1, 1500), a+i*step, g)
def four(c, a, e, g=1., snv=.6, hats=.22):
    for q in np.arange(a, e-1e-6, 1): c.p(I.kick(1), q, .95*g); c.p(hat(1, True), q+.5, hats*g, .2)
    for q in np.arange(a+1, e-1e-6, 2): c.p(sn(1), q, snv*g)
def theme(c, a, e, ins="lead", g=.6, tr=0, notes=TH, sp=1.):
    x = a
    while x < e-.3:
        for q, m, d in notes:
            q *= sp; d *= sp
            if x+q < e-.1:
                dd = min(d, e-x-q)*c.b; c.p(lead(dd, m+tr) if ins == "lead" else I.brass(dd, (m+tr-12, m+tr-5, m+tr), 1, 5200) if ins == "brass" else note(ins, m+tr, dd+.2, .7, .08), x+q, g)
        x += 16*sp
def back_theme(d, g=.5, tr=-12, r=1.):   # the theme played on glass, recorded, and run backwards
    n = int(d*SR); y = np.zeros(n+SR*3); 
    for q, m, _ in TH[:14]:
        i = int(q*.42*r*SR); s = pl("music_box", m+tr, 1.8, .7)
        if i < n: y[i:i+len(s)] += s[:len(y)-i]
    y = y[:n]; return rev(y)*np.clip(np.arange(n)/SR/.2, 0, 1)*np.clip((n-np.arange(n))/SR/.1, 0, 1)*g
# 1 · the door: a pulse in the wall; she answers it backwards
c = Cue(N, 0, A("other")+.42, B, .3, .6); n = c.n; [c.p(I.kick(1), q, .9) for q in np.arange(0, n, 1)]; [c.p(I.bass(.16, 33 if q % 4 < 3 else 32, 1, 700), q*.5, .5) for q in range(int(n*2))]; c.at(note("violins_trem", 81, c.t1, .7), 0, .26, -.4); c.at(note("violins_trem", 80, c.t1, .6), .3, .2, .4); c.at(riser(1.4, 300, 9000), c.t1-1.4, .45); c.out(M, -21.5, .02)
c = Cue(N, A("other")+.42, A("slam")+.14, B, .5, 1.); d = c.t1-c.t0; c.at(braam(1.6, [21, 33, 45, 46]), 0, .8); c.at(back_theme(d, .8), 0, .5); c.at(note("contrabass", 33, d, .5, .3), 0, .3); c.at(sub(1.2, 21), V["a3"]-c.t0+D["a3"]*.6, .7); c.out(M, -23.5, .02)
# 2 · transformation: everything sparkles, the snare can't wait
t3 = X("b1", .72); c = Cue(N, A("trans"), t3, 150, .25, .5); n = c.n; [c.p(I.arp(.09, m), i*.25, .2, .3*np.sin(i)) for i in range(int(n*4)) for m in ((72, 76, 79, 84, 88, 84, 79, 76)[i % 8]+(2 if i*.25 > n/2 else 0),)]; [c.p(I.cel(.5, (84, 88, 91, 96)[i % 4]+(2 if i*.5 > n/2 else 0)), i*.5, .22, -.3) for i in range(int(n*2))]; [c.p(I.kick(1), q, .7) for q in np.arange(0, n, 1)]; [c.p(I.snare(1), n-4+i*.25, .18+.03*i) for i in range(16)]; c.at(riser(1.5, 400, 9000), c.t1-c.t0-1.5, .4); [c.at(note("violins", m, c.t1-c.t0, .6, .3), 0, .18, -.2) for m in (72, 79)]; c.out(M, -22, .01)
c = Cue(N, t3, A("fly"), B, .3, .6); [c.at(I.brass(.2, ms, 1, 5200), q, .6) for q, ms in ((0, (57, 64, 69)), (.24, (57, 64, 69)), (.48, (60, 67, 72)))]; c.at(I.brass(max(.3, c.t1-c.t0-.75), (62, 69, 74), 1, 5200), .72, .7); c.at(hit("clash", None, 1., 1.6), 0, .5); c.at(sub(1., 33), 0, .8); c.out(M, -19.5, .05)
# 3 · the flight: full synthwave
c = Cue(N, A("fly"), A("freeze"), B, .22, .5); n = c.n; c.at(hit("clash", None, 1., 2.), 0, .5); four(c, 0, n, 1., .7); bass8(c, 0, n, .6); arps(c, 0, n, .15); theme(c, 0, n, "brass", .42); theme(c, 0, n, "lead", .5); [c.p(I.tom(m), 7+i*.25, .5) for i, m in enumerate((57, 52, 48, 45))]; c.out(M, -17.3, .02)
# 4 · she stops it. A bass that has all the time in the world
c = Cue(N, V["b2"]-.3, A("scrawl"), 92, .25, .5); n = c.n; [c.p(note("jazz_bass", m, d*c.b, .85), q, .6) for q, m, d in [(x+q, m, d) for x in range(0, int(n)+8, 8) for q, m, d in ((0, 45, .9), (1.5, 45, .4), (2, 48, .9), (3, 43, .9), (4, 41, .9), (5.5, 41, .4), (6, 40, .9), (7, 44, .9))] if q < n-.3]; [c.p(I.rhodes(1.8*c.b, m), q+.5+j*.02, .22, -.2+.12*j) for q in np.arange(0, n-1, 4) for j, m in enumerate((60, 64, 67, 71) if int(q/4) % 2 == 0 else (57, 60, 64, 68))]; [c.p(I.wood(88), q, .3, .3) for q in np.arange(1, n, 2)]; [c.p(hat(1), q, .16, .2) for q in np.arange(0, n, .5)]; c.out(M, -25, .02)
c = Cue(N, A("scrawl"), A("mask"), B, .15); n = c.n; [c.p(sn(1), i*.25, .2+.04*i) for i in range(int(n*4))]; c.at(I.brass(.3, (57, 63, 69), 1, 4200), .72, .7); c.out(M, -21.5, .01)
m1 = X("b5", .8); c = Cue(N, A("mask"), m1, B, .5, 1.); d = c.t1-c.t0; c.at(back_theme(d, .8, -12, .8), 0, .45); c.at(note("cellos", 45, d, .6, .6), 0, .3); c.at(note("violins_trem", 76, d, .6), 0, .16); c.at(note("violins_trem", 82, d*.5, .8), d*.5, .2); c.at(riser(1.6, 200, 9000), d-1.6, .5); c.out(M, -25, .01)
# 5 · the puppet waltz
c = Cue(N, m1, A("rider"), 168, .35, .7); n = c.n; c.at(braam(1.2, [21, 33, 39]), 0, .8); s = 1.; W = [(45, 60, 64), (44, 59, 64), (45, 60, 64), (41, 57, 60), (40, 56, 62), (40, 56, 62)]; L = [(0, 76, 1), (1, 75, 1), (2, 76, 1), (3, 80, 2), (5, 76, 1), (6, 81, 1), (7, 80, 1), (8, 81, 1), (9, 84, 2), (11, 81, 1), (12, 83, 1), (13, 82, 1), (14, 83, 1), (15, 80, 3)]
for i in range(int(n/3)+1): r, x1, x2 = W[i % 6]; c.p(note("contrabass", r-12 if r > 40 else r, .5, .9), i*3, .6) if i*3 < n else None; [c.p(note("violins_pizz", m, .25, .7), i*3+k, .28, .2) for k in (1, 2) for m in (x1+12, x2+12) if i*3+k < n]; c.p(I.kick(1), i*3, .9) if i*3 < n else None; c.p(I.clap(1), i*3+2, .35) if i*3+2 < n else None
[c.p(pl("music_box", m+12, .8, .8), q, .4, -.2) for q, m, _ in L if q < n]; [c.p(I.clar(d*c.b, m-12), q, .22) for q, m, d in L if q < n]; [c.p(pl("music_box", m+12, .8, .8), q+18, .4, -.2) for q, m, _ in L if q+18 < n]; c.out(M, -20.5, .02)
# 6 · morning: something light, plucked and wrong
c = Cue(N, A("rider"), X("c4")+.06, 118, .14); n = c.n; [c.p(note("violins_pizz", m, .25, .8), q, .4, -.2) for x in range(0, int(n)+8, 8) for q, m in [(x+q, m) for q, m in ((0, 69), (.5, 72), (1, 76), (2, 74), (2.5, 72), (3, 71), (4, 72), (4.5, 69), (5, 65), (6, 67), (6.5, 71), (7, 74))] if q < n-.3]; [c.p(note("jazz_bass", m, .3, .8), q, .5) for q, m in [(x+q, m) for x in range(0, int(n)+8, 8) for q, m in ((0, 45), (2, 48), (4, 41), (6, 43))] if q < n]; [c.p(I.kick(1), q, .6) for q in np.arange(0, n, 2)]; [c.p(I.clap(1), q, .4) for q in np.arange(1, n, 2)]; [c.p(hat(1), q, .15, .2) for q in np.arange(.5, n, 1)]; c.at(riser(1.2, 300, 9000), c.t1-c.t0-1.2, .3); c.out(M, -23, .01)
c = Cue(N, X("c4")+.06, A("empty"), B, .35, .7); d = c.t1-c.t0; c.at(I.brass(.9, (57, 64, 72), 1, 5200), 0, .7); c.at(hit("clash", None, 1., 1.6), 0, .5); c.at(sub(1.1, 33), 0, .8); [c.at(I.cel(.6, m), .1+i*.09, .22) for i, m in enumerate((96, 93, 91, 88, 84, 81, 79, 76))]; c.out(M, -20.5, .05)
c = Cue(N, A("empty"), A("quiz"), 60, .5, 1.); g0 = .14; [c.at(note("violins_pizz", 81-i-(i//3), .35, .8), g0+i*.18, .5, .3*np.sin(i*2)) for i in range(9)]; [c.at(note("contrabass", 45-i, .3, .8), g0+i*.18, .3) for i in range(9)]; c.at(I.rhodes(3., 45), g0+1.75, .5); c.at(I.rhodes(3., 56), g0+1.8, .3); s = V["c6"]-c.t0; [c.at(I.rhodes(2.2, m), s+q, .28) for q, ms in ((0, (45, 60, 64)), (1.7, (41, 57, 60)), (3.2, (40, 56, 59))) for m in ms]; c.out(M, -28, .2)
# 7 · five seconds; the rule
q0 = A("quiz"); go = X("d1")+.2; c = Cue(N, q0, Z("quiz"), B, .12); gg = (go-q0)/b; bass8(c, 0, gg, .4); [c.p(hat(1), q, .18, .2) for q in np.arange(0, gg, .5)]; c.at(back_theme(go-q0, .5), 0, .2)
for i in range(5): t_ = go-q0+i; c.at(I.bass(.3, 45+i, 1, 1800), t_, .7); c.at(I.arp(.12, 81+i), t_, .4); c.at(I.arp(.1, 81+i), t_+.5, .26); [c.at(hat(1), t_+j*(.25 if i < 3 else .125), .13+.03*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .32); c.out(M, -22.5, .03)
c = Cue(N, A("rule"), A("news"), B, .16); n = c.n; hf = (X("d2", .5)-c.t0)/b; four(c, 0, hf, .7, .4); bass8(c, 0, hf, .45); arps(c, 0, hf, .14); c.at(note("violins_trem", 80, max(.3, (n-hf)*b), .7), hf*b, .2); c.at(sub(1., 32), hf*b, .8); [c.p(I.kick(1), q, .7) for q in np.arange(hf+1, n, 1)]; [c.p(I.bass(.14, 32, 1, 900), q, .5) for q in np.arange(hf, n, .5)]; c.out(M, -23.5, .02)
# 8 · the race: the same song, faster, with everything
R = 152; c = Cue(N, A("news"), A("slide")+.95, R, .16); n = c.n; [c.p(I.kick(1), q, .9) for q in np.arange(0, n, 1)]; bass8(c, 0, n, .6, 0, .25); arps(c, 0, n, .13, 12, .25); [c.p(sn(1), q, .5) for q in np.arange(1, n, 2)]; c.at(note("violins_trem", 81, c.t1-c.t0, .8), 0, .18); c.at(riser(1.6, 300, 9000), c.t1-c.t0-1.6, .45); c.out(M, -20, .01)
c = Cue(N, V["e2"]-.05, A("chase")+.02, R, .2); c.at(braam(.8, [33, 45, 52]), .0, .6); c.out(M, -23, .03)
w0 = A("wave")+.8; c = Cue(N, A("chase"), A("wave")+.34, R, .2, .5); n = c.n; c.at(hit("clash", None, 1., 1.6), 0, .5); four(c, 0, n, 1., .75); bass8(c, 0, n, .6, 0, .25); arps(c, 0, n, .14); theme(c, 0, n, "brass", .45); theme(c, 0, n, "lead", .4, 0); c.out(M, -17.8, .02)
c = Cue(N, w0, A("late"), R, .5, 1.); d = c.t1-c.t0; [c.at(note("violins", m, d, .8, .1), 0, .3, -.3) for m in (76, 81)]; [c.at(note("horn", m, d, .8, .1), 0, .3, .3) for m in (57, 64)]; [c.p(I.cel(.6, m), i*.5, .24, .4*np.sin(i)) for i, m in enumerate((81, 84, 88, 93, 96, 93, 88, 84, 86, 89, 93, 98)) if i*.5*c.b < d-.1]; c.at(sub(1.2, 33), 0, .7); c.out(M, -21, .15)
# 9 · the tower: nothing but the clock, and her; then the doors
c = Cue(N, A("late"), A("known")+.06, B, .6, 1.4); d = c.t1-c.t0; c.at(note("contrabass", 33, d, .6, .4), 0, .4); c.at(back_theme(d, .8, -12, .7), 0, .4); c.at(note("violins_trem", 81, d, .5), .3, .1); c.out(M, -27, .01)
c = Cue(N, A("known")+.06, A("ink"), B/2, .4, .9); n = c.n; d = c.t1-c.t0; c.at(hit("gran_cassa", None, 1.), 0, 1.1); c.at(hit("clash", None, .9, 1.6), 0, .4); [c.p(hit("toms", "low_mallet", .8), q, .6) for q in np.arange(0, n, .5)]; theme(c, .2, n, "horn", .42, -12, TH, .5); [c.at(note("cellos", m, d, .8, .05), 0, .3) for m in (45, 52)]; [c.at(note("violins", m, d-.1, .7, .2), .1, .2, -.3) for m in (76,)]; c.out(M, -21.5, .02)
c = Cue(N, A("ink"), A("ink")+1.5, R, .3); d = 1.5; c.at(note("violins_trem", 80, d, .8), 0, .3); c.at(note("violins_trem", 81, d, .8), 0, .3); c.at(riser(1.5, 200, 9000), 0, .5); c.out(M, -23.5, .01)
c = Cue(N, A("ink")+1.5, A("crack")+1.32, B, .7, 1.6); d = c.t1-c.t0; c.at(sub(1.6, 26), 0, 1.); c.at(note("contrabass", 33, d, .5, .2), 0, .3); c.at(back_theme(d, .8, -12, .5), .1, .4); c.at(riser(1., 300, 9000), d-1., .4); c.out(M, -24, .005)
# 10 · her song: the theme, forwards, slow
ex = A("crack")+1.32; c = Cue(N, ex+.55, A("ten"), 66, .6, 1.3); n = c.n; d = c.t1-c.t0; [c.at(note("cellos", m, d, .4, .8), 0, .28) for m in (45, 52)]; [c.p(note("piano", m, 1.8, .5), q, .5) for q, m in ((.2, 69), (1.2, 76), (2.2, 74), (3.2, 72)) if q < n-.2]; c.out(M, -28, .3)
c = Cue(N, A("ten"), A("walls"), 72, .5, 1.1); n = c.n; CH2 = [(45, 60, 64), (41, 60, 65), (48, 60, 64), (43, 59, 62)]
for i in range(int(n/2)+1):
    ch = CH2[i % 4]; [c.p(note("piano", m, 2*c.b, .55), i*2+j*.5, .42, -.15) for j, m in enumerate((ch[0], ch[1], ch[2], ch[1]+12)) if i*2+j*.5 < n-.2]
    yr = (A("why")-c.t0)/c.b
    if i*2 < n-.5: [c.p(note("cellos" if m < 55 else "violas", m, 2.2*c.b, .5, .3), i*2, .22, .2) for m in ch]
[c.p(note("violins", m, d_*c.b*1.1, .6, .12), .5+q, .3, -.2) for q, m, d_ in [(q*1.0, m, d_) for q, m, d_ in TH] if .5+q < n-.6]; g_ = (X("f5", .55)-c.t0)/c.b; [c.p(I.cel(.8, m), g_+i*.25, .2) for i, m in enumerate((84, 88, 91, 96, 100)) if g_+i*.25 < n]; c.out(M, -25, .4)
# 11 · the wall: claps in the dark, a drum roll, then C major and nobody holds back
fl = A("walls")+1.0; ht = fl+.95; c = Cue(N, fl-.1, ht, 140, .2); d = ht-c.t0; [c.at(hit("toms", "low_mallet", .5+.5*i/14), i*d/14, .4+.03*i) for i in range(14)]; c.at(riser(d, 200, 9000), 0, .4); c.out(M, -21.5, .01)
def party(t0, t1, lv, br=True, tr=3, tail=.03):
    c = Cue(N, t0, t1, 140, .16); n = c.n
    for q in np.arange(0, n, 1): c.p(I.kick(1), q, 1.); c.p(I.bass(.13, CHD[int(q//4) % 4][0]-12+tr, 1, 2200), q+.5, .7); c.p(I.bass(.1, CHD[int(q//4) % 4][0]+tr, 1, 2200), q+.75, .5); c.p(hat(1, True), q+.5, .2, .2)
    [c.p(I.clap(1), q, .6) for q in np.arange(1, n, 2)]; arps(c, 0, n, .13, 12, .25, tr=tr); theme(c, 0, n, "lead", .5, tr)
    if br: theme(c, 0, n, "brass", .42, tr); c.at(hit("clash", None, 1., 2.), 0, .5)
    c.out(M, lv, tail)
party(ht, X("g1", .74), -18.5); party(X("g1", .74), A("scope"), -18.5)
c = Cue(N, A("scope"), A("offer"), 140, .16); n = c.n; [c.p(I.kick(1), q, .7) for q in np.arange(0, n, 2)]; arps(c, 0, n, .14, 12, .5, tr=3); bass8(c, 0, n, .4, 3); [c.p(hat(1), q, .16, .2) for q in np.arange(.5, n, 1)]; c.out(M, -24, .1)
# 12 · one more signature? The bass is back; she takes her time as well
c = Cue(N, A("offer"), A("read"), 92, .25, .5); n = c.n; [c.p(note("jazz_bass", m, .8*c.b, .85), q, .6) for q, m in ((0, 45), (1.5, 45), (2, 48), (3, 43), (4, 41), (5.5, 41), (6, 40)) if q < n-.2]; [c.p(I.rhodes(1.8*c.b, m), .5+j*.02, .22) for j, m in enumerate((60, 64, 67, 71))]; [c.p(I.wood(88), q, .3, .3) for q in np.arange(1, n, 2)]; c.out(M, -25, .02)
p2 = X("h2", .34); c = Cue(N, A("read"), p2, B, .2); [c.at(I.brass(.12, (57+i, 64+i, 69+i), 1, 5200), i*.16, .6) for i in range(3)]; c.at(riser(max(.4, p2-A("read")-.45), 300, 9000), .45, .4); c.out(M, -22, .01)
ct = X("i1", .44); c = Cue(N, p2, ct, B, .2); n = c.n; c.at(hit("clash", None, 1., 1.6), 0, .5); four(c, 0, n, .95, .6); bass8(c, 0, n, .55); theme(c, 0, n, "lead", .42); arps(c, 0, n, .13); y = c.bus.b; c.out(M, -20.5, .02)
def melt(x, sec=1.4): n = len(x); u = np.arange(n)/SR; pos = np.where(u < sec, u-.32*u*u/sec/1.0, 0); pos = pos*SR; i = np.clip(pos.astype(int), 0, n-2); f = pos-i; return (x[i]*(1-f)[:, None]+x[i+1]*f[:, None])[:int(sec*SR)]
c = Cue(N, ct, A("end")+.3, 100, .5, 1.); d = c.t1-c.t0; t = T(d); [c.at(np.sin(2*np.pi*np.cumsum(mf(m-7*np.clip(t/d, 0, 1)**2+.3*np.sin(2*np.pi*3*t)))/SR)*np.clip(t/.1, 0, 1), 0, .2) for m in (69, 72, 76)]; c.at(note("violins_pizz", 81, .3, .8), .1, .3); c.out(M, -27, .1)
c = Cue(N, A("end")+.3, DUR, 100, .4, .9); n = c.n; [c.p(I.kick(1), q, .8) for q in np.arange(0, n, 2)]; [c.p(I.clap(1), q, .35) for q in np.arange(1, n, 2)]; [c.p(lp(I.bass(.4, CHD[int(q//4) % 4][0]-12, 1, 700), 500), q, .8) for q in np.arange(0, n, 1)]; [c.p(I.vibes(.8, m), q, .35, .2) for q, m, _ in TH if q < n-.3]; [c.p(lp(I.arp(.12, CHD[int(i*.5//4) % 4][i % 4]+12), 1800), i*.5, .2) for i in range(int(n*2))]; c.out(M, -22.5, .02)
k = int(.25*SR); M[-k:] *= np.linspace(1, 0, k)[:, None]
import soundfile as sf
M = M/max(1, np.abs(M).max()/.97); sf.write(H/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB")
names = ["piano", "violins_trem", "contrabass", "violins", "violins_pizz", "clash", "jazz_bass", "cellos", "violas", "gran_cassa", "toms", "horn"]; (H/"out/instr_credits.txt").write_text("\n".join(S.credits(names)))
