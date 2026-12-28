"""The toad's laugh -> crowd/coc-a.flac (first time, with a second wind) and crowd/coc-b.flac (second time, quicker). A recorded laugh (Venn Stone, CC0), a little faster and higher, with a croak under every "ha".
Writes ha.js: when the beats fall (HA) and how loud it is, 24 per second (ENV): the toad's mouth, the shaking and the letters follow them. Run it again only if the laugh changes (SFXLIB for the first run)."""
from foley import *
ID = "venn-evil-laugh-eviljest"
def beats(x, thr=.3, gap=.09):
    e = np.sqrt(uniform_filter1d(x**2, int(.03*SR))); e /= e.max(); on = np.flatnonzero((e[1:] > thr*np.clip(1.15-np.arange(len(e)-1)/SR*.22, .3, 1)) & (e[:-1] <= thr*np.clip(1.15-np.arange(len(e)-1)/SR*.22, .3, 1)))/SR; r = []
    for t in on:
        if not r or t-r[-1] > gap: r.append(float(t))
    return r
def comp(x): e = np.sqrt(uniform_filter1d(x**2, int(.05*SR)))+1e-6; return norm(x*(e/e.max()+.06)**-.45)   # the last "ha"s as loud as the first
def frog(x, B, f=92): y = np.zeros(len(x)); k = [fd(norm(croak(f*(1+.05*rng.standard_normal())))[:int(.16*SR)], .004, .06) for _ in B]; [y.__setitem__(slice(int(t*SR), int(t*SR)+len(c)), y[int(t*SR):int(t*SR)+len(c)]+c[:max(0, len(y)-int(t*SR))]) for t, c in zip(B, k)]; return norm(x+.2*y)
if __name__ == "__main__":
    a = comp(rec(ID, rate=1.14)); second = comp(rec(ID, a=.72, rate=1.05)); n = int(2.72*SR); a = np.concatenate([fd(a[:n], .002, .1), second[:int(1.75*SR)]]); a = fd(a, .002, .4)
    b = fd(comp(rec(ID, a=.72, rate=1.24))[:int(1.9*SR)], .002, .2)
    J = {}
    for k, x in (("a", a), ("b", b)):
        B = beats(x); y = frog(x, B); (H/"crowd").mkdir(exist_ok=True); sf.write(H/"crowd"/f"coc-{k}.flac", .95*y, SR, subtype="PCM_16"); print(k, round(len(x)/SR, 2), [round(t, 2) for t in B])
        e = np.sqrt(uniform_filter1d(x**2, int(.03*SR))); e = e/np.percentile(e, 97); J[k] = (B, [round(float(np.clip(e[int(i*SR/24)], 0, 1)), 2) for i in range(int(len(x)/SR*24))])
    (H/"ha.js").write_text("// written by audio/cuoi.py: the beats of the toad's laugh in seconds, and its loudness 24 times a second\nexport const HA = "+json.dumps({k: [round(t, 2) for t in v[0]] for k, v in J.items()})+";\nexport const ENV = "+json.dumps({k: v[1] for k, v in J.items()})+";\n", "utf-8")
