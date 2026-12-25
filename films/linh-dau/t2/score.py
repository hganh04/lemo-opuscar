"""Episode 2: UK garage at 132, D minor, written for this film: a skipping two-step kick, an organ stab, a round sub that slides, and a harpsichord that writes letters. The paper war has drums and low brass and plays the same tune in long notes; when he comes home a cello has it alone."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 132; b = 60/B; SH_ = .08; U = lambda i, v=.8, a=0.: (lambda m, d: note(i, m, d+.04, v, a))
CH = [(38, (57, 62, 65, 69)), (34, (58, 62, 65, 69)), (41, (57, 60, 65, 69)), (36, (55, 60, 64, 70))]
HOOK = [(0, 74, .7), (.75, 77, .4), (1.5, 76, .4), (2, 74, .4), (2.75, 69, .9), (4, 74, .7), (4.75, 77, .4), (5.5, 79, .4), (6, 77, 1.4), (8, 81, .7), (8.75, 79, .4), (9.5, 77, .4), (10, 76, .4), (10.75, 72, .9), (12, 74, .4), (12.75, 76, .4), (13.5, 77, .4), (14, 76, .4), (14.75, 73, .9)]
SLOW = [(0, 74, 1), (1, 77, 1), (2, 76, .5), (2.5, 74, 1.5), (4, 69, 2), (6, 74, 1), (7, 77, 1), (8, 79, 1), (9, 77, 3), (12, 81, 1), (13, 79, 1), (14, 77, .5), (14.5, 76, 1.5), (16, 72, 2), (18, 74, 1), (19, 76, 1), (20, 73, 1), (21, 74, 3)]
def organ(m, d): n = int((d+.05)*SR); t = np.arange(n)/SR; f = float(mf(m)); return (np.sin(2*np.pi*f*t)+.6*np.sin(4*np.pi*f*t)+.35*np.sin(6*np.pi*f*t)+.25*np.sin(8*np.pi*f*t)*np.exp(-t/.05))*np.exp(-t/.16)*np.clip(t/.002, 0, 1)*np.clip((d+.05-t)/.04, 0, 1)*.4
def reese(m, d): n = int((d+.06)*SR); t = np.arange(n)/SR; f = float(mf(m)); return np.tanh(1.7*(lp(I.saw(f*t)+I.saw(f*1.009*t), 420)+1.1*np.sin(2*np.pi*f*t)))*np.clip(t/.005, 0, 1)*np.clip((d+.06-t)/.06, 0, 1)*.6
def ukg(c, a, e, g=1., kick=1., sn=1., hats=1.):
    for x in np.arange(a, e-.01, 4.):
        for q in (0, 1.5+SH_, 2.75, ): kick and x+q < e and c.p(I.kick(1), x+q, .9*g*kick*(1 if q == 0 else .8))
        for q in (1, 3): sn and x+q < e and (c.p(I.clap(1), x+q, .5*g*sn, .05), c.p(I.snare(.8), x+q, .34*g*sn))
        for q in np.arange(0, 4, .5): hats and x+q+(SH_ if q % 1 else 0) < e and c.p(hat(1, q % 2 == 1.5), x+q+(SH_ if q % 1 else 0), (.2 if q % 1 else .1)*g*hats, .2)
        for q in (.75+SH_, 2.25+SH_, 3.75+SH_): hats and x+q < e and c.p(I.wood(88), x+q, .12*g*hats, -.35)
def bassl(c, a, e, g=.7):
    for i in range(int(np.ceil((e-a)/4))):
        r = CH[i % 4][0]
        for q, m, d in ((0, 0, .9), (1.5+SH_, 0, .3), (2.25, 12, .3), (2.75, 7, .5), (3.5, 12, .35)): a+i*4+q < e-.05 and c.p(reese(r+m, d*c.b), a+i*4+q, g)
def stabs(c, a, e, g=.3):
    for i in range(int(np.ceil((e-a)/4))):
        for q in (.75, 1.5+SH_, 2.5+SH_, 3.75): a+i*4+q < e-.05 and [c.p(organ(m, .14), a+i*4+q, g, .22) for m in CH[i % 4][1]]
def full(c, a, e, g=1., lead="harpsichord", hk=.5): ukg(c, a, e, g); bassl(c, a, e, .62*g); stabs(c, a, e, .3*g); lead and seq(c, U(lead, .9), HOOK, hk*g, -.05, a, 16, e)
def march(c, a, e, g=1.):
    for x in np.arange(a, e-.01, 4.):
        for q in (0, 1.5, 2, 3, 3.5): x+q < e and c.p(I.tom(38, 1), x+q, .75*g*(1 if q in (0, 2) else .6), -.1)
        for q, v in ((1, 1), (1.75, .5), (2.5, .6), (3, 1), (3.25, .5), (3.5, .6), (3.75, .7)): x+q < e and c.p(I.snare(.8), x+q, .3*g*v, .15)
S0 = lambda: riser(1.5, 250, 9000)
# 1 · one letter, one army
go = X("a1")+.12; c = Cue(N, 0, V["a1"]-.05, 92, .4, 1.); n = c.n; march(c, 0, n); c.at(braam(1.3, (38, 45, 50)), 0, .6); c.out(M, -22.5, .2)
c = Cue(N, V["a1"]-.05, go, 60, .5, 1.2); L = c.t1-c.t0; c.at(note("contrabass", 38, L, .6, .1), 0, .4); c.at(note("violins_trem", 74, L, .6, .3), 0, .16); [c.at(I.timp(38, .7), s, .4) for s in np.arange(0, L-.05, .5)]; c.out(M, -27.5, .02)
c = Cue(N, go, Z("arrows"), 60, .5, 1.); L = c.t1-c.t0; c.at(I.brass(L, (62, 65, 68), 1, 3600), 0, .45); c.at(riser(L, 200, 8000), 0, .4); c.out(M, -21.5, .003)
# 2 · the cup
t0 = X("b1", .5); hitc = t0+1.15; c = Cue(N, A("cup")+.05, t0, B, .16); n = c.n; ukg(c, 0, n, .7); stabs(c, 0, n, .26); seq(c, U("harpsichord", .8), HOOK, .35, -.05, 0, 16, n); c.out(M, -26, .01)
c = Cue(N, t0, hitc, 60, .3); L = c.t1-c.t0; c.at(note("violins_trem", 81, L, .8, .05), 0, .25); c.at(riser(L, 250, 7000), 0, .4); c.out(M, -26, .003)
c = Cue(N, hitc+.05, A("claim")+.05, B, .18, .4); n = c.n; full(c, 0, n, 1.1, "trumpet", .4); seq(c, U("harpsichord", .9), HOOK, .4, .15, 0, 16, n); c.at(hit("clash", None, .9, 2.), 0, .4); c.out(M, -20, .02)
# 3 · five billion; the letter
c = Cue(N, A("claim")+.05, A("dictate"), B, .18); n = c.n; k = (X("b2")+.2-c.t0)/b; [c.p(note("violins_pizz", m, .2, .8), q+x, .35, .2) for x in np.arange(0, k, 4) for q, m in ((.5, 69), (1.5, 74), (2.5, 77), (3.5, 74)) if q+x < k-.2]; bassl(c, 0, k-.3, .5); c.p(I.brass(.4, (62, 65, 68), 1, 4200), k, .5); [c.p(reese(m, .4), k+q, .6) for q, m in ((0, 38), (1, 37), (2, 36), (3, 35)) if k+q < n-.3]; c.out(M, -26, .05)
c = Cue(N, A("dictate")+.05, A("delete"), B, .16); n = c.n; ukg(c, 0, n, .55, kick=.8, sn=.5); bassl(c, 0, n, .5); seq(c, U("harpsichord", .8), HOOK, .42, -.05, 0, 16, n); c.out(M, -26.5, .02)
e = X("c3"); c = Cue(N, V["c3"]-.05, e, B, .16); n = c.n; bassl(c, 0, n, .55); [c.p(I.wood(88), q, .2, .3) for q in np.arange(.5, n, 1)]; c.out(M, -28, .02)
KEYS = [e+.1+(i*.42 if i < 3 else 1.26+(i-3)*.15) for i in range(11)]; c = Cue(N, e+.05, A("ant"), 60, .3, .6); [c.at(note("harpsichord", 81-i*2, .3, .9), t-c.t0, .5) for i, t in enumerate(KEYS)]; [c.at(I.kick(1), t-c.t0, .7) for t in KEYS]; c.at(note("contrabass", 38, c.t1-c.t0, .6, .2), 0, .35); c.out(M, -25, .02)
c = Cue(N, V["c4"]-.1, A("march")-.05, 104, .28); n = c.n; [c.p(note("jazz_bass", m, .4, .85), q, .7) for x in np.arange(0, n, 8) for q, m in ((x, 38), (x+1.5, 41), (x+2, 43), (x+3.5, 44), (x+4, 45), (x+5.5, 43), (x+6, 41), (x+7, 40)) if q < n-.2]; [c.p(I.wood(79), q, .18, .3) for q in np.arange(1, n, 2)]; c.out(M, -28, .05)
mk = X("c6")+.06; c = Cue(N, A("march")+.45, mk, 112, .3, .6); n = c.n; march(c, 0, n, .6); seq(c, U("piccolo", .7), [(q, m-0, d) for q, m, d in HOOK], .3, .1, 0, 16, n); c.out(M, -26.5, .02)
c = Cue(N, mk, A("lips"), 112, .35, .8); n = c.n; march(c, 0, n, .9); seq(c, U("trumpet", .85), HOOK, .4, 0, 0, 16, n); [c.p(note("french_horn", m, 1.9*c.b, .8), q, .25, -.2) for q, ms in ((0, (50, 57, 62)), (2, (46, 53, 58))) for m in ms if q < n-1]; c.out(M, -21.5, .02)
# 4 · the other side
c = Cue(N, A("lips")+.1, A("caught"), 66, .6, 1.8); n = c.n; [c.p(sub(1.2, m, 1.), q, .6) for q, m in ((0, 38), (2, 37), (4, 36)) if q < n-.4]; seq(c, U("harpsichord", .7), [(1.1, 74, 1), (1.6, 77, .5), (2.1, 76, .5), (2.6, 74, .5), (3.1, 69, 2)], .4, 0, 0, None, n); c.at(note("violas", 57, c.t1-c.t0, .4, .6), 0, .16); c.out(M, -26.5, .1)
c0 = X("d2")+.15; c = Cue(N, A("caught")+.1, c0, 92, .4, 1.); n = c.n; [c.p(I.timp(38+(i % 2), .8), q, .45+.3*q/n) for i, q in enumerate(np.arange(0, n, .5))]; c.at(note("violins_trem", 73, c.t1-c.t0, .7, .5), 0, .2); c.out(M, -26, .01)
c = Cue(N, c0, c0+.72, 60, .4, .8); c.at(sub(.7, 45, 1., -14), 0, .8); c.at(note("violins_trem", 86, .7, .7, .05), 0, .15); c.out(M, -25, .003)
c = Cue(N, c0+.75, A("phone")-.02, 60, .6, 1.8); L = c.t1-c.t0; c.at(braam(1.8, (38, 44, 50)), 0, .55); c.at(note("contrabass", 38, L, .7, .3), .4, .4); c.at(note("organ_soft", 50, L-.5, .6, .5), .5, .22); c.at(note("organ_soft", 56, L-.5, .6, .5), .5, .18); [c.at(I.timp(38, .9), s, .5) for s in np.arange(1.4, L-.3, 1.3)]; c.out(M, -27, .1)
c = Cue(N, A("phone")+.3, A("quiz"), B, .16); n = c.n; ukg(c, 0, n, .55, sn=.6); bassl(c, 0, n, .6); [c.p(I.snare(1), q, .05+.4*(q-(n-4))/4) for q in np.arange(max(0, n-4), n, .25)]; c.out(M, -26, .01)
# 5 · five seconds
q0 = A("quiz"); go = X("q1")+.15; c = Cue(N, q0, Z("quiz"), B, .14); gg = (go-q0)/b; ukg(c, 0, gg-.5, .5); bassl(c, 0, gg-.5, .5)
for i in range(5): t_ = go-q0+i; m = 62+(0, 3, 5, 7, 8)[i]; c.at(I.kick(1), t_, .8); c.at(I.clap(1), t_+.5, .4); c.at(note("harpsichord", m, .3, .9), t_, .6); c.at(note("harpsichord", m+12, .2, .8), t_+.5, .4); c.at(reese(m-24, .35), t_, .6); [c.at(hat(1), t_+j*(.25 if i < 3 else .125), .12+.03*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .3); c.out(M, -23, .03)
c = Cue(N, A("rule"), A("home")-.05, B, .18); n = c.n; k = (X("q2", .3)+.6-c.t0)/b; ukg(c, k % 4, n, .55); bassl(c, k % 4, n, .5); stabs(c, k % 4, n, .22); seq(c, U("harpsichord", .85), HOOK, .35, -.05, k % 4, 16, n); [c.p(note("french_horn", m, 1.8*c.b, .7), k % 4+x+q, .14, -.2) for x in np.arange(0, n, 16) for q, ms in ((0, (50, 57, 62)), (4, (46, 53, 58)), (8, (53, 57, 60)), (12, (48, 55, 60))) for m in ms if k % 4+x+q < n-2]; c.out(M, -25.5, .3)
# 6 · he comes home
c = Cue(N, A("home")+.4, A("spot")-.05, 64, .7, 2.); n = c.n; seq(c, U("cello", .55, .08), [(q, m-24, d) for q, m, d in SLOW], .5, 0, .2, None, n-1); k = (A("tape")+.5-c.t0)/c.b; [c.p(note("upright", m, 2.4*c.b, .32), q, .42, -.15) for x in np.arange(0, n, 16) for q, ms in ((x, (50, 57, 65)), (x+4, (46, 53, 62)), (x+8, (53, 57, 60)), (x+12, (48, 55, 64))) for m in ms if q < n-1]; seq(c, U("music_box", .6), [(q*.5, m, .8) for q, m, d in SLOW], .22, .2, k, None, n-1); c.out(M, -27.5, .5)
c = Cue(N, A("spot")+.1, A("army"), B, .18); n = c.n; [c.p(I.kick(1), q, .5+.3*q/n) for q in np.arange(0, n, 1)]; [c.p(I.snare(1), q, .05+.4*(q-(n-6))/6) for q in np.arange(max(0, n-6), n, .25)]; [c.p(note("violins_spic", 62+(i % 4)*3, .15, .8), i*.5, .25, -.1) for i in range(int(n*2))]; c.at(S0(), c.t1-c.t0-1.52, .35); c.out(M, -26, .003)
c = Cue(N, A("army"), A("army")+2.22, 92, .4, 1.); n = c.n; [c.p(I.tom(38, .8), q, .5) for q in np.arange(0, n, 1)]; c.at(note("ocarina", 74, .6, .7), 1.23, .4); c.at(note("ocarina", 69, .7, .7), 1.7, .4); c.out(M, -27, .003)
c = Cue(N, A("army")+2.28, A("glass"), 132, .3, .8); n = c.n; march(c, 0, n, 1.1); ukg(c, 0, n, .8); seq(c, U("trumpet", .95), HOOK, .42, 0, 0, 16, n); seq(c, lambda m, d: note("trombone", m-12, d+.04, .9), HOOK, .3, -.2, 0, 16, n); bassl(c, 0, n, .5); c.at(hit("clash", None, .95, 2.), 0, .45); c.out(M, -19.5, .02)
# 7 · behind the glass
g4 = X("g1", .43); c = Cue(N, A("glass")+.1, g4, 105, .3); n = c.n; [c.p(sub(.5, 38, .9), q, .5) for q in np.arange(0, n, 2)]; [c.p(I.wood(88), q, .16, .3) for q in np.arange(1, n, 2)]; seq(c, U("harpsichord", .7), [(q, m-12, d) for q, m, d in HOOK], .3, 0, 0, 16, n); c.out(M, -28.5, .003)
c = Cue(N, X("g1")+.15, A("saved")-.02, 60, .6, 1.8); L = c.t1-c.t0; c.at(note("violas", 57, L, .4, 1.), 0, .16); c.at(note("violins", 81, L, .35, 1.), 0, .1); [c.at(sub(1.3, m, .9), s, .5) for s, m in ((.2, 38), (V["g2"]-c.t0, 37), (V["g4"]-c.t0, 34))]; c.at(note("harpsichord", 74, .8, .6), X("g4")-c.t0+.1, .35); c.at(note("harpsichord", 73, 1.2, .6), X("g4")-c.t0+.45, .35); c.out(M, -29, .05)
c = Cue(N, X("h1", .42), A("never")+.05, B, .18, .4); n = c.n; full(c, 0, n, 1.05); seq(c, U("trumpet", .85), HOOK, .3, .1, 0, 16, n); c.at(hit("clash", None, .9, 2.), 0, .35); c.out(M, -21.5, .01)
dr = X("h2")+.35; c = Cue(N, A("never")+.1, dr, 105, .35, .8); n = c.n; [c.p(note("jazz_bass", m, .45, .85), q, .7) for x in np.arange(0, n, 8) for q, m in ((x, 38), (x+1.5, 38), (x+2, 41), (x+3.5, 40), (x+4, 38), (x+5.5, 33), (x+6, 36), (x+7, 37)) if q < n-.2]; [c.p(I.brush(1), q, .22, .2) for q in np.arange(1, n, 2)]; seq(c, U("harpsichord", .7), HOOK, .3, 0, 2, 16, n); c.out(M, -28, .01)
c = Cue(N, dr+.1, A("next"), 60, .7, 2.); L = c.t1-c.t0; c.at(note("harpsichord", 74, 1., .7), .55, .4); c.at(note("harpsichord", 77, 1., .7), .72, .35); c.at(note("harpsichord", 85, 1.6, .7), .9, .3); c.at(sub(1.6, 38, .9), .55, .5); c.at(note("violins_trem", 86, L, .4, .3), 0, .1); c.out(M, -27.5, .2)
c = Cue(N, A("next")+.4, V["j3"]-.02, B, .18); n = c.n; k = (V["j2"]-.1-c.t0)/b; ukg(c, 0, k, .5, sn=.4); bassl(c, 0, k, .45); [c.p(note("harp", m, 1.2, .7), k+i*.12, .3, -.2+.04*i) for i, m in enumerate((62, 65, 69, 74, 77, 81, 86, 89))]; [c.p(note("violins_pizz", m, .2, .7), q+x, .3, .2) for x in np.arange(k+2, n, 4) for q, m in ((.5, 74), (1.5, 77), (2.5, 81), (3.5, 77)) if q+x < n-.2]; c.out(M, -27, .05)
e = X("j3"); c = Cue(N, V["j3"]-.02, DUR, B, .22, .5); n = c.n; k = (e+.15-c.t0)/b; ukg(c, 0, k, .5, sn=.4); bassl(c, 0, k, .45); m1 = min(n-1.2, k+6); full(c, k, m1, 1.05); seq(c, U("trumpet", .85), HOOK, .3, .1, k, 16, m1); c.at(hit("clash", None, .9, 2.), k*b, .35); c.p(I.brass(.3, (62, 65, 69, 74), 1, 5000), m1, .55); c.p(reese(38, .4), m1, .7); c.p(note("harpsichord", 86, .5, .9), m1, .4); c.out(M, -21.5, .3)
done(M)
