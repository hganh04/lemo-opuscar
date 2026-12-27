"""23 tháng Chạp: a god in a hurry gets a ska. D major, 152: guitar on every off-beat, a walking bass, trombone, trumpet and sax in one jacket, and a đàn tranh that has the tune. Heaven keeps its own time: gongs, a frame drum and an erhu at 66."""
import sys; from pathlib import Path; sys.path.insert(0, str(Path(__file__).resolve().parents[1]/"audio")); from mus import *
B = 152; CH = [(38, (57, 62, 66)), (38, (57, 62, 66)), (43, (59, 62, 67)), (45, (57, 61, 64))]; WK = {38: (0, 4, 7, 9), 43: (0, 4, 7, 4), 45: (0, 4, 7, 10)}
TH = [(0, 74, .5), (.5, 76, .5), (1, 78, 1), (2, 81, .5), (2.5, 78, .5), (3, 76, 1), (4, 74, .5), (4.5, 76, .5), (5, 74, .5), (5.5, 71, .5), (6, 69, 1.5), (8, 71, .5), (8.5, 74, .5), (9, 76, 1), (10, 78, .5), (10.5, 76, .5), (11, 74, 1), (12, 76, .5), (12.5, 78, .5), (13, 76, .5), (13.5, 73, .5), (14, 69, 1.5)]
RIFF = [(0, (69, 74, 78), .3), (.75, (69, 74, 78), .2), (1.5, (71, 74, 79), .5), (6.5, (69, 74, 78), .25), (7, (71, 76, 79), .25), (7.5, (73, 76, 81), .3)]
tr = lambda m, d: note("dan_tranh", m, max(d, .3)+.5, .85)
def horn(m, d):
    L = [(.55, note("trombone_stac", m-12, d, .8)), (.5, note("trumpet_stac", m, d, .75)), (.4, note("tenor_sax_stac", m-12, d, .8))]; n = min(len(x) for _, x in L); return sum(g*x[:n] for g, x in L)
def ska(c, a, e, g=1., drums=1., skank=1., bass=1.):
    for i in range(int((e-a)/4)+1):
        r, ch = CH[i % 4]; x = a+i*4
        for q in range(4):
            if x+q < e-.05 and bass: c.p(note("jazz_bass", r+WK[r][q], .85*c.b, .85), x+q, .62*g*bass)
            if x+q+.5 < e-.05 and skank: [c.p(note("electric_guitar", m+12, .09, .8), x+q+.5+j*.008, .24*g*skank, -.35) for j, m in enumerate(ch)]; c.p(note("honky_tonk", ch[1]+12, .1, .6), x+q+.5, .2*g*skank, .3)
        for q in np.arange(0, 4, .5):
            if x+q < e-.05 and drums: c.p(I.hat(.5 if q % 1 else .28, False), x+q, .3*g*drums, .35)
        for q in (1, 3):
            if x+q < e-.05 and drums: c.p(I.kick(1), x+q, .6*g*drums); c.p(hit("snare", None, .7, .16), x+q, .42*g*drums, .05)
        if i % 4 == 3 and drums:
            for j, q in enumerate((3, 3.25, 3.5, 3.75)):
                if x+q < e-.05: c.p(hit("snare2", None, .45+.12*j, .1), x+q, .34*g*drums, -.1)
def gongs(c, g=1.): c.at(hit("gong", None, .55, 4.), 0, .5*g); c.at(hit("frame_drum", None, .9), 0, .8*g); c.at(hit("frame_drum", None, .6), .3, .5*g)
# the chase out of the kitchen window
c = Cue(N, 0., A("nda"), B, .16, .45); ska(c, 0, c.n); seq(c, tr, TH, .75, .15, 0, 16); seq(c, horn, RIFF, .42, -.15, 8, 8); c.out(M, -21.5, .01)
# the paper: only the bass is still walking, on tiptoe
c = Cue(N, A("nda"), A("huh")+.2, B/2, .25); [c.p(note("contrabass_pizz", m, .5, .8), q, .7) for q, m in enumerate([38, 42, 45, 42, 38, 42, 45, 49, 38, 42, 45, 42]) if q < c.n-.2]; [c.p(hit("woodblock", "a" if q % 2 else "b", .6), q+.5, .32, .3) for q in range(int(c.n))]; seq(c, tr, [(1, 74, .5), (1.5, 78, .5), (2, 81, 1.5)], .45, .1); c.out(M, -27, .1)
c = Cue(N, A("huh")+.25, A("mean")+.15, B, .2); ska(c, 0, c.n, .8, .5, 1, .8); seq(c, lambda m, d: note("bassoon_stac", m-24, d, .8), TH, .7, .1); c.out(M, -26, .05)
c = Cue(N, A("mean")+.2, A("sign")-.02, B, .2); ska(c, 0, c.n, .85, .7, 1, 1); c.out(M, -26.5, .02)
# a bowl of dumplings: the band looks at it with him; then the pen
q = V["b4"]+D["b4"]*.58
c = Cue(N, A("sign"), q, 76, .4, .9); [c.p(note("harp", m, 1.2, .7), .12*i, .4, -.3+.07*i) for i, m in enumerate([62, 66, 69, 74, 78, 81, 86])]; c.p(note("violins_trem", 78, c.n*c.b, .5, .2), 0, .22, .2); c.p(note("violins_trem", 81, c.n*c.b, .5, .2), 0, .2, -.2); c.out(M, -27, .15)
c = Cue(N, q, A("ask")-.05, B, .16); ska(c, 0, c.n, .9); seq(c, tr, TH, .8, .1); c.p(horn(74, .4), c.n-1.2, .5); c.out(M, -22.5, .02)
# Heaven
c = Cue(N, A("ask"), A("sweat")+.1, 66, .6, 1.6); gongs(c); [c.p(hit("frame_drum", None, .5), k, .35) for k in range(2, int(c.n)+1)]
seq(c, lambda m, d: note("erhu", m, d, .7, .08), [(.3, 74, 1), (1.3, 76, .5), (1.8, 81, 1.4), (3.2, 78, .5), (3.7, 76, 1.4), (5.1, 74, 1.4)], .5, .1); c.p(note("cellos", 38, c.n*c.b, .5, .4), 0, .4); c.p(note("cellos", 45, c.n*c.b, .5, .4), 0, .3); c.out(M, -26, .1)
c = Cue(N, A("sweat"), A("loom"), 132, .3); [c.p(note("contrabass_pizz", 38, .3, .9 if k % 2 == 0 else .6), k, .7 if k % 2 == 0 else .4) for k in range(int(c.n))]; c.p(note("violins_trem", 86, c.n*c.b, .4, .3), 0, .16, .3); c.out(M, -29, .1)
h = V["c3"]+D["c3"]*.5
c = Cue(N, A("loom"), A("rule")-.02, 66, .5, 1.4); gongs(c, .7); [c.at(note("timpani", 41, .5, .3+.5*k/12), max(0, h-c.t0-.9)+k*.07, .35) for k in range(12)]; c.at(braam(1.5, (26, 38, 45), .8), h-c.t0, .55); c.at(hit("gong2", None, .9, 3.), h-c.t0, .4); c.out(M, -23.5, .1)
# the wall with one door
c = Cue(N, A("rule"), A("spill")-.02, B/2, .22); n = c.n; [c.p(note("ukulele", m, .25, .7), k*.5+.25+j*.01, .34, -.2) for k in range(int(n*2)) for j, m in enumerate(CH[(k//8) % 4][1])]; [c.p(note("contrabass_pizz", CH[(k//4) % 4][0]+(0, 7)[k % 2], .5, .8), k, .6) for k in range(int(n))]; seq(c, tr, [(q_/2, m, d/2) for q_, m, d in TH], .34, .2, 4 if n > 8 else 0); c.out(M, -28, .05)
# he tells everything, and the band is delighted
c = Cue(N, A("spill"), A("ouch"), B, .18, .5); ska(c, 0, c.n, 1.); seq(c, horn, RIFF, .5, -.15, 0, 8); seq(c, tr, TH, .7, .15, 4, 16); c.p(I.crash(.8, 1.6), 0, .3); c.out(M, -22, .01)
c = Cue(N, A("ouch"), A("reply"), 76, .4, .8); [c.p(note("trombone", m, .5*c.b*(1 if i < 3 else 3), .7), .4+i*.5, .45, .1) for i, m in enumerate([57, 56, 55, 54]) if .4+i*.5 < c.n-.3]; c.out(M, -28, .1)
c = Cue(N, A("reply"), A("end")+.1, B, .2); ska(c, 0, c.n, .8, .4, 1, .8); seq(c, lambda m, d: note("ocarina", m, d, .7, .02), TH, .4, .15); c.out(M, -26.5, .05)
# her phone; then the last word belongs to the band
k = X("e3")+.4
c = Cue(N, A("end")+.1, k, 84, .45, .9); [c.p(note("guitar_nylon", m, 1.4, .6), i*.5, .4, -.2) for i, m in enumerate([50, 57, 62, 66, 69, 66, 62, 57]*3) if i*.5 < c.n-.2]; seq(c, tr, [(1, 78, 1), (2, 76, .5), (2.5, 74, 1.5), (4, 71, 1), (5, 74, 2)], .4, .15); c.out(M, -27.5, .15)
c = Cue(N, k, DUR, B, .25, .7); ska(c, 0, min(c.n-1, 6), 1.); seq(c, horn, [(0, (69, 74, 78), .3), (.75, (69, 74, 78), .2), (1.5, (71, 74, 79), .5), (2.5, (73, 76, 81), .3), (3, (74, 78, 81), .8)], .5, -.1, 0, None, 6); seq(c, tr, [(3, 74, .25), (3.25, 78, .25), (3.5, 81, .25), (3.75, 86, 2)], .8, .15, 0, None, 6); c.out(M, -21, .15)
done(M)
