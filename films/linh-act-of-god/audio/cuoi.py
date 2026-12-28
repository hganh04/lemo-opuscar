"""The toad's laugh -> crowd/coc-a.flac, and ha.js: how loud it is 24 times a second (the toad's mouth and head follow it).
Two recordings of a synthetic voice laughing (VoxCPM2, "a man laughing hysterically … high-pitched cackling"; crowd/lol-1.flac, lol-2.flac), laid on the rhythm of the owner's clip: a gasp, then four shouts a second, loud for a second and a half, then out of breath. Nothing of the clip's sound is used.
Seconds count from the gasp (BURST in main.js)."""
from foley import *
def lvl(x, k=.4): e = np.sqrt(uniform_filter1d(x**2, int(.09*SR)))+1e-5; return norm(x*(e/e.max()+.05)**-k)
def spd(x, k): return soxr.resample(x, SR*k, SR)   # faster and higher together
if __name__ == "__main__":
    a, b = (sf.read(H/"crowd"/f"lol-{i}.flac")[0] for i in (1, 2)); on = lambda x: x[max(0, int(np.flatnonzero(np.abs(x) > .06*np.abs(x).max())[0])-200):]
    a, b = lvl(on(a)), lvl(on(b)); A_, B_ = spd(a, 1.1), spd(b, 1.16); d = 4.4; y = np.zeros(int(d*SR)); add = lambda x, t, g: y.__setitem__(slice(int(t*SR), int(t*SR)+min(len(x), len(y)-int(t*SR))), y[int(t*SR):int(t*SR)+min(len(x), len(y)-int(t*SR))]+g*x[:min(len(x), len(y)-int(t*SR))])
    add(fd(A_[:int(.17*SR)], .01, .05), 0, .45); add(A_, .24, 1.); add(B_, .27, .55); add(fd(spd(a, 1.03)[int(.3*SR):], .02, .3), .24+len(A_)/SR-.12, .75)   # one voice in front, a second a hair behind it: the clip's laugh is thick
    t = np.arange(len(y))/SR; y *= np.interp(t, [0, 1.75, 2.6, 4.4], [1, 1, .62, .4]); y = fd(norm(hp(y, 140)), .003, .4); sf.write(H/"crowd/coc-a.flac", .95*y, SR, subtype="PCM_16")
    e = np.sqrt(uniform_filter1d(y**2, int(.035*SR))); e = e/np.percentile(e, 96); E_ = [round(float(np.clip(e[int(i*SR/24)], 0, 1)), 2) for i in range(int(d*24))]
    (H/"ha.js").write_text("// written by audio/cuoi.py: how loud the toad's laugh is, 24 times a second\nexport const ENV = "+json.dumps(E_)+";\n", "utf-8"); print(round(d, 2), E_[:48])
