"""Original score of episode 5 -> out/score.wav. 144 BPM (one beat = 10 frames), felt at half time.
Festival drums and a real dan tranh over a trap low end. Theme on D F G A C: it asks upwards until the gates, and only comes home on the confession, slow and alone."""
import json
from band import *
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
B = 144; b = 60/B; T1W = [.28, .46, .6, .74]   # the same shares as in main.js
drum = lambda v=1.: hit("gran_cassa", None, min(1, .95*v)); tom = lambda n="low_mallet", v=.9: hit("toms", n, v); rim = lambda v=.8: hit("snare", "off", v, .25); clash = lambda v=.8, d=.5: hit("clash", None, v, d)
tr = lambda m, d=.8, v=.8: note("dan_tranh", m, d, v)
THEME = [(0, 74, .75), (.75, 77, .25), (1, 79, .5), (1.5, 81, 1), (2.5, 84, .5), (3, 81, .5), (3.5, 79, .5), (4, 77, 1), (5, 79, .5), (5.5, 74, .5), (6, 72, .5), (6.5, 74, 1.5)]
def tune(c, at, inst="dan_tranh", oc=0, g=.6, sp=1., pan=-.15, notes=THEME):
    for q, m, d in notes:
        x = note(inst, m+oc, d*c.b*sp+.25, .85); c.p(x, at+q*sp, g, pan)
        if inst == "dan_tranh" and d >= 1: c.p(note(inst, m+oc-12, d*c.b*sp+.2, .6), at+q*sp+.02, g*.4, -pan)
def lan(c, a, e, g=1., dbl=False):   # the lion-dance drum: tung tung cac tung / cac cac tung
    pat = [(0, "D", 1), (.5, "D", .8), (1, "K", .7), (1.5, "D", .9), (2, "K", .6), (2.25, "K", .5), (2.5, "K", .7), (3, "D", 1), (3.5, "K", .6)]
    if dbl: pat += [(.25, "K", .35), (.75, "K", .45), (1.25, "D", .5), (1.75, "K", .4), (2.75, "D", .6), (3.25, "D", .5), (3.75, "D", .6)]
    x = a
    while x < e-1e-6:
        for q, k, v in pat:
            if x+q < e: c.p(tom("low_mallet", v) if k == "D" else rim(v), x+q, g*(1.1 if k == "D" else .5)*v, -.1 if k == "D" else .2);
            if x+q < e and k == "D" and q in (0, 3): c.p(drum(v), x+q, g*.8)
        for q, v in ((0, .6), (1.5, .35), (3, .5)):
            if x+q < e: c.p(clash(v, .35), x+q, g*.22*v/.6, .3)
        x += 4
def eight(c, a, e, pat, g=.8):   # 808 line: (beat, midi, length, slide)
    n = max(4, 4*int(np.ceil(max(q+d for q, _, d, _ in pat)/4))); x = a
    while x < e-1e-6:
        for q, m, d, s in pat:
            if x+q < e: c.p(sub(min(d, e-x-q)*c.b, m, 1, s), x+q, g)
        x += n
# 1 · cold open: gong, drum roll, the giant's chord
c = Cue(N, 0, Z("giant"), B, .22); c.at(hit("gong", None, .9), 0, .7); c.at(drum(1), 0, 1.1); c.at(sub(1.2, 26, 1), 0, .8); n = int(c.n)
for i in range(int(A("giant")/b*4)): c.p(tom("low_mallet", .4+.5*i/12), i/4, .35+.05*i, -.2+.4*(i % 2))
g = V["a2"]; c.at(braam(2.0, [26, 38, 45, 50]), g-.3, .8); c.at(drum(1), g, 1.2); c.at(clash(.9, 1.6), g, .5); c.at(note("violins_trem", 74, 2.2, .8), A("giant"), .25, -.4); c.at(note("violins_trem", 75, 2.2, .8), A("giant"), .22, .4); c.out(M, -17.5, .05)
# 2 · A203, ten minutes earlier: a plucked line that tiptoes, a soft trap under it
c = Cue(N, A("phone"), Z("sip"), B, .16); n = c.n
OST = [(0, 62), (.5, 69), (1, 67), (1.5, 65), (2, 69), (2.75, 67), (3, 65), (3.5, 60)]; k = 0
while k < n: [c.p(tr(m-(0 if int(k/4) % 2 else 0), .5, .55+.2*(q % 1 == 0)), k+q, .5, -.25+.12*(i % 4)) for i, (q, m) in enumerate(OST) if k+q < n]; k += 4
s0 = (A("ask")-c.t0)/b; eight(c, np.ceil(s0/4)*4, n, [(0, 38, 1.4, 0), (2.5, 36, .9, 0), (3.5, 41, .4, 0)], .55); groove(c, np.ceil(s0/4)*4, n, (0, 2.5), (2,), .5, ((3.5, 3, 1/6),), .5, .35, .16); c.at(tune and note("flute", 81, 1.0, .5), X("b3")+.05-c.t0, .25, .3); c.at(rev(hit("sus_cymbal", None, .7, 1.2)), X("b4", .5)-1.2-c.t0, .35); c.at(drum(.9), X("b4", .5)-c.t0, .8)
c.out(M, -24.5, .1, None)
# 3 · the lift: everything climbs, then the drop is the title
L = A("lift"); top = L+3.5; c = Cue(N, L, top, B, .15); c.at(riser(3.5, 200, 9000), 0, .7); m_ = 3.5/b
for i in range(int(m_*2)): v = i/(m_*2); c.p(tom("low_mallet", .4+.6*v), i/2, .35+.6*v)
for i in range(int(m_*2)): c.p(rim(.3+.6*i/(m_*2)), m_/2+i/4, .12+.5*i/(m_*2), .2) if m_/2+i/4 < m_-.2 else None
for i, m in enumerate((62, 65, 67, 69, 72, 74, 77, 79)): c.p(note("dan_tranh_trem", m, .6, .8), i*m_/8, .35)
c.at(note("violins_trem", 74, 3.4, .9), 0, .3); c.out(M, -20.5, .02)
c = Cue(N, top, Z("gate"), B, .16); n = c.n; c.at(hit("gong", None, 1), .28, .55); c.at(drum(1), .3, 1.3); c.at(clash(1, 1.2), .3, .55); c.at(braam(1.6, [26, 38, 45]), .3, .5); h = .3/b; lan(c, h, n, .62); eight(c, h, n, [(0, 38, 1.8, 0), (2.5, 38, .7, 0), (4, 34, 1.8, 0), (6.5, 36, .8, 2)], .75); groove(c, h, n, (0, 2.5), (2,), .25, ((3, 6, 1/6),), .7, .7, .22)
tune(c, h, "dan_tranh", 0, .85); tune(c, h, "flute", 12, .34, 1, .25); tune(c, h+8, "dan_tranh", 0, .6); tune(c, h+8, "erhu", 0, .28, 1, .2); c.out(M, -19, .3)
# 3b · the toad: the band is cut off by his stare; under the laugh a fat, crooked march; three names, three drums; Khoa's fanfare, which does not hold
def hihi(c, n, g=1.):
    lan(c, 0, n, .55*g, True); [c.p(note("bassoon_stac", m, .3, .9), q, .6*g) for q, m in enumerate(([38, 45, 39, 45, 38, 44, 37, 44]*4)[:max(0, int(n))])]; [c.p(note("violins_pizz", m, .2, .8), q+.5, .34*g, .3) for q, m in enumerate(([62, 63, 65, 63]*8)[:max(0, int(n-.5))])]
bu = A("meme")+1.25; c = Cue(N, bu, Z("meme")-.35, B, .16); hihi(c, c.n); c.at(drum(1), .32, 1.1); c.out(M, -23, .06)
a = A("allies"); w = [X("t1", u) for u in T1W]; c = Cue(N, a, w[3]-.1, B, .3, .6); d = c.t1-c.t0; c.at(note("cellos", 38, d, .5, .3), 0, .35); [(c.at(drum(1), x-a, 1), c.at(tom("low_mallet", .9), x-a+.02, .7), c.at(braam(.45, [26+i, 38+i, 45+i]), x-a, .4), c.at(clash(.6, .5), x-a, .25)) for i, x in enumerate(w[:3])]; c.at(note("violins_trem", 74, max(.3, w[3]-w[2]), .7), w[2]-a, .22, .3); c.out(M, -23.5, .02)
c = Cue(N, w[3]-.05, Z("allies"), B, .3, .6); c.at(sub(1.2, 26), 0, .7); c.at(note("violins_pizz", 61, .4, .7), X("t1")-c.t0+.1, .5) if X("t1")+.1 < c.t1 else None; c.out(M, -28, .05)
a = A("brave"); v = V["t2"]; e = X("t2"); c = Cue(N, a, Z("brave"), B, .25, .5); [c.at(note("flute", m+12, l, .8), v-.42+q, .4, .2) for q, m, l in ((0, 62, .16), (.16, 65, .16), (.32, 69, .55))]; [c.at(note("bassoon_stac", m, .4, .8), e-a+q, .6) for q, m in ((.08, 49), (.3, 44))]; c.out(M, -25, .04)
c = Cue(N, A("meme2")+.5, Z("meme2"), B, .12); hihi(c, c.n, 1.); c.at(drum(1), .42, 1.1); c.out(M, -22.5, .01)
# 4 · the hearing: one low drum, one long flute, air
c = Cue(N, A("court"), X("c7", .2)-.02, B, .3, .6); n = c.n; k = 0
while k < n: c.p(drum(.7), k, .8); c.p(drum(.4), k+.5, .45); c.p(sub(1.6, 26+(0 if int(k/8) % 2 == 0 else -2), 1), k, .45); c.p(rim(.3), k+6, .15, .3); k += 8 if k < 16 else 4
for q, m, d in ((1, 74, 5), (7, 77, 3), (11, 79, 6), (18, 74, 6), (26, 72, 5), (32, 74, 7), (40, 77, 4), (45, 79, 7), (54, 81, 6), (61, 79, 5)):
    if q < n: c.p(note("flute", m, d*b, .5, .15), q, .24, .2)
for q in np.arange(16, n, 4): c.p(tr(62 if q % 8 else 69, 1.0, .5), q, .3, -.3)
for q in np.arange(24, n, 1): c.p(tr([50, 57, 62, 57][int(q) % 4], .4, .4), q, .22, .1)
c.at(note("cellos", 38, max(1, (c.t1-A("retort"))), .5, .4), A("retort")-c.t0, .4); c.out(M, -25, .02)
# 5 · 8:30 — the floor goes: a held semitone sliding down
v0 = A("vert"); d = Z("vert")-v0; t = T(d); f = mf(50-3.*(t/d)**2); gl = sum(np.sin(2*np.pi*np.cumsum(f*k)/SR)*a for k, a in ((1, .6), (2.01, .3), (3.02, .15), (4.05, .1)))*np.clip(t/.3, 0, 1); c = Cue(N, v0, v0+d, B, .4, .9); c.at(gl, 0, .5); hi = sum(np.sin(2*np.pi*np.cumsum(mf(m+4.*(t/d)**2))/SR) for m in (86, 87))*np.clip(t/.8, 0, 1); c.at(hi, 0, .05); c.at(note("violins_trem", 75, d, .5), 0, .16); c.out(M, -28, .1)
c = Cue(N, A("whisper"), Z("whisper"), B, .5, 1.); c.at(note("erhu", 62, 1.6, .5, .1), .1, .5); c.at(note("erhu", 63, 1.3, .6, .05), 1.3, .5); c.at(sub(2.4, 26), 0, .7); c.at(note("cellos", 38, 2.4, .5, .3), 0, .4); c.out(M, -25.5, .2)
# 6 · line-up: hats and a clock
q0 = A("quiz"); go = X("d1")+.2; c = Cue(N, q0, Z("quiz"), B, .12); n = c.n; gg = (go-q0)/b; groove(c, 0, gg, (0, 1.5), (2,), .5, ((3.5, 4, 1/8),), .7, .5, .25); eight(c, 0, gg, [(0, 38, 1.2, 0), (1.5, 41, .4, 0), (2.5, 36, 1.2, 0)], .6)
[c.p(note("violins_pizz", m, .3, .7), i*.5, .35, -.2+.1*(i % 5)) for i, m in enumerate(([62, 65, 69, 68]*20)[:int(gg*2)])]
for i in range(5): t_ = go-q0+i; c.at(sub(.7, 38+i, 1), t_, .55+.06*i); c.at(note("violins_pizz", 62+i, .3, .8), t_, .5); c.at(note("violins_pizz", 74+i, .3, .8), t_+.5, .35); [c.at(hat(1), t_+j*(.25 if i < 3 else .125), .12+.03*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2.2, 500, 9000), n*b-2.25, .3); c.out(M, -22.5, .05)
# 7 · the alley: half-time noir, upright bass, brushes, muted trumpet
c = Cue(N, A("alley"), Z("show"), 96, .3, .6); n = c.n; W = [38, 41, 43, 44, 45, 43, 41, 40]
for i in range(int(n)+1): c.p(note("jazz_bass", W[i % 8], .5, .8), i, .8); c.p(I.brush(1, .22), i+.02, .16 if i % 2 else .09, .25); c.p(I.brush(1, .09), i+.67, .07, .25)
for q, m, d in ((.7, 69, 1.2), (2.2, 68, .5), (2.8, 65, 2.), (6, 62, 1.), (7.2, 65, .5), (7.8, 68, 2.2), (11, 69, 1.), (12.2, 74, 2.)):
    if q < n-.4: c.p(note("trumpet_mute", m, d*60/96, .6, .03), q, .42, .2)
for q, ms in ((0, (53, 60, 64)), (4, (55, 58, 65)), (8, (53, 60, 64)), (12, (56, 62, 66))):
    if q < n: [c.p(note("vibraphone", m, 1.8, .5), q+.5+i*.04, .2, -.3) for i, m in enumerate(ms)]
c.out(M, -23.5, .15)
c = Cue(N, A("drop")+.42, A("drop")+2.25, B, .6, 1.2); [c.at(note("glass", m, 1.8, .5, .2), i*.28, .3, -.4+.27*i) for i, m in enumerate((74, 81, 86, 89))]; c.at(note("violins_trem", 86, 1.7, .4, .2), 0, .14); c.out(M, -28, .05)
# back to A203 at a run: the lion drums, then a door
z = X("e5")+.4; c = Cue(N, A("back"), z, B, .2, .5); n = c.n; groove(c, 0, n, (0, .75, 1.5, 2.5), (1, 3), .5, ((3, 4, 1/8),), .8, .6, .3); eight(c, 0, n, [(0, 38, .5, 0), (.75, 38, .5, 0), (1.5, 41, .5, 0), (2, 38, .5, 0), (2.75, 44, .5, 0), (3.25, 41, .5, 0)], .7); [c.p(note("violins_spic", m, .2, .8), i*.5, .4, .2) for i, m in enumerate([74, 74, 77, 74, 80, 79, 77, 74]*3) if i*.5 < n-.2]; c.out(M, -21.5, .02)
c = Cue(N, z, z+1.2, B, .4, .9); c.at(sub(1.1, 26), 0, .8); c.at(note("trombone", 38, .7, .9), 0, .4); c.out(M, -23, .1)
c = Cue(N, A("dumb"), Z("dumb"), B, .25); [c.p(note("bassoon_stac", m, .3, .8), q, .6) for q, m in ((1, 50), (2.5, 56), (4.5, 50), (5, 49))]; [c.p(note("violins_pizz", m, .25, .6), q, .3, .3) for q, m in ((1.5, 62), (3, 68), (4.75, 74))]; c.out(M, -27, .1)
# 8 · A203: a single low string; the same minute again is the ostinato played backwards
c = Cue(N, A("cold"), Z("cold"), B, .4, .8); c.at(note("cellos", 38, Z("cold")-A("cold"), .5, .3), 0, .5); c.at(note("contrabass", 26, Z("cold")-A("cold"), .5, .3), 0, .4); c.at(note("violins_trem", 81, 1.6, .4, .2), X("f1", .46)-c.t0, .2); c.out(M, -28, .05)
c = Cue(N, A("replay"), Z("replay"), B, .2); n = c.n; k = 0
while k < n: [c.p(rev(tr(m, .45, .7)), k+q, .5, .25-.12*(i % 4)) for i, (q, m) in enumerate([(3.5-q, m) for q, m in OST]) if k+q < n]; k += 4
h = X("f2", .32)-c.t0; c.at(sub(1.6, 26), h, .9); c.at(note("trombone", 38, .5, .9), h, .5); c.at(note("trombone", 44, .9, .9), h+.0, .3); eight(c, np.ceil(h/b), n, [(0, 38, 1, 0), (1.5, 37, .4, 0), (2, 36, 1.6, 0)], .6); groove(c, np.ceil(h/b), n, (0, 1.5), (2,), .5, (), .6, .5, .2); c.out(M, -22.5, .06)
c = Cue(N, A("deny"), Z("deny"), B, .2); [c.p(note("bassoon_stac", m, .3, .8), q, .6) for q, m in ((.5, 50), (1.5, 49), (2.5, 48), (3.5, 47), (4.5, 46), (5.5, 45))]; [c.p(note("violins_pizz", m, .25, .6), q, .3, .3) for q, m in ((1, 65), (2, 64), (3, 63), (4, 62), (5, 61))]; c.out(M, -25.5, .1)
# 9 · three gates: the festival drum at double speed, a step up for every gate; each slam cuts the band for a beat
t0 = X("f4", .1); G = [("g1", .94), ("g2", .96), ("g3", .96)]; ed = [t0]+[X(g, u) for g, u in G]
for i in range(3):
    a, e = ed[i]+(.62 if i else 0), ed[i+1]; c = Cue(N, a, e, B, .12); n = c.n; r = 2*i; lan(c, 0, n, .8, True); eight(c, 0, n, [(0, 38+r, .9, 0), (1, 38+r, .4, 0), (1.5, 41+r, .4, 0), (2, 43+r, .9, 0), (3, 36+r, .9, 0)], .8); groove(c, 0, n, (0, .75, 2.5), (1, 3), .25, ((3.5, 4, 1/8),), .8, .5, .2)
    [c.p(note("violins_spic", m+r+(12 if (j//8) % 2 else 0), .16, .9), j*.5, .42, -.25) for j, m in enumerate(([62, 62, 65, 62, 67, 65, 62, 60]*20)[:int(n*2)])]; [c.p(note("trombone_stac", 38+r, .3, .9), q, .4) for q in np.arange(0, n-.3, 4)]; c.at(riser(min(1.2, (e-a)*.5), 400, 9000), (e-a)-min(1.2, (e-a)*.5), .3); c.out(M, -19.5, .015)
    h = e+.0; c = Cue(N, h, h+.6, B, .3, .5); c.at(sub(.6, 26), 0, 1); c.at(drum(1), 0, 1); c.at(braam(.5, [38+r, 44+r]), .1, .5); c.out(M, -17.5, .15)
c = Cue(N, ed[3]+.65, Z("g4"), B, .5, 1.); d = c.t1-c.t0; [c.at(note("cellos", m, d, .45, .5), 0, .3) for m in (38, 45)]; k = X("g4", .78)-c.t0; [c.at(tr(m, 1.4, .5), .6+i*.83, .32, -.2) for i, m in enumerate((74, 72, 69, 67, 65, 62)) if .6+i*.83 < k-.3]; c.at(drum(.8), k, .7); c.at(sub(1.2, 26), k, .6); c.out(M, -26, .3)
# 10 · the confession: the theme at a third of its speed, one string, room around it
w = A("why"); c = Cue(N, w, Z("conf2")+.25, 54, .55, 1.3); d = c.t1-c.t0; sl = [(0, 74, .75), (.75, 77, .25), (1, 79, .5), (1.5, 81, 1.4), (3, 79, .5), (3.5, 77, .5), (4, 74, 1.6), (6, 72, .5), (6.5, 74, 1.3), (8, 77, .5), (8.5, 79, .5), (9, 81, 1), (10, 84, .6), (10.6, 81, .5), (11.2, 79, .5), (11.8, 77, .6), (12.5, 74, 2.5)]; s = (d*54/60-1.2)/15
for q, m, l in sl: c.p(tr(m-12, l*s*60/54+1.2, .6), .9+q*s, .62, -.1)
f3 = X("h2")-w; [c.at(note("cellos", m, d-f3, .4, 1.2), f3, .22) for m in (50, 57)]; h3 = X("h3", .56)-w; [c.at(note("violas", m, d-h3+.5, .4, .9), h3, .2) for m in (65, 69)]; [c.at(note("violins", m, d-h3, .35, 1.2), h3+.6, .16, .3) for m in (74, 81)]; c.out(M, -25.5, .5)
# 11 · sun, cheer, three signatures: the whole street comes out, and stops dead on the number
c = Cue(N, X("h4")+.05, X("i2")+.06, B, .14); n = c.n; c.at(clash(1, 1.4), 0, .5); lan(c, 0, n, .7, True); eight(c, 0, n, [(0, 38, .9, 0), (1.5, 38, .4, 0), (2, 41, .9, 0), (3, 43, .8, 0), (4, 34, 1.4, 0), (5.5, 34, .4, 0), (6, 36, 1.6, 2)], .75); groove(c, 0, n, (0, 1.5, 2.5), (1, 3), .25, ((3.5, 4, 1/8),), .75, .7, .2)
for k in np.arange(0, n, 8): tune(c, k, "dan_tranh", 0, .75); tune(c, k, "flute", 12, .34, 1, .3); tune(c, k, "piccolo", 12, .12, 1, -.3)
c.out(M, -19.5, .008)
c = Cue(N, A("zero"), Z("zero"), B, .4, .7); c.at(note("dan_tranh", 62, 1.2, .8), X("i3")+.05-c.t0, .6) if X("i3")+.05 < c.t1 else None; c.at(note("violins_pizz", 61, .4, .7), .6, .5); c.at(sub(1.6, 25), V["i3"]-c.t0, .5); c.out(M, -29, .1)
# 12 · the yard: as if an army had arrived, and it is milk tea
a = A("yard"); c = Cue(N, a+.15, Z("yard"), 72, .35, .9); n = c.n; c.at(riser(.5, 300, 9000), 0, .3); s0 = .5
for i, (m, ms) in enumerate((( 38, (62, 65, 69)), (34, (62, 65, 70)), (36, (60, 64, 67)), (38, (62, 66, 69)))):
    q = s0/c.b+i*1.25
    if q < n: d = 1.3*c.b; c.p(braam(d, [m-12, m, m+7]), q, .55); c.p(drum(1), q, 1.1); [c.p(note("violins", x+12, d, .85, .05), q, .3, -.3) for x in ms]; [c.p(note("horn", x-12, d, .9, .03), q, .32, .25) for x in ms]; c.p(tom("low_mallet", .8), q+.75, .6); c.p(tom("low_mallet", .9), q+1., .7); c.p(clash(.8, 1.), q, .35)
c.out(M, -18.5, .4)
# 13 · the small print: the tiptoe line again, then the question is left hanging
c = Cue(N, A("fine"), DUR, B, .2); n = c.n; h = (V["j2"]-c.t0)/b; c.at(I.vibes(.6, 61), .34, .3); k = 1.
while k < n-3.5:
    [c.p(tr(m, .5, .6), k+q, .5, -.25+.12*(i % 4)) for i, (q, m) in enumerate(OST) if k+q < n-3]; k += 4
eight(c, h, n-3, [(0, 38, 1.4, 0), (2.5, 36, .9, 0), (3.5, 41, .4, 0)], .6); groove(c, h, n-3, (0, 2.5), (2,), .5, ((3.5, 3, 1/6),), .6, .5, .2); [c.p(tr(m, 1.8, .8), n-3+i*.12, .5) for i, m in enumerate((62, 69, 74, 80))]; c.p(sub(1.0, 38), n-3, .8); c.p(drum(.9), n-3, .8); c.out(M, -22.5, .02)
k = int(.35*SR); M[-k:] *= np.linspace(1, 0, k)[:, None]
import soundfile as sf
M = M/max(1, np.abs(M).max()/.97) if np.abs(M).max() > .97 else M; sf.write(H/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB")
names = ["dan_tranh", "dan_tranh_trem", "flute", "piccolo", "erhu", "gong", "gran_cassa", "toms", "snare", "clash", "claps", "sus_cymbal", "violins", "violins_trem", "violins_pizz", "violins_spic", "violas", "cellos", "contrabass", "trombone", "trombone_stac", "trumpet_mute", "horn", "jazz_bass", "vibraphone", "bassoon_stac", "glass"]; (H/"out/instr_credits.txt").write_text("\n".join(S.credits(names)))
