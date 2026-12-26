"""Original score -> out/score.wav, written for this film. Every cue starts on its cut (events.json).
Idea: the tune is a question and an answer. In the world of empty promises the question is asked and nobody answers; wherever something is
given back, a second instrument answers. The last shot leaves the question open."""
import json, sys
from pathlib import Path
import numpy as np, soundfile as sf
sys.path.insert(0, str(Path(__file__).resolve().parent)); from inst import *
H = Path(__file__).resolve().parents[1]; E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR)
S = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "shot"}; D = {e["id"]: e["d"] for e in E["ev"] if e["type"] == "shot"}; X = {k: S[k]+D[k] for k in S}
VO = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; dur = json.load(open(H/"voice/dur.json")); vend = lambda i: VO[i]+dur[i]
master = np.zeros((N, 2)); ev = lambda ty: [e["t"] for e in E["ev"] if e["type"] == ty]
class Cue:
    def __init__(s, t0, t1, bpm, gain=1., wet=.18, hard=True, swing=0., tau=.35):
        s.t0, s.t1, s.b, s.g, s.wet, s.hard, s.sw, s.tau = t0, t1, 60/bpm, gain, wet, hard, swing, tau; s.off = max(0, t0-1); s.bus = Bus(int((t1-s.off+3)*SR))
    def at(s, b): i = np.floor(b*2+1e-6); f = (s.sw/2 if i % 2 == 1 else 0); return s.t0+(b+f)*s.b
    @property
    def beats(s): return (s.t1-s.t0)/s.b
    def p(s, x, b, g=1., pan=0.):
        t = s.at(b)
        if t < s.t1-.02: s.bus.add(x, t-s.off, g, pan)
    def abs(s, x, t, g=1., pan=0.): s.bus.add(x, t-s.off, g, pan)
    def done(s, lv=-25.):   # lv: loudness of the cue in dB RMS over its own length
        y = s.bus.b+(reverb(s.bus.b, tau=s.tau)*s.wet if s.wet else 0); k = int((s.t1-s.off)*SR); r = np.sqrt((y[int((s.t0-s.off)*SR):k]**2).mean())+1e-9; y = y*(10**(lv/20)/r/s.g)
        if s.hard: f = int(.02*SR); y[k-f:k] *= np.linspace(1, 0, f)[:, None]; y[k:] = 0
        a = int(s.off*SR); e = min(N, a+len(y)); master[a:e] += y[:e-a]*s.g
Q = [(0, .5, 64), (.5, .5, 69), (1, .5, 72), (1.5, 1, 71), (2.5, .5, 69), (3, .9, 64)]          # the question
A = [(0, .5, 74), (.5, .5, 72), (1, .5, 71), (1.5, .5, 69), (2, .5, 68), (2.5, .5, 71), (3, .9, 69)]   # the answer
def tune(c, b0, notes, f, g, pan=0., tr=0, k=1.):
    for b, d, m in notes: c.p(f(d*c.b*k*.92, m+tr), b0+b*k, g, pan)
def walk(c, prog, g=.5, f=pizz, start=0):
    for i in range(int(c.beats)+1):
        r = prog[(i//4) % len(prog)]; c.p(f(.32, r+(0, 7, 12, 7)[i % 4]), start+i, g*(1 if i % 2 == 0 else .8), -.1)
def brushes(c, g=.16):
    for i in range(int(c.beats)+1):
        c.p(brush(1, .13), i, g*(1 if i % 2 else .55), .25); c.p(brush(1, .08), i+.5, g*.45, .3)
        if i % 4 == 3: c.p(wood(86), i+.5, g*.6, -.4)
# 1 · the lecture hall: tiptoe swing under the argument
c = Cue(S["slam"]+.28, vend("a6")-.05, 112, .85, .14, swing=.3); walk(c, [45, 45, 50, 52]); brushes(c)
for b0 in (3, 12, 21, 30): tune(c, b0+1, Q, clar, .2, .2)
for b0 in (17, 26): tune(c, b0, [(0, .5, 81), (.5, .5, 80), (1, .7, 76)], vibes, .12, -.3)
c.done(-25)
# 2 · title: question and answer by the whole band
c = Cue(S["title"]+.28, S["circle"]+.05, 126, 1.05, .2, False, .3); c.p(crash(.5), 0); c.p(kick(), 0, .8); [c.p(brass(.24, ch), b, .6, .1) for b, ch in ((0, [57, 60, 64, 69]), (1.5, [57, 60, 64, 69]), (3.5, [56, 59, 64, 68]), (4, [57, 60, 64, 69]), (6, [53, 57, 62, 65]), (7, [52, 56, 59, 64]), (8, [57, 60, 64, 69]))]
tune(c, 0, Q, clar, .34, .2, 12); tune(c, 4, A, brass_ := (lambda d, m: brass(d, [m-12, m])), .3, -.2)
for i in range(8): c.p(kick(), i, .5 if i % 2 == 0 else 0); c.p(snare(), i, .28 if i % 2 else 0); c.p(hat(), i+.5, .16, .3); c.p(tuba(.3, (45, 40)[i % 2]), i, .5)
c.done(-18.5)
# 3 · the chalk circle and the way through
c = Cue(S["circle"]+.1, S["open"], 112, .8, .3); L = X["circle"]-S["circle"]-.1; walk(c, [45], .35); c.abs(trem(L*.62, [57, 60, 63], .35, 7), X["circle"]-L*.62); c.done(-25)
c = Cue(S["open"], S["pWide"], 160, .75, .25); [c.p(arp(.1, 57+[0, 3, 7, 12, 15, 19, 24, 19][i % 8]+i//8*2), i/4, .16+.004*i, np.sin(i)*.5) for i in range(30)]; [c.p(kick(), i, .6) for i in range(8)]; [c.p(tom(45+i % 3*3), i+.5, .4, -.3) for i in range(8)]; c.abs(trem(D["open"], [45, 57, 64], .3, 5), S["open"]); c.done(-25)
# 4 · palace: a waltzing fanfare that asks and gets no answer, cut dead by the king
c = Cue(S["pWide"]+.12, S["pKing"]-.02, 132, .95, .42, True, 0, .6); W = [(0, 1, 64), (1, .5, 64), (1.5, .5, 69), (2, 1, 73), (3, 2, 76), (5, 1, 73), (6, 1, 74), (7, .5, 73), (7.5, .5, 71), (8, 1, 69), (9, 2.6, 71)]
for b, d, m in W: c.p(brass(d*c.b*.9, [m, m-12, m-5], 1, 4200), b, .5, .1)
for i in range(int(c.beats/3)+1): c.p(timp((45, 45, 38, 40)[i % 4]), i*3, .55); [c.p(brass(.12, [57, 61, 64], 1, 1800), i*3+k, .22, -.3) for k in (1, 2)]; c.p(snare(), i*3+2.5, .12)
c.done(-20.5)
c = Cue(S["pKhoa"], S["pSnail"]+.02, 120, .8, .3); c.p(brass(.5, [56, 62, 65, 71], 1, 4800), 0, .8); c.abs(trem(D["pKhoa"]-.1, [56, 62, 65], .4, 1), S["pKhoa"]+.1); c.done(-20.5)
g = ev("gavel"); c = Cue(S["pSnail"], S["quiz"], 120, .8, .35); c.abs(sum(np.pad(timp(40, .16+.03*i, .5), (int(i*.055*SR), int((14-i)*.055*SR))) for i in range(15)), S["pSnail"]+.1, .9); c.abs(bone(.95, 52, 45), g[0]+.18, .34); c.abs(brass(.5, [40, 47, 52]), g[0], .55); c.done(-24)
# 5 · five seconds: the clock takes over the band
go = [e["t"] for e in E["ev"] if e["type"] == "tick"][0]
c = Cue(S["quiz"]+.06, go-.05, 120, .7, .2); walk(c, [40, 41], .34); c.done(-26)
c = Cue(go, go+5, 120, .85, .2)
for i in range(20): c.p(bass(.16, 40+(0, 0, 3, 1)[i//2 % 4]), i/2, .3+.012*i); c.p(arp(.07, 76-(i % 4)+i//4, 1, .2, 2400), i/2+.25, .05+.004*i, .4)
c.done(-26); c = Cue(go+5, S["reason"]+.4, 120, .8, .3, False); [c.p(cel(.5, m), i*.12, .3) for i, m in enumerate((69, 73, 76, 81))]; c.done(-26)
# 6 · nothing came back: the question again, alone
c = Cue(S["reason"]+.1, S["cTilt"], 96, .75, .3, False); tune(c, 0, Q, bassoon, .22, -.15, -12); [c.p(pizz(.4, m), b, .4) for b, m in ((0, 45), (2, 40), (4, 41), (6, 40), (8, 45))]; tune(c, 4.5, [(0, .5, 76), (.5, .5, 75), (1, .5, 74), (1.5, 1.4, 73)], cel, .16, .3); c.done(-26)
# 7 · the castle: lute asks, recorder answers
K = lambda d, m: ks(max(.5, d+.4), m, .9, .6)
def dance(c, n0=0):
    G = [(55, [59, 62, 67]), (52, [59, 64, 67]), (48, [60, 64, 67]), (50, [57, 62, 66])]
    for i in range(int(c.beats/3)+1):
        r, ch = G[(i+n0) % 4]; c.p(K(.6, r-12), i*3, .5, -.2); [c.p(K(.3, m), i*3+b, .2, .15) for b, m in ((1, ch[0]), (1.5, ch[1]), (2, ch[2]), (2.5, ch[1]))]; c.p(tamb(), i*3+1, .1, .4); c.p(tamb(), i*3+2, .14, .4); c.p(tom(43), i*3, .22)
LQ = [(0, 1, 67), (1, .5, 71), (1.5, .5, 74), (2, 1, 79), (3, 1.5, 78), (4.5, .5, 76), (5, 1, 74)]; LA = [(0, 1, 79), (1, .5, 78), (1.5, .5, 76), (2, 1, 74), (3, .5, 72), (3.5, .5, 71), (4, 1, 69), (5, 1.6, 67)]
c = Cue(S["cTilt"]+.1, S["cCorn"], 150, .8, .25); dance(c); tune(c, 0, LQ, K, .34, .1); c.done(-23.5)
c = Cue(S["cTrade"], ev("sneeze")[0]-.02, 150, .8, .25); dance(c); [tune(c, b, LQ, K, .3, .1) or tune(c, b+6, LA, recorder, .2, -.25) for b in range(0, int(c.beats), 18)]; c.abs(trem(min(1.6, D["cSneeze"]*.4), [55, 62, 66], .13, 4), ev("sneeze")[0]-min(1.6, D["cSneeze"]*.4)); c.done(-23.5)
# 8 · three quick worlds: one groove, a step higher each time
for i, k in enumerate(("stone", "sea", "orbit")):
    c = Cue(S[k], X[k], 132, .85, .12); r = 45+i*2; nb = int(c.beats)+1; c.p(crash(.35, 1.2), 0)
    for b in range(nb): c.p(kick(), b, .75); c.p(clap(), b+.0, .3 if b % 2 else 0); [c.p(hat(1, h == 1), b+h/2+.0, .14+.05*h, .3) for h in (0, 1)]; c.p(bass(.15, r+(0, 0, 7, 10)[b % 4]), b, .5); c.p(bass(.12, r+12), b+.5, .34)
    lead = {"stone": lambda d, m: vibes(d, m), "sea": lambda d, m: clar(d, m), "orbit": lambda d, m: arp(d, m, .8, .25, 3600)}[k]; tune(c, .5, [(0, .5, 69), (.5, .5, 72), (1, .75, 76)], lead, .24, .2, i*2); tune(c, 2.5, [(0, .5, 81), (.5, .5, 79), (1, .9, 76)], lead, .24, -.25, i*2); c.done(-20.5)
# 9 · inside the spiral: theremin asks, everything answers
c = Cue(S["def"], S["askVN"], 100, .85, .4, False, 0, .6); CH = [[57, 60, 64, 71], [53, 57, 60, 69], [48, 55, 60, 64], [55, 59, 62, 67]]
for i in range(int(c.beats/4)+1): c.p(pad(4*c.b, CH[i % 4]), i*4, .32); c.p(bass(3.6*c.b, CH[i % 4][0]-12, 1, 500), i*4, .3); [c.p(arp(.12, CH[i % 4][(0, 2, 1, 3, 2, 3, 1, 2)[k]]+12, 1, .25, 2600), i*4+k/2, .05, np.sin(k)*.6) for k in range(8)]
t0, x = theremin([(c.at(b), d*c.b, m+12) for b, d, m in Q]); c.abs(x, t0, .13, .15); t0, x = theremin([(c.at(5+b), d*c.b, m) for b, d, m in A]); c.abs(x, t0, .14, -.15)
pv = [e["t"] for e in E["ev"] if e["type"] == "titleHit2"][1]; c.abs(brass(.7, [60, 64, 67, 72]), pv, .5); c.abs(crash(.35), pv, .8); c.done(-23.5)
c = Cue(S["askVN"], vend("h1")+.12, 100, .7, .4); c.p(pad(D["askVN"], [57, 60, 63]), 0, .35); t0, x = theremin([(c.at(0), .5, 76), (c.at(1), 1.2, 75)]); c.abs(x, t0, .1); c.done(-23.5)
# 10 · Vietnam, room A203: no music at all until the law appears on the screen
c = Cue(S["screen"]+.1, S["sad"], 92, .7, .22, False, .2); PR = [([57, 60, 64, 67], 45), ([53, 57, 60, 64], 41), ([55, 59, 62, 65], 43), ([52, 56, 59, 62], 40)]
for i in range(int(c.beats/2)+1): ch, r = PR[i//2 % 4]; [c.p(rhodes(.7, m), i*2+(.0 if i % 2 == 0 else .5), .1, .1) for m in ch]; c.p(pizz(.4, r+(0 if i % 2 == 0 else 7)), i*2, .4); c.p(brush(1, .14), i*2+1, .13, .3)
c.done(-27)
c = Cue(S["sad"]+.2, S["idea"]+.1, 76, .7, .35, False); tune(c, 0, Q, clar, .2, .1, 0, .8); [c.p(rhodes(1.6, m), 0, .09) for m in (45, 52, 60)]; c.done(-27)
c = Cue(S["idea"], S["offer"], 120, .7, .4, False); it = ev("ideaTing")[0]; [c.abs(cel(.4, m), it-.36+i*.06, .15+.01*i, -.4+i*.1) for i, m in enumerate((57, 60, 64, 69, 72, 76, 81))]; [c.abs(cel(.6, m), ev("glint")[0]+i*.07, .22) for i, m in enumerate((81, 85, 88, 93))]; c.done(-27)
# 11 · the trap: tiptoe, then nothing
c = Cue(S["offer"]+.1, vend("i2")+.02, 108, .75, .12); [c.p(pizz(.3, m), b, .5) for b, m in enumerate((45, 48, 47, 46, 45, 48, 47, 46, 45, 48, 50, 51, 52, 53, 54, 55, 56)) if b < c.beats]; [c.p(wood(80), b+.5, .1, .4) for b in range(int(c.beats))]; c.done(-25)
c = Cue(S["gotcha"]+.02, S["verdict"], 112, .85, .2, swing=.3); walk(c, [45], .5); tune(c, 0, Q, clar, .3, .1, 12); c.done(-25)
# 12 · the answer at last: the tune in major, everybody claps
vt = ev("gavel")[-1]; c = Cue(vt, S["wallet"]+.32, 138, 1.1, .2, False); MQ = [(0, .5, 64), (.5, .5, 69), (1, .5, 73), (1.5, 1, 76), (2.5, .5, 73), (3, .9, 69)]; MA = [(0, .5, 78), (.5, .5, 76), (1, .5, 74), (1.5, .5, 73), (2, .5, 71), (2.5, .5, 73), (3, 1.4, 69)]
c.p(crash(.6), 0); tune(c, 0, MQ, lambda d, m: brass(d, [m, m-12, m-5]), .5, .1); tune(c, 4, MA, lambda d, m: brass(d, [m, m-12]), .42, -.1); tune(c, 4, MA, vibes, .14, .3, 12)
for i in range(int(c.beats)+1): r = (45, 45, 50, 52)[i//2 % 4]; c.p(kick(), i, .7); c.p(clap(), i, .45 if i % 2 else 0); c.p(hat(), i+.5, .16, .3); c.p(tuba(.26, r-(0 if i % 2 == 0 else 5)), i, .5); c.p(brass(.1, [57, 61, 64], 1, 2200), i+.5, .2, -.35)
c.done(-17.5)
c = Cue(S["wallet"]+.3, S["wipe"], 84, .7, .3, False); c.p(bone(1.5, 57, 45), .1, .3); [c.p(tuba(.4, m), b, .4) for b, m in ((2.6, 45), (3.4, 40), (4.2, 33))]; c.done(-24)
# 13 · thirty minutes later: the weather turns, the question stays open
c = Cue(S["wipe"]+.05, S["phone"]+.1, 104, .65, .3, False, .3); walk(c, [45, 41], .4); brushes(c, .1); tune(c, 0, Q, clar, .2, .2); c.abs(trem(1.4, [44, 51, 56], .3, 2), S["phone"]-1.4); c.done(-24.5)
c = Cue(S["phone"]+.1, S["ask"], 96, .75, .4, False, 0, .6); [c.p(timp(m), b, .5) for b, m in ((0, 33), (3, 33), (6, 32), (9, 33))]; c.abs(trem(X["window"]-S["phone"]-.3, [45, 51, 57], .34, 3), S["phone"]+.2); c.done(-24.5)
c = Cue(S["ask"]+.1, S["end"], 104, .6, .4, False); c.p(pad(D["ask"], [57, 58, 64], 1, 900), 0, .3); [c.p(pizz(.4, m), b, .4) for b, m in ((0, 45), (2, 46), (4, 45), (5, 46))]; c.done(-24.5)
c = Cue(S["end"]+.1, DUR, 112, .9, .4, False, .2, .6); walk(c, [45, 41], .4); b1 = (VO["j3"]+.1-c.t0)/c.b; tune(c, b1, Q, lambda d, m: brass(d, [m, m-12]), .32, .1); tune(c, b1, Q, clar, .2, .2, 12); z = ev("titleHit2")[-1]; c.abs(crash(.45), z, .8); c.abs(brass(1.0, [57, 60, 63, 69], 1, 3000), z, .6); c.abs(timp(33, 1, 1.6), z, .6); [c.abs(cel(.6, m), z+.9+i*.16, .2) for i, m in enumerate((76, 81, 84, 83))]; c.done(-21)
f = int(.25*SR); master[-f:] *= np.linspace(1, 0, f)[:, None]
master = np.stack([hp(master[:, k], 32) for k in (0, 1)], 1); pk = np.abs(master).max(1); from scipy.ndimage import maximum_filter1d, uniform_filter1d; master *= uniform_filter1d(np.minimum(1, .85/np.maximum(maximum_filter1d(pk, 480), 1e-9)), 480)[:, None]; (H/"out").mkdir(exist_ok=True); sf.write(H/"out/score.wav", master.astype(np.float32), SR); print("score", round(DUR, 2), "s, rms", round(20*np.log10(np.sqrt((master**2).mean())), 1))
