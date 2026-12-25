"""Original score of episode 9 -> out/score.wav.
Rule: until the speaker is switched on, music is made of the room (socks, tap, switch, spoon, zip) or it is not there. Then everything at once: vinahouse with a Jersey kick, 140.
One theme, five notes on a đàn bầu (D pentatonic). The tap has been dripping it since the first day."""
import json
from band import *
from foley import FX
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")) if (H/"voice/dur.json").exists() else {}; X = lambda k, u=1.: V[k]+D.get(k, 2.)*u
fxs = lambda n: (lambda x: x/np.abs(x).max())(np.asarray(FX[n][0](), float))
TH = [(0, 69, 1), (1, 71, .5), (1.5, 74, 1.5), (3, 71, 1), (4, 69, 1.5), (5.5, 66, .5), (6, 64, 2), (8, 62, 1), (9, 64, .5), (9.5, 66, 1.5), (11, 69, 1), (12, 71, 1.5), (13.5, 69, .5), (14, 66, 2)]
MIN = {66: 65, 71: 70, 64: 64}   # the same five notes with the light off
def bau(d, m, v=1., frm=-2, vib=.35):   # đàn bầu: one string, touched at a harmonic, the pitch bent with the other hand
    n = int((d+1.2)*SR); t = np.arange(n)/SR; f = mf(m+frm*np.exp(-t/.07)+vib*np.sin(2*np.pi*5.3*t)*np.clip((t-.2)/.35, 0, 1)); p = np.cumsum(f)/SR; x = np.sin(2*np.pi*p)+.28*np.sin(4*np.pi*p)*np.exp(-t/.5)+.16*np.sin(6*np.pi*p)*np.exp(-t/.25)+.05*np.sin(10*np.pi*p)*np.exp(-t/.08); return x*np.exp(-t/(1.+.4*d))*np.clip(t/.006, 0, 1)*np.clip((d+1.2-t)/.4, 0, 1)*v*.6
def snap_(v=1.): return hp(I.clap(1), 1500)*.5*v+np.pad(I.wood(91, .6*v), (0, max(0, len(I.clap(1))-len(I.wood(91)))))[:len(I.clap(1))]
def pluckS(d, m, v=1.): n = int((d+.12)*SR); t = np.arange(n)/SR; f = float(mf(m)); return I.sweeplp(I.saw(I.osc(f, n))+I.saw(I.osc(f*1.007, n)+.4)+.5*np.sign(np.sin(np.pi*f*t)), 700+5200*np.exp(-t/.07))*np.clip(t/.003, 0, 1)*np.exp(-t/(.16+d*.4))*np.clip((d+.12-t)/.08, 0, 1)*v*.28
def donk(d, m, v=1.): t = T(d+.05); f = float(mf(m)); p = np.cumsum(f*(1+1.2*np.exp(-t/.012)))/SR; return np.tanh(2.6*(np.sin(2*np.pi*p+2.2*np.exp(-t/.06)*np.sin(2*np.pi*p*2))))*np.exp(-t/.2)*np.clip((d+.05-t)/.04, 0, 1)*v*.6
def sly(c, a, e, g=1.):   # a landlady's walk: bass, snaps, pizzicato that knows something
    for x in range(int(a), int(e)+8, 8):
        for q, m, d in ((0, 38, .8), (1.5, 38, .3), (2, 41, .8), (3, 45, .5), (3.5, 44, .4), (4, 43, .8), (5.5, 43, .3), (6, 41, .8), (7, 37, .8)):
            if a <= x+q < e-.1: c.p(note("jazz_bass", m, d*c.b, .85), x+q, .62*g)
        for q in (1, 3, 5, 7):
            if a <= x+q < e: c.p(snap_(1), x+q, .34*g, .25)
        for q, m in ((.5, 74), (.75, 77), (2.5, 81), (4.5, 79), (4.75, 77), (6.5, 73)):
            if a <= x+q < e: c.p(note("violins_pizz", m, .25, .7), x+q, .3*g, -.3)
def theme(c, a, e, ins, g=.5, tr=0, sp=1., minor=False, lim=99):
    x = a; k = 0
    while x < e-.3:
        for q, m, d in TH:
            q *= sp; d *= sp; k += 1; m = (MIN.get(m, m) if minor else m)+tr
            if x+q < e-.1 and k <= lim: dd = min(d, e-x-q)*c.b; c.p(ins(dd, m), x+q, g)
        x += 16*sp
CH = [(38, 62, 66, 69), (35, 62, 66, 71), (43, 62, 67, 71), (45, 61, 64, 69)]; CM = [(38, 62, 65, 69), (34, 62, 65, 70), (41, 60, 65, 69), (45, 61, 64, 69)]   # D Bm G A · Dm Bb F A
def club(c, a, e, ch=CM, minor=True, jersey=True, lead=True, g=1., off=0):
    for i in range(int((e-a)/4)+1):
        x = a+i*4; r = ch[(i+off) % 4]; ks_ = (0, 1, 2, 2.75, 3.5) if jersey and i % 2 else (0, 1, 2, 3)
        for q in ks_:
            if x+q < e: c.p(I.kick(1), x+q, 1.05*g)
        for q in range(4):
            if x+q+.5 < e: c.p(donk(.3, r[0]), x+q+.5, .75*g); c.p(hat(1, True), x+q+.5, .2*g, .2)
            if x+q+.75 < e: c.p(donk(.16, r[0]+12), x+q+.75, .42*g)
            for h in (0, .25, .75):
                if x+q+h < e: c.p(hat(1), x+q+h, .1*g, -.2)
        for q in (1, 3):
            if x+q < e: c.p(I.clap(1), x+q, .6*g); c.p(hit("claps", None, .8), x+q, .3*g)
        for q in (0, .75, 1.5, 2.5, 3.25):
            if x+q < e: [c.p(pluckS(.12, m+12), x+q, .22*g, .3*(j-1)) for j, m in enumerate(r[1:])]
    if lead: theme(c, a, e, lambda d, m: pluckS(d, m+12), .62*g, 0, 1., minor); theme(c, a, e, lambda d, m: bau(d, m+12, 1, -3), .34*g, 0, 1., minor)
# 1 · the hook has no music. The day does: a woman who owns the building
c = Cue(N, A("alley"), A("lease"), 104, .14); n = c.n; c.at(hit("clash", None, .8, 1.4), 0, .35); sly(c, 0, n); [c.p(I.kick(1), q, .7) for q in np.arange(0, n, 2)]; c.out(M, -19.5, .03)
c = Cue(N, A("lease"), A("whisper"), 104, .14); n = c.n; sly(c, 0, n, .8); c.out(M, -24.5, .01)
c = Cue(N, A("whisper"), A("depo"), 60, .6, 1.4); d = c.t1-c.t0; c.at(note("contrabass", 26, d, .5, .4), 0, .4); c.at(note("violins_trem", 81, d, .4), .3, .09); c.at(note("violins_trem", 82, d*.4, .6), d*.6, .12); c.out(M, -29, .02)
c = Cue(N, A("depo"), A("quiet")-.1, 104, .14); sly(c, 0, c.n, .8); c.out(M, -25, .01)
# 2 · sống trong im lặng: 110, and everything in it is small
c = Cue(N, A("quiet"), A("quiet")+10*60/110+.92, 110, .16, .35); n = c.n
for i, (q, m, _) in enumerate(TH): 
    if q+2 < n: x = swp_ = np.sin(2*np.pi*np.cumsum(mf(m+12+7*np.clip(T(.09)/.09, 0, 1)**.6))/SR)*np.exp(-T(.09)/.03); c.p(x, 2+q*.5+.0, .55, .3*np.sin(i))
for q in np.arange(0, n, .5): c.p(fxs("sockStep"), q, .3 if q % 1 else .42, -.2)
for q in np.arange(1, n, 2): c.p(fxs("tapeClick"), q, .42, .2)
for q in np.arange(4.75, n, 1): c.p(fxs("spoonT"), q, .16, .3)
for q in np.arange(3, n, 1): c.p(I.kick(1), q, min(.75, .15+.09*(q-3)))
for q in np.arange(5.5, n, 2): c.p(fxs("zipT"), q, .22, -.3)
[c.p(note("jazz_bass", m, .4, .7), q, .4) for q, m in [(x+q, m) for x in (4, 8) for q, m in ((0, 38), (1.5, 38), (2, 41), (3, 45))] if q < n-.1]; c.out(M, -22, .01)
# 3 · night: nothing at all; two notes for good manners
c = Cue(N, V["b1"]-.45, A("friends"), 60, .7, 1.6); c.at(bau(1.4, 69), .1, .5); c.at(bau(1.8, 74), .1+D.get("b1", 1.5)+.25, .45); c.out(M, -30, .3)
c = Cue(N, A("friends"), A("chip"), 104, .12); n = c.n; [c.p(note("contrabass", 38 if q % 4 < 3 else 37, .25, .8), q, .5) for q in np.arange(0, n, 1)]; [c.p(I.wood(84 if q % 1 else 79), q, .2, .3) for q in np.arange(0, n, .5)]; [c.p(note("violins_pizz", m, .2, .7), q, .3, -.3) for q, m in ((0, 74), (.5, 77), (1, 81), (1.5, 86)) if q < n]; c.out(M, -26, .02)
# 4 · four seconds of heroism
off = A("brave")+2.5; c = Cue(N, A("brave")+.12, off, 104, .3, .6); n = c.n; [c.p(I.brass(dd*c.b, (m-12, m-5, m), 1, 5200), q, .6) for q, m, dd in ((0, 62, .4), (.5, 62, .2), (.75, 62, .2), (1, 69, .9), (2, 74, .8), (3, 73, .9)) if q < n]; [c.p(hit("toms", "low_mallet", .7), q, .5) for q in np.arange(0, n, .5)]; c.out(M, -22.5, .02)
c = Cue(N, off, A("under"), 104, .2); c.at(I.bone(.75, 57, 43), .05, .9); c.out(M, -23, .05)
c = Cue(N, X("d1", .3), A("enough"), 104, .2); n = c.n; [c.p(note("jazz_bass", m, .3, .8), q, .5) for q, m in ((0, 38), (.75, 41), (1.5, 45), (2.25, 44), (3, 43)) if q < n]; [c.p(snap_(1), q, .3) for q in np.arange(1, n, 1)]; c.out(M, -26, .02)
# 5 · the same song through a wall, then without the wall
dr = A("drop")+.45; c = Cue(N, A("enough")+.35, Z("enough")-.3, 140, .1); club(c, 0, c.n, lead=False, g=.8); y = np.stack([lp(c.bus.b[:, k], 260, 4) for k in (0, 1)], 1); c.bus.b = y*np.linspace(.4, 1.4, len(y))[:, None]; c.out(M, -27, .005)
c = Cue(N, dr, A("grab"), 140, .1, .3); n = c.n; c.at(hit("clash", None, 1., 2.), 0, .6); club(c, 0, n); [c.p(I.snare(1), n-1+i*.125, .2+.05*i) for i in range(8)]; c.out(M, -14.8, .01)
c = Cue(N, A("grab"), Z("grab")-.02, 140, .1, .3); club(c, 0, c.n, off=2, lead=False, g=.8); y = np.stack([lp(c.bus.b[:, k], 1300) for k in (0, 1)], 1); c.bus.b = y; c.out(M, -21.5, .004)
c = Cue(N, V["d5"]-.35, V["e2"]+.06, 104, .14); sly(c, 0, c.n, .8); c.out(M, -26, .006)
# 6 · ly nào? — nothing. Then the pencil finds her
c = Cue(N, A("rewind")+.28, A("first"), 60/.82, .2, .5); 
for i in range(5): c.at(sub(.5, 38-(i % 2)), i*.82, .7); c.at(note("violins_pizz", 74+(0, 3, 7, 12, 14)[i], .4, .8), i*.82+.3, .5); c.at(rev(note("piano", 62+(0, 3, 7, 8, 11)[i], .5, .7))[:int(.5*SR)], i*.82+.32, .3); [c.at(hat(1), i*.82+k*.205, .16) for k in range(4)]; c.at(I.clap(1), i*.82+.41, .35)
c.out(M, -22, .3)
# 7 · her song
def soft(k0, k1, bpm, lv, chords=CH, beat0=0, lead=lambda d, m: bau(d, m), lg_=.5, gu=.3, st=0., tail=.4, tr=0, sp=1.):
    c = Cue(N, k0, k1, bpm, .5, 1.1); n = c.n
    for i in range(int(n/2)+1):
        r = chords[(i//2) % 4]
        for j, m in enumerate((r[0]+12, r[1], r[2], r[3], r[2], r[1])):
            q = i*2+j/3
            if q < n-.1: c.p(I.rhodes(1.2*c.b, m+tr), q, gu*(1 if j == 0 else .6), -.2+.08*j)
        if st and i % 2 == 0 and i*2 < n: [c.p(note("cellos" if m < 55 else "violas", m+tr, min(4, n-i*2)*c.b, .5, .5), i*2, st, .2) for m in (r[0]+12, r[1], r[2])]
    theme(c, beat0, n, lead, lg_, tr, sp); return c.out(M, lv, tail)
soft(A("first")+.1, A("tea")+.42, 66, -27, beat0=.5, gu=.16)
soft(V["f1"]-.2, A("old"), 60, -30, beat0=99, gu=.0001, st=.3, lg_=0)
soft(A("old"), A("nobody"), 84, -22.5, beat0=0, lead=lambda d, m: note("violins_pizz", m, .5, .7)+0 if False else I.ks(d+.8, m, 1, .5), lg_=.8, gu=.2)
soft(A("nobody"), A("quiz"), 60, -28, beat0=1, gu=.2, lg_=.45)
q0 = A("quiz"); go = X("q2")+.2; c = Cue(N, q0, Z("quiz"), 120, .12)
for i in range(5): t_ = go-q0+i; c.at(I.bass(.3, 38+(0, 3, 5, 7, 10)[i], 1, 1600), t_, .7); c.at(bau(.4, 74+(0, 3, 5, 7, 10)[i], 1, 0), t_, .4); [c.at(fxs("tapeClick"), t_+j*(.5 if i < 3 else .25), .2) for j in range(2 if i < 3 else 4)]; c.at(I.kick(1), t_, .7)
c.at(riser(1.8, 500, 9000), c.t1-c.t0-1.82, .3); c.out(M, -23, .03)
soft(A("answer"), A("rule"), 66, -26.5, beat0=.3, gu=.2, st=.22, lg_=.5)
c = Cue(N, A("rule"), A("pass"), 96, .16); n = c.n
for i in range(int(n/4)+1): r = CH[i % 4]; [c.p(I.rhodes(.5*c.b, m), i*4+q, .22) for q in (0, 1.5, 2.5) for m in r[1:] if i*4+q < n]; [c.p(note("jazz_bass", r[0], .5, .8), i*4+q, .5) for q in (0, 1.5, 2) if i*4+q < n]; [c.p(I.kick(1), i*4+q, .6) for q in (0, 2.5) if i*4+q < n]; [c.p(snap_(1), i*4+q, .32) for q in (1, 3) if i*4+q < n]
c.out(M, -26, .05)
soft(A("pass")+.34, A("rise"), 72, -25.5, beat0=0, gu=.24, st=.2, lg_=.5, tail=.01)
c = Cue(N, A("rise"), A("stay")+.22, 72, .7, 1.8); n = c.n; d = c.t1-c.t0; [c.at(note("violins", m, d, .6, .6), 0, .24, -.3+.2*i) for i, m in enumerate((74, 78, 81))]; [c.at(note("cellos", m, d, .6, .6), 0, .26, .2) for m in (38, 50, 57)]; theme(c, .2, n, lambda dd, m: I.cel(dd, m+12), .42); theme(c, .2, n, lambda dd, m: bau(dd, m), .4); c.at(note("violins_trem", 86, d*.5, .6), d*.5, .12); c.out(M, -23, .004)
c = Cue(N, V["g3"]-.05, X("g3")+.1, 104, .12); n = c.n; [c.p(note("violins_pizz", m, .22, .8), q, .4) for q, m in ((0, 74), (.5, 78), (1, 81), (2, 79), (2.5, 78), (3, 76), (4, 74)) if q < n-.1]; [c.p(note("jazz_bass", m, .3, .8), q, .45) for q, m in ((0, 38), (2, 43), (3, 45), (4, 38)) if q < n-.1]; c.out(M, -27, .01)
c = Cue(N, A("knock")+.6, A("tet"), 92, .14); sly(c, 0, c.n, .6); c.out(M, -27.5, .02)
# 8 · five days to Tết: her song, danced
c = Cue(N, A("tet"), A("end"), 140, .12); n = c.n; [c.p(hit("toms", "low_mallet", .6), q, .5) for q in np.arange(0, n, 1)]; [c.p(I.wood(88), q, .22, .3) for q in np.arange(.5, n, 1)]; theme(c, 0, n, lambda d, m: I.ks(d+.4, m+12, 1, .6), .5); c.at(riser(1., 400, 9000), c.t1-c.t0-1.02, .3); c.out(M, -26, .01)
bt2 = DUR-.62; c = Cue(N, A("end"), bt2, 140, .1, .3); n = c.n; c.at(hit("clash", None, .9, 1.6), 0, .4); club(c, 0, n, CH, False, True, True); [c.p(hit("toms", "low_mallet", .6), q, .35) for q in np.arange(0, n, .5)]; c.out(M, -19.5, .003)
import soundfile as sf
M = M/max(1, np.abs(M).max()/.97); sf.write(H/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB")
names = ["violins_trem", "contrabass", "violins", "violins_pizz", "clash", "jazz_bass", "cellos", "violas", "toms", "piano", "claps"]; (H/"out/instr_credits.txt").write_text("\n".join(S.credits(names)))
