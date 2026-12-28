"""Original score of episode 6 -> out/score.wav. Drift phonk at 144 BPM: a pitched cowbell, a dirty 808, chopped rests; a western stand-off in the middle; a music box when the friends are gone.
The cowbell riff sits on E minor and always starts one beat late, as somebody who follows you does."""
import json
from band import *
E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); M = np.zeros((N, 2))
SH = {e["id"]: e for e in E["ev"] if e["type"] == "shot"}; A = lambda k: SH[k]["t"]; Z = lambda k: SH[k]["t"]+SH[k]["d"]; V = {e["id"]: e["t"] for e in E["ev"] if e["type"] == "vo"}; D = json.load(open(H/"voice/dur.json")); X = lambda k, u=1.: V[k]+D[k]*u
B = 144; b = 60/B
def bell(d, m, v=1.):   # the phonk cowbell: two squares a fifth-and-a-bit apart, clipped
    n = int((d+.12)*SR); t = np.arange(n)/SR; f = float(mf(m)); x = np.sign(np.sin(2*np.pi*f*t))+.8*np.sign(np.sin(2*np.pi*f*1.482*t)); return np.tanh(1.3*bp(x, 380, 5200))*np.exp(-t/(.07+d*.35))*np.clip((d+.12-t)/.05, 0, 1)*v*.5
def dirt(d, m, v=1., slide=0): x = sub(d, m, 1, slide, 4.5, .7); return np.tanh(1.8*(x+.25*hp(np.tanh(6*x), 200)))*v*.7
RIFF = [(1, 76, .5), (1.5, 76, .25), (2, 79, .5), (2.5, 76, .5), (3, 74, .5), (3.5, 71, .5), (5, 76, .5), (5.5, 78, .25), (6, 79, .5), (6.5, 83, .5), (7, 79, .5), (7.5, 78, .5)]
LOW = [(0, 40, 1.3, 0), (1.5, 40, .4, 0), (3, 38, .9, 2), (4, 36, 1.3, 0), (5.5, 36, .4, 0), (6.5, 35, 1.3, 0)]
def riff(c, a, e, g=.5, oc=0, notes=RIFF):
    x = a
    while x < e-1e-6:
        for q, m, d in notes:
            if x+q < e-.05: c.p(bell(d*c.b, m+oc), x+q, g, -.18); c.p(bell(d*c.b*.6, m+oc-12), x+q, g*.35, .25)
        x += 8
def low(c, a, e, g=.8, tr=0):
    x = a
    while x < e-1e-6:
        for q, m, d, s in LOW:
            if x+q < e-.05: c.p(dirt(min(d, e-x-q)*c.b, m+tr, 1, s), x+q, g)
        x += 8
def drums(c, a, e, g=1., hats=.25): groove(c, a, e, (0, 1.5, 2.75), (2,), hats, ((1.5, 3, 1/6), (3.5, 4, 1/8)), .95*g, .8*g, .2*g)
# 1 · the corridor: heartbeat kick, tritone, the riff only hinted at; then her voice in the ear
c = Cue(N, 0, A("lips"), B, .35, .7); n = c.n; [c.p(I.kick(1), q, .9) for q in np.arange(0, n, 1)]; [c.p(I.kick(1), q+.35, .5) for q in np.arange(0, n, 1)]; c.at(note("violins_trem", 76, c.t1, .7), 0, .3, -.4); c.at(note("violins_trem", 70, c.t1, .7), 0, .28, .4); c.at(note("contrabass", 28, c.t1, .9, .2), 0, .7); riff(c, 0, n, .2); c.at(riser(min(2.4, c.t1), 300, 9000), c.t1-min(2.4, c.t1), .5); c.out(M, -21, .02)
c = Cue(N, A("lips"), X("a3")+.36, B, .5, .9); c.at(braam(1.4, [28, 40, 46]), 0, .8); c.at(note("violins_trem", 83, 2.8, .5), .1, .14); c.at(note("violins_trem", 84, 2.8, .5), .1, .12); c.at(sub(1.6, 28), V["a3"]-c.t0+.75, .7); c.out(M, -23.5, .02)
# 2 · the yard: sunny ukulele, whistling, no idea what is coming; the title turns it into the phonk
c = Cue(N, A("share"), X("b3")+.06, 108, .14); n = c.n; CH = [(64, 67, 71, 76), (60, 64, 67, 72), (55, 62, 67, 71), (62, 66, 69, 74)]
for i in range(int(n*2)+1):
    ch = CH[(i//8) % 4]; [c.p(note("ukulele", m, .35, .6+.2*(i % 2 == 0)), i/2+j*.03, .32, -.2) for j, m in enumerate(ch if i % 4 != 3 else ch[1:])]
for q, m, d in ((0, 76, .5), (.5, 79, .5), (1, 83, 1), (2, 81, .5), (2.5, 79, .5), (3, 76, 1), (4, 72, .5), (4.5, 76, .5), (5, 79, 1), (6, 78, .5), (6.5, 79, .5), (7, 74, 1), (8, 76, .5), (8.5, 79, .5), (9, 83, 1), (10, 84, .5), (10.5, 83, .5), (11, 79, 1), (12, 81, 1.5)):
    if q < n-.3: c.p(note("ocarina", m, d*c.b, .6), q, .4, .2)
[c.p(I.kick(1), q, .5) for q in np.arange(0, n, 2)]; [c.p(I.clap(1), q+1, .35) for q in np.arange(0, n-1, 2)]; [c.p(note("jazz_bass", CH[int(q//4) % 4][0]-24, .5, .7), q, .5) for q in np.arange(0, n, 1)]; c.out(M, -23.5, .25)
t0 = A("title")+.12; c = Cue(N, t0, Z("title"), B, .14); n = c.n; c.at(drum_ := hit("gran_cassa", None, .95), 0, 1.); c.at(clash_ := hit("clash", None, .9, 1.4), 0, .4); low(c, 0, n, .85); drums(c, 0, n); riff(c, 0, n, .55); c.at(rev(hit("sus_cymbal", None, .8, 1.)), n*b-1., .4); c.out(M, -17.5, .03)
# 3 · nobody there: a music box that runs down
c = Cue(N, A("msg"), Z("empty"), 76, .5, 1.1); n = c.n; MB = [(0, 76), (.5, 79), (1, 83), (1.5, 79), (2, 78), (2.5, 74), (3, 71), (4, 72), (4.5, 76), (5, 79), (5.5, 76), (6, 74), (6.5, 71), (7, 76)]
for q, m in MB+[(q+8, m-(0 if q < 5 else 1)) for q, m in MB]:
    q2 = q*(1+.02*q)+.4
    if q2 < n-.3: c.p(pl("music_box", m, 1.6, .6), q2, .5, .1)
c.at(note("cellos", 40, c.t1-X("c1"), .4, 1.), X("c1")-c.t0, .2); c.out(M, -27.5, .3)
# 4 · the lawyer: the 808 walks in heels
c = Cue(N, A("heels"), A("joint"), B/1.18, .2); n = c.n; hb = 1/((5.2/np.pi)*c.b); [c.at(I.kick(1), .02+i*np.pi/5.2, .9) for i in range(4)]; s = (A("vy")-c.t0)/c.b; low(c, s, n, .7); [c.p(hat(1), q, .16, .2) for q in np.arange(s, n, .5)]; [c.p(I.clap(1), q+2, .5) for q in np.arange(s, n-2, 4)]; riff(c, s, n, .3); [c.p(note("violins_pizz", m, .3, .7), s+q, .25, .3) for q, m in ((.5, 64), (1.5, 67), (4.5, 63), (5.5, 66), (8.5, 64), (9.5, 71))]; c.out(M, -23, .04)
# 5 · the cliff: low strings, a drum for every name, then everything drops with the stone
c = Cue(N, A("joint"), X("d5", .56), B, .3, .6); n = c.n; c.at(braam(1.5, [28, 40, 47]), .02, .7); [c.p(note("cellos_spic", m, .2, .9), q*.5, .4, -.2) for q, m in enumerate(([40, 40, 43, 40, 46, 45, 43, 42]*12)[:int(n*2)])]; [c.at(hit("gran_cassa", None, .9), A("several")-c.t0+.12+i*.42, 1.) for i in range(3)]; [c.at(note("trombone", m, .5, .9), A("several")-c.t0+.12+i*.42, .5) for i, m in enumerate((40, 43, 46))]; [c.p(I.kick(1), q, .5) for q in np.arange(0, n, 2)]; c.at(riser(1.6, 200, 8000), n*b-1.6, .5); c.out(M, -20.5, .02)
f = X("d5", .56)+.3; c = Cue(N, f, A("because"), B, .2); n = c.n; c.at(boom_ := sub(1.6, 28, 1), 0, 1.); low(c, 0, n, .9); drums(c, 0, n); riff(c, 0, n, .5, 0); c.at(note("violins_trem", 82, c.t1-c.t0, .8), 0, .22); c.out(M, -18.5, .02)
c = Cue(N, A("because"), Z("vert"), B, .6, 1.3); d = c.t1-c.t0; v0 = A("vert")-c.t0; c.at(note("contrabass", 28, d, .5, .5), 0, .4); c.at(pl("music_box", 76, 2., .5), V["d7"]-c.t0+.1, .22); [c.at(pl("music_box", m, 2., .5), v0+.25+i*.42, .3) for i, m in enumerate((83, 79, 76, 71))]; t = T(d-v0); c.at(sum(np.sin(2*np.pi*np.cumsum(mf(m-2.5*(t/(d-v0))**2))/SR) for m in (52, 58))*np.clip(t/.4, 0, 1), v0, .16); c.out(M, -28, .1)
# 6 · quiz, answer
q0 = A("quiz"); go = X("e1")+.2; c = Cue(N, q0, Z("quiz"), B, .12); gg = (go-q0)/b; low(c, 0, gg, .6); [c.p(hat(1), q, .18, .2) for q in np.arange(0, gg, .5)]
for i in range(5): t_ = go-q0+i; c.at(dirt(.6, 40+i), t_, .6+.06*i); c.at(bell(.2, 76+i), t_, .4); c.at(bell(.15, 76+i), t_+.5, .28); [c.at(hat(1), t_+j*(.25 if i < 3 else .125), .13+.03*i, .2) for j in range(4 if i < 3 else 8)]
c.at(riser(2., 500, 9000), c.t1-c.t0-2.02, .32); c.out(M, -22.5, .03)
c = Cue(N, A("answer"), Z("answer"), B, .14); n = c.n; c.at(hit("clash", None, .8, 1.), .2, .35); low(c, 0, n, .7); drums(c, 0, n, .8, .5); riff(c, 0, n, .3); c.out(M, -23, .05)
# 7 · the roof: one held string, a clock; the pen; then the door
c = Cue(N, A("sign"), X("f2")+.2, 72, .5, 1.2); d = c.t1-c.t0; c.at(note("cellos", 40, d, .4, .8), 0, .28); c.at(note("violas", 59, d, .35, 1.), .6, .18); [c.at(pl("music_box", m, 2., .5), .8+i*.8, .28) for i, m in enumerate((76, 79, 78, 71, 72, 76, 74, 71, 69)) if .8+i*.8 < d-.4]; c.out(M, -27, .5)
w0 = X("f2")+.45; c = Cue(N, w0, A("burst")+.1, B, .4, .8); c.at(riser(c.t1-c.t0, 150, 9000), 0, .7); c.at(rev(hit("sus_cymbal", None, .9, 1.)), max(0, c.t1-c.t0-1.), .6); c.out(M, -24, .01)
u0 = A("burst")+.1; c = Cue(N, u0, A("back"), B, .5, 1.); c.at(hit("gran_cassa", None, 1.), 0, 1.2); c.at(hit("clash", None, 1., 1.8), 0, .6); c.at(sub(1.8, 28), 0, 1.); d = c.t1-c.t0; [c.at(note("horn", m, d-.4, .95, .04), .4, .4, .2) for m in (52, 59, 64)]; [c.at(note("violins", m, d-.4, .9, .1), .4, .32, -.3) for m in (76, 83)]; [c.at(tom_ := hit("toms", "low_mallet", .9), .4+i*.42, .7) for i in range(int((d-.4)/.42))]; c.out(M, -18.5, .3)
# 8 · the vault: spy phonk, all hats and bass guitar
h0 = V["f5"]+.95; c = Cue(N, h0, Z("heist"), B, .16); n = c.n; EB = [40, 40, 43, 40, 46, 45, 43, 38]; [c.p(note("electric_bass", EB[i % 8], .22, .85), i*.5, .6) for i in range(int(n*2))]; [c.p(hat(1), q, .18*(1 if q % 1 == 0 else .6), .2) for q in np.arange(0, n, .25)]; [c.p(I.clap(1), q+2, .5) for q in np.arange(0, n-2, 4)]; [c.p(I.kick(1), q, .8) for q in np.arange(0, n, 2)]; riff(c, 0, n, .34, 0); [c.p(note("trumpet_mute", m, .18, .8), q, .35, .25) for q, m in ((2.5, 76), (3, 79), (6.5, 82), (7, 81), (10.5, 76), (11, 83))if q < n-.4]; c.out(M, -20.5, .02)
# 9 · the crease: nothing, then the name
hit_ = X("f6")+.05+.95; c = Cue(N, hit_, A("ask"), B, .3, .6); c.at(braam(.9, [28, 40, 47]), 0, .9); c.at(sub(1.2, 28), 0, 1.); c.at(note("trombone", 52, .8, .95), 0, .5); c.at(note("trombone", 58, .8, .95), .02, .4); c.out(M, -18, .4)
# 10 · high noon at midnight: harmonica, a strummed string, spurs
c = Cue(N, A("ask"), inG := X("g4")+.02, 84, .4, .8); n = c.n; [c.p(note("strumstick", m, .9, .7), q+j*.05, .4, -.2) for q in np.arange(0, n, 2) for j, m in enumerate(((52, 59, 64) if int(q/4) % 2 == 0 else (48, 55, 60)))]; [c.p(note("harmonica", m, d*c.b, .7, .05), q, .42, .15) for q, m, d in ((.8, 76, 1.6), (2.6, 79, .4), (3, 78, 1.6), (5, 71, 2.), (8, 76, 1.2), (9.4, 83, 2.), (12, 81, .5), (12.5, 79, .5), (13, 78, 1.8), (15.4, 76, 2.5)) if q < n-.6]; [c.p(hit("toms", "low_mallet", .5), q, .45) for q in np.arange(1, n, 2)]; h = A("choose")-c.t0; [c.at(I.kick(1), h+.1+i*.413, .8) for i in range(6)]; c.at(riser(1., 300, 9000), c.t1-c.t0-1., .35); c.out(M, -24, .01)
c = Cue(N, X("g4")+.02, Z("lips2")-.35, B, .14); n = c.n; c.at(hit("gran_cassa", None, 1.), 0, 1.); c.at(hit("clash", None, 1., 1.4), 0, .5); low(c, 0, n, 1.); drums(c, 0, n, 1.05); riff(c, 0, n, .62); riff(c, 0, n, .25, 12); c.out(M, -17, .05)
# 11 · dawn: the ukulele knows more now; and then his glasses
c = Cue(N, A("bump"), V["h3"]+.1, 92, .2, .5); n = c.n
for i in range(int(n*2)): ch = CH[(i//8) % 4]; [c.p(note("ukulele", m, .5, .5), i/2+j*.04, .28, -.2) for j, m in enumerate(ch if i % 2 == 0 else ch[2:])]
[c.p(note("violins", m, 3.4*c.b, .45, .5), q, .16, .3) for q, m in ((0, 71), (4, 72), (8, 74), (12, 74)) if q < n-1]; [c.p(note("ocarina", m, d*c.b, .5), q, .3, .2) for q, m, d in ((.5, 76, 1), (1.5, 79, .5), (2, 83, 2), (4.5, 84, 1), (5.5, 83, .5), (6, 79, 2)) if q < n-1]; c.out(M, -25, .08)
c = Cue(N, X("h3")+.03, Z("claim"), B, .16); n = c.n; c.at(braam(1.2, [28, 40, 46]), 0, .8); low(c, 0, n, .8); drums(c, 0, n, .9); riff(c, 0, n, .45); c.at(hit("clash", None, .9, 1.), X("h4", .56)-c.t0, .4); c.out(M, -19.5, .05)
# 12 · the last stop: electric piano rain, an offer; one second of glory; the glass
c = Cue(N, A("bench"), X("i3", .52), 72, .4, .9); n = c.n; [c.p(I.rhodes(2.4*c.b, m), q+j*.03, .3, -.15+.1*j) for q, ch in ((0, (52, 59, 62, 67)), (4, (48, 55, 59, 64)), (8, (45, 52, 55, 60)), (12, (47, 54, 57, 62))) if q < n-.5 for j, m in enumerate(ch)]; [c.p(I.brush(1, .2), q+1, .1, .2) for q in np.arange(0, n-1, 2)]; [c.p(note("alto_sax", m, d*c.b, .55, .08), q, .3, .2) for q, m, d in ((1.2, 71, 1.2), (2.6, 74, .4), (3, 76, 1.8), (6, 78, .5), (6.5, 79, 1.6), (9.5, 76, 1.5)) if q < n-.8]; c.at(riser(.9, 300, 9000), c.t1-c.t0-.9, .3); c.out(M, -25, .01)
c = Cue(N, X("i3", .52), Z("spark"), B, .3, .6); d = c.t1-c.t0; [c.at(I.brass(.16, ms, 1, 5200), q, .6) for q, ms in ((0, (64, 71, 76)), (.21, (64, 71, 76)), (.42, (66, 74, 78)))]; c.at(I.brass(max(.3, d-.65), (67, 76, 83), 1, 5200), .63, .75); c.at(hit("clash", None, 1., 1.5), 0, .5); [c.p(I.kick(1), q, .9) for q in np.arange(0, c.n, 1)]; c.at(I.arp(.1, 88), .1, .1); [c.p(I.arp(.09, (76, 83, 88, 91)[i % 4]), i*.25, .14, .3) for i in range(int(c.n*4))]; c.out(M, -19, .06)
e = X("i4")+.55; c = Cue(N, A("end"), DUR, B, .3, .8); n = c.n; [c.p(pl("music_box", m, 1.4, .5), .5+i*.75, .3) for i, m in enumerate((76, 79, 83, 79, 78, 74, 71, 72, 76)) if (.5+i*.75)*b < e-c.t0-.3]; h = e-c.t0; c.at(dirt(1.1, 28), h, 1.); c.at(note("violins_trem", 82, max(.4, c.t1-e-.1), .8), h, .3); c.at(note("violins_trem", 76, max(.4, c.t1-e-.1), .8), h, .3); c.at(bell(.4, 76), h, .6); c.at(bell(.4, 82), h+.21, .5); low(c, np.ceil(h/b)+1, n, .8); drums(c, np.ceil(h/b)+1, n, .9); c.out(M, -22, .02)
k = int(.3*SR); M[-k:] *= np.linspace(1, 0, k)[:, None]
import soundfile as sf
M = M/max(1, np.abs(M).max()/.97); sf.write(H/"out/score.wav", M.astype(np.float32), SR); print(f"score {DUR:.2f} s, peak {np.abs(M).max():.2f}, rms {20*np.log10(np.sqrt((M**2).mean())):.1f} dB")
names = ["violins_trem", "contrabass", "ukulele", "ocarina", "jazz_bass", "gran_cassa", "clash", "claps", "sus_cymbal", "cellos", "cellos_spic", "trombone", "violas", "horn", "violins", "toms", "electric_bass", "trumpet_mute", "strumstick", "harmonica", "alto_sax", "violins_pizz"]; (H/"out/instr_credits.txt").write_text("\n".join(S.credits(names)))
