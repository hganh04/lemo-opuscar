"""Original score of episode 11 -> out/score.wav. Amapiano and Vietnamese strings at 112, G minor pentatonic: a log drum that talks, shakers, a moon-lute hook, brass for the director.
Dad has no beat: a nylon guitar, close, with the same hook four times slower. After the bowl, and while she reads, there is nothing. The first morning turns it all to B flat major."""
import json
from band import *
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
HITS = {e["type"]: e["t"] for e in E["ev"] if e["type"] in ("goldHit", "bowlBreak", "bladeStop")}
B = 112; b = 60/B
TH = [(0, 74, .75), (.75, 77, .25), (1, 79, 1), (2.5, 77, .5), (3, 74, 1), (4, 72, .5), (4.5, 74, .5), (5, 70, 1.5), (7, 67, 1), (8, 70, .75), (8.75, 72, .25), (9, 74, 1), (10.5, 72, .5), (11, 70, 1), (12, 67, .5), (12.5, 70, .5), (13, 72, 2), (15, 74, 1),
      (16, 79, .75), (16.75, 82, .25), (17, 84, 1), (18.5, 82, .5), (19, 79, 1), (20, 77, .5), (20.5, 79, .5), (21, 74, 1.5), (23, 72, 1), (24, 70, .75), (24.75, 72, .25), (25, 74, 1), (26.5, 77, .5), (27, 74, 1), (28, 72, .5), (28.5, 74, .5), (29, 70, 3)]
MI = [(43, 58, 62, 65), (39, 55, 58, 62), (46, 58, 62, 65), (41, 57, 60, 65)]                   # Gm7 Eb Bb F
MA = [(46, 58, 62, 65), (41, 57, 60, 65), (43, 58, 62, 67), (39, 55, 58, 63)]                   # Bb F Gm Eb
def logd(d, m, v=1.):   # the log drum: a hollow knock that falls onto its note and growls when hit hard
    t = T(d+.12); f = mf(m)*(1+1.1*np.exp(-t/.012)+.06*np.exp(-t/.09)); x = np.sin(2*np.pi*np.cumsum(f)/SR+.9*np.sin(2*np.pi*np.cumsum(f)/SR)*np.exp(-t/.07)); return np.tanh(x*2.4*np.exp(-t/(.12+d*.55)))*np.clip((d+.12-t)/.05, 0, 1)*v*.8
LOG = [(0, 0, .5), (.75, 0, .3), (1.5, 12, .25), (1.75, 0, .5), (2.75, -2, .3), (3.5, 0, .4), (4.5, 0, .3), (4.75, 12, .2), (5.5, 0, .5), (6.25, 3, .25), (6.75, 0, .3), (7.5, -2, .4)]
def lute(c, q, m, d, g=.6, pan=-.12, orn=False, v=.85):
    if orn: c.p(pl("pipa", m-2 if m % 12 in (0, 2, 5, 7) else m-3, .12, v*.6), q-.08, g*.5, pan)
    c.p(pl("pipa", m, max(d*c.b, .4), v), q, g, pan); c.p(note("dan_tranh", m, max(d*c.b, .4), .6), q, g*.35, pan+.2)
def tune(c, a, e, ins="lute", g=.6, tr=0, sp=1., skip=0.):
    x = a
    while x < e-.2:
        for q, m, d in TH:
            q = (q-skip)*sp; d *= sp
            if q < 0 or x+q > e-.12: continue
            dd = min(d, e-x-q)
            if ins == "lute": lute(c, x+q, m+tr, dd, g, orn=d >= 1*sp)
            elif ins == "nylon": c.p(note("guitar_nylon", m+tr-12, dd*c.b+.9, .62), x+q, g, -.05); (d >= 1*sp) and c.p(note("guitar_nylon", m+tr-24, dd*c.b+1.2, .4), x+q+.02, g*.5, .05)
            elif ins == "brass": c.p(I.brass(dd*c.b*.9, (m+tr-12, m+tr-24), 1, 3600), x+q, g)
            else: c.p(note(ins, m+tr, dd*c.b*1.08, .75, .05), x+q, g, .15)
        x += (32-skip)*sp
def piano_(c, a, e, ch, g=.18, tr=0):   # the off-beat keys
    for i in range(int((e-a)*2)):
        q = a+i*.5
        if i % 8 in (1, 3, 6): [c.p(I.rhodes(.3, m+12+tr), q, g, .25) for m in ch[int((q-a)//4) % 4][1:]]
def ama(c, a, e, ch=MI, g=1., kick=1, shk=.22, lg=.8, clap=.35):
    for q in np.arange(a, e-1e-6, .25): c.p(note("shaker", 60, .12, .6) if False else hat(.8), q, shk*(1 if q % 1 == .5 else .55 if q % .5 == 0 else .35)*g, .25)
    if kick: [c.p(I.kick(1), q, .8*g) for q in np.arange(a, e-1e-6, 1)]
    if clap: [(c.p(I.clap(1), q, clap*g), c.p(I.wood(79), q+.25, .2*g, -.3)) for q in np.arange(a+1, e-1e-6, 2)]
    x = a
    while x < e-1e-6:
        for q, m, d in LOG:
            if x+q < e-.05: r = ch[int((x+q-a)//4) % 4][0]; r = r-12 if r > 42 else r; c.p(logd(d*c.b+.1, r+m), x+q, lg*g*(1 if q % 2 == 0 else .85))
        x += 8
def pads(c, a, e, ch=MA, g=.2, tr=0, step=4, v=.6):
    for i in range(int((e-a)/step)+1):
        if a+i*step < e-.3: [c.p(note("cellos" if m < 55 else "violas" if m < 62 else "violins", m, min(step, e-a-i*step)*c.b*1.08, v, .25), a+i*step, g, -.3+.2*j) for j, m in enumerate([x+tr for x in ch[i % 4]])]
def stab(c, q, ms, g=.5, d=.18): c.p(I.brass(d, ms, 1, 4200), q, g); [c.p(note("trumpet", m, d, .9), q, g*.35, .2) for m in ms[-2:]]
def run(c, sec, up=True, g=.35, dt=.028, lo=62): P = [x+12*o for o in range(3) for x in (62, 65, 67, 70, 72)]; P = [x for x in P if x >= lo][:15]; P = P if up else P[::-1]; [c.at(note("dan_tranh", m, .7, .55+.02*i), sec+i*dt, g, -.4+.8*i/len(P)) for i, m in enumerate(P)]
# 1 · falling
h = HITS["goldHit"]; c = Cue(N, 0, h-.03, B, .3); d = c.t1; c.at(I.trem(d, (62, 65, 68), 1., -9, 3000, 15), 0, .5); [c.at(I.tom(48-int(i*8/(d/.13)), 1.), i*.13, .25+.35*i*.13/d) for i in range(int(d/.13))]; c.at(sub(d, 43, 1., -14, tau=3.), 0, .4); [c.at(note("violins_trem", 86-i, d/8, .8), i*d/8, .22) for i in range(8)]; c.out(M, -20.5, .004)
# 2 · the director's entrance
c = Cue(N, A("hello")+.3, X("a3", .5)-.1, B, .16, .35); n = c.n; run(c, 0, True, .45); ama(c, 0, n, MI, .9); [stab(c, q, ms, .5, .22) for x in np.arange(0, n, 8) for q, ms in ((0, (55, 58, 62)), (.75, (55, 58, 62)), (1.5, (58, 62, 67)), (4, (51, 55, 58)), (4.75, (51, 55, 58)), (5.5, (53, 57, 60))) for q in (x+q,) if q < n-.2]; tune(c, 0, n, "lute", .55); c.out(M, -21.5, .01)
c = Cue(N, X("a3", .5)-.1, A("knock"), 60, .6, 1.); d = c.t1-c.t0; c.at(I.trem(d, (79, 80), .8, 0, 5000, 14), 0, .3); c.at(note("violins_trem", 82, d, .7), 0, .25); c.out(M, -29, .1)
# 3 · knuckles, then money
c = Cue(N, A("knock"), A("case"), B, .15); n = c.n; ama(c, 0, n, MI, .7, 0, .18, .8, 0); [c.p(note("violins_pizz", m, .25, .7), q, .4, .2) for q, m in ((.5, 74), (1.5, 77), (2.5, 74), (3.5, 72), (4.5, 70), (5.5, 74), (6.5, 77)) if q < n]; c.out(M, -25, .02)
c = Cue(N, A("case")+.3, A("tower"), 96, .5, 1.1); n = c.n; pads(c, 0, n, [(39, 55, 58, 62, 65), (41, 57, 60, 64, 67)], .24, 12, 4, .6); [c.p(I.cel(.4, m), q*.5, .16, -.3+.1*(q % 7)) for q, m in enumerate((86, 89, 91, 94, 91, 98, 94, 89, 86, 91, 94, 98)) if q*.5 < n-.3]; c.out(M, -25.5, .1)
# 4 · eight floors up, one bang
L4 = X("a6")-.15; c = Cue(N, A("tower"), L4, B, .15); n = c.n; [c.p(I.kick(1), q, .6) for q in np.arange(0, n, 1)]; [c.p(hat(1), q, .14, .2) for q in np.arange(0, n, .25)]; [c.p(logd(.2, 31+(0, 0, 3, 5, 7, 7, 10, 12)[int(q/n*8) % 8]), q+f, .7) for q in np.arange(0, n, 2) for f in (0, .75, 1.5) if q+f < n]; [c.p(note("violins_pizz", 62+(0, 3, 5, 8, 10)[i % 5]+12*(i//5 % 2), .2, .7), i*.5, .3+.2*i/(n*2), -.2) for i in range(int(n*2))]; c.at(riser(1.6, 300, 9000), c.t1-c.t0-1.62, .45); c.out(M, -24, .004)
c = Cue(N, L4+.05, A("ask"), B, .2, .5); n = c.n; c.at(hit("clash", None, 1., 2.), 0, .55); c.at(sub(1., 31), 0, .7); run(c, 0, True, .4); ama(c, 0, n, MA, 1.05); tune(c, 0, n, "lute", .62); tune(c, 0, n, "brass", .4); pads(c, 0, n, MA, .16); piano_(c, 0, n, MA, .15); c.out(M, -18.6, .02)
# 5 · the joke, and who pays for it
c = Cue(N, A("laugh"), A("leaf")-.02, B, .12); n = c.n; [c.p(note("tuba", m, .3, .9), q, .7) for q, m in ((0, 43), (1, 38), (2, 43), (3, 38), (4, 39), (5, 34), (6, 41), (7, 36)) if q < n-.1]; [c.p(note("trombone", m, .2, .7), q+.5, .3) for q in np.arange(0, n-.5, 1) for m in (55, 58)]; c.out(M, -25.5, .003)     # and it stops
c = Cue(N, A("leaf")+.25, HITS["bowlBreak"]-.6, 60, .7, 1.6); c.at(note("guitar_nylon", 55, 2.6, .6), 0, .8); c.at(note("guitar_nylon", 62, 2.2, .5), .9, .6); c.out(M, -28, .3)
# 6 · five seconds
q0 = A("quiz"); go = X("q1")+.15; c = Cue(N, q0, Z("quiz"), B, .12); gg = (go-q0)/b; [c.p(logd(.25, 31 if q % 4 < 2 else 27), q+f, .7) for q in np.arange(0, gg-1, 2) for f in (0, .75, 1.5)]; [c.p(hat(1), q, .14, .2) for q in np.arange(0, gg, .5)]; [c.p(I.kick(1), q, .5) for q in np.arange(0, gg, 1)]
for i in range(5): t_ = go-q0+i; c.at(logd(.4, 31+(0, 3, 5, 7, 10)[i]), t_, .9); lt = 67+(0, 3, 5, 7, 10)[i]; c.at(pl("pipa", lt, .4, .9), t_, .6); c.at(pl("pipa", lt, .3, .7), t_+.5, .4); [c.at(hat(1), t_+j*(.25 if i < 3 else .125), .12+.03*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .3); c.out(M, -22.8, .03)
# 7 · two things that match
c = Cue(N, A("badge")+.2, X("c1"), 60, .7, 1.4); d = c.t1-c.t0; c.at(note("contrabass", 31, d, .5, .4), 0, .4); c.at(pl("pipa", 67, 1.5, .6), .1, .4); c.at(pl("pipa", 70, 1.5, .6), 1.15, .45); c.at(note("cellos", 43, d-1., .45, .5), 1.1, .3); c.out(M, -29, .4)
# 8 · two months: his guitar
c = Cue(N, A("bench")-.1, A("sign")+.3, 78, .5, 1.4); n = c.n; [c.p(note("guitar_nylon", m, dd*c.b+1.2, .62), q, .8, -.05) for q, m, dd in ((0, 62, 1), (.75, 65, .3), (1, 67, 1.4), (2.5, 65, .5), (3, 62, 1), (4, 60, .5), (4.5, 62, .5), (5, 58, 1.7), (7, 55, 1), (8, 58, .7), (8.75, 60, .3), (9, 62, 1.4), (10.5, 60, .5), (11, 58, 1), (12, 55, 2)) if q < n-.3]; [c.p(note("guitar_nylon", m, 2.2, .42), q, .45, .1) for q, m in ((0, 43), (2, 50), (4, 39), (6, 46), (8, 46), (10, 41), (12, 43)) if q < n-.5]; c.at(note("cellos", 43, c.t1-c.t0-3, .3, 1.5), 2.5, .12); c.out(M, -24, .6)
# 9 · three hundred names; the rule of the house
c = Cue(N, V["d1"]-.2, X("d1", .68), B, .3, .8); n = c.n; [c.p(logd(.2, 31), q, .7*(q/n*.6+.4)) for q in np.arange(0, n, .5)]; c.at(I.trem(c.t1-c.t0, (55, 56), 1., 2, 1800, 12), 0, .3); c.out(M, -28, .02)
c = Cue(N, V["d3"]+.3, A("eat")+.6, 60, .7, 1.6); d = c.t1-c.t0; [c.at(note("cellos" if m < 55 else "violas", m, d, .4, .8), 0, .2) for m in (39, 46, 55)]; c.at(note("guitar_nylon", 62, 2.2, .5), X("d3", .74)-c.t0, .5); c.out(M, -29, .5)
# 10 · the same sentence
cA, cB = X("d4", .36), X("d4")+.25; c = Cue(N, cA-.03, cB+.12, 78, .6, 1.4); d = c.t1-c.t0; [c.at(note("violas" if m < 62 else "violins", m, d, .45, .4), 0, .2) for m in (58, 62, 65)]; c.at(note("cellos", 46, d, .5, .3), 0, .3); [c.p(note("guitar_nylon", m, 1.5, .6), q, .6) for q, m in ((0, 74), (.75, 77), (1, 79), (2.5, 77), (3, 74)) if q < c.n-.2]; c.out(M, -25, .25)
c = Cue(N, V["e1"]-.3, V["e2"]-.14, 60, .5, 1.); d = c.t1-c.t0; [c.at(note("violins_trem", m, d, .6), 0, .2) for m in (70, 74)]; c.at(note("cellos", 46, d, .5, .3), 0, .3); c.out(M, -27, .004)     # Thầy thinks it is him
c = Cue(N, V["e3"]-.1, A("paper")+.8, 72, .6, 1.5); n = c.n; [c.p(note("guitar_nylon", m, 1.8, .6), q, .7) for q, m in ((0, 58), (1, 62), (2, 65), (3, 70), (4.5, 69), (5, 65)) if q < n-.2]; c.at(note("violas", 58, c.t1-c.t0, .35, .6), 0, .2); c.out(M, -26.5, .7)
# 11 · nothing while she reads. The sky
c = Cue(N, A("air"), HITS["bladeStop"]-.01, 60, .7, 1.6); d = c.t1-c.t0; c.at(note("contrabass", 31, d, .5, .6), 0, .5); c.at(I.trem(d, (67, 68), .9, 5, 2600, 9), .4, .25); c.at(riser(1.4, 200, 7000), d-1.42, .5); c.out(M, -25, .004)
c = Cue(N, HITS["bladeStop"], A("open")+.3, B, .4, .8); n = c.n; c.at(sub(1.2, 31), 0, .9); c.at(hit("gran_cassa", None, 1.), 0, .7); [c.p(I.tom(45 if int(q*4) % 4 else 40, 1.), q, .25+.4*q/n) for q in np.arange(1, n, .25)]; c.at(note("violins_trem", 82, c.t1-c.t0, .8), 0, .25); c.at(riser(1.2, 300, 9000), c.t1-c.t0-1.22, .4); c.out(M, -23, .004)
c = Cue(N, A("open")+.3, A("sign2")+.1, B, .35, .8); n = c.n; c.at(hit("clash", None, .9, 2.4), 0, .5); run(c, 0, True, .4); pads(c, 0, n, MA, .26, 0, 4, .8); pads(c, 0, n, MA, .12, 12, 4, .6); ama(c, 0, n, MA, .55, 1, .2, .8, .25); tune(c, 0, n, "violins", .42); tune(c, 0, n, "lute", .45); c.out(M, -21.5, .35)
c = Cue(N, A("sign2")+.1, A("morning"), 78, .5, 1.3); n = c.n; [c.p(note("guitar_nylon", m, 1.8, .6), q, .7) for q, m in ((0, 58), (1, 65), (2, 70), (3, 74), (4, 53), (5, 60), (6, 65), (7, 69), (8, 55), (9, 62), (10, 67), (11, 70)) if q < n-.2]; c.at(note("violas", 58, c.t1-c.t0, .32, 1.), .5, .16); c.out(M, -26.5, .5)
# 12 · the first morning of the year
m0 = A("morning")+.5; c = Cue(N, A("morning"), m0, 60, .5, 1.); c.at(riser(.5, 300, 6000), 0, .3); c.at(note("gong", 48, 2.5, .5) if False else hit("gong", None, .6, 2.4), .05, .5); c.out(M, -27, .3)
c = Cue(N, m0, A("cha")+.1, B, .3, .7); n = c.n; c.at(hit("clash", None, 1., 2.4), 0, .5); run(c, 0, True, .45); ama(c, 0, n, MA, 1.); tune(c, 0, n, "lute", .6); tune(c, 0, n, "violins", .4); tune(c, 0, n, "flute", .26, 12); tune(c, 0, n, "brass", .3); pads(c, 0, n, MA, .24, 0, 4, .85); piano_(c, 0, n, MA, .14); c.out(M, -20, .5)
c = Cue(N, A("cha")+.1, A("hand"), 78, .5, 1.3); n = c.n; pads(c, 0, n, MA, .16, 0, 4, .45); [c.p(note("guitar_nylon", m, 1.8, .62), q, .75) for q, m in ((0, 74), (.75, 77), (1, 79), (2.5, 77), (3, 74), (4, 72), (4.5, 74), (5, 70), (7, 67), (8, 70), (9, 74)) if q < n-.2]; c.out(M, -25.5, .02)
# 13 · that hand
c = Cue(N, A("hand"), A("blind"), B, .15); n = c.n; [c.p(note("tuba", m, .22, 1.), q, .8) for q, m in ((.3, 43), (1.3, 42), (2.3, 41), (3., 31)) if q < n]; c.at(I.trem(c.t1-c.t0, (79, 80, 82), .8, 1, 5000, 15), .1, .25); c.out(M, -23.5, .01)
c = Cue(N, A("blind"), A("end"), B, .15); n = c.n; [c.p(note("violins_pizz", m, .25, .8), q, .45, -.2) for q, m in ((0, 67), (1, 70), (2, 72), (3, 74), (4, 70), (5, 77)) if q < n-.2]; ama(c, 0, n, MI, .5, 0, .16, .7, 0); c.out(M, -26, .02)
c = Cue(N, A("end"), DUR, B, .18, .4); n = c.n; ama(c, 0, n, MI, 1.); tune(c, 0, n, "lute", .6); piano_(c, 0, n, MI, .16); [stab(c, q, (55, 58, 62), .35) for q in (0, .75, 1.5, 4, 4.75) if q < n]; c.out(M, -20.8, .02)
k = int(.25*SR); M[-k:] *= np.linspace(1, 0, k)[:, None]
import soundfile as sf
M = M/max(1, np.abs(M).max()/.97); sf.write(H/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB")
names = ["dan_tranh", "violins_trem", "violins_pizz", "violins", "violas", "cellos", "contrabass", "flute", "trumpet", "trombone", "tuba", "guitar_nylon", "gong", "clash", "gran_cassa", "claps"]; (H/"out/instr_credits.txt").write_text("\n".join(S.credits(names)))
