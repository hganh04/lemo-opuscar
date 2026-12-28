"""Foley, crowd, dialogue, score and room -> out/mix.wav"""
import json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent)); from foley import *; from inst import reverb
CFG = json.loads((H/"audio/mix.json").read_text("utf-8")); E = json.load(open(H/"events.json")); DUR = E["dur"]; N = int(DUR*SR); S = [e for e in E["ev"] if e["type"] == "shot"]
sfx, room, vo, hallB = Bus(N), Bus(N), Bus(N), Bus(N); miss = set()
for e in E["ev"]:
    ty, t, v = e["type"], e["t"], e.get("v", 1.); pan = float(rng.uniform(-.2, .2))
    if ty == "tick": sfx.add(norm(pad2(rec(UI("tick-002" if e["n"] % 2 else "tick-004"))*.6, wood(79 if e["n"] % 2 == 0 else 74), .5*thump(200, .02, .12))), t, .5+.08*e["n"])
    elif ty in FX: f, g, wet = FX[ty]; (room if wet else sfx).add(norm(f()), t, g*v, pan)
    elif ty in LONG: f, g = LONG[ty]; sfx.add(f(e["d"]), t, g*v, pan if e["d"] < 2.5 else 0)
    elif ty not in ("vo", "sub", "shot", "cuoi", "gasp", "laugh", "cheer", "scream"): miss.add(ty)
def take(n): x, _ = sf.read(H/"crowd"/f"{n}.flac"); r = np.flatnonzero(np.abs(x) > .03*np.abs(x).max()); return norm(x[r[0]:r[-1]])
def crowd(names, n, spread, st=(-3.5, 3.5)):
    out = Bus(int(6*SR)); src = [take(k) for k in names]
    for i in range(n): x = src[i % len(src)]; k = 2**(rng.uniform(*st)/12); y = soxr.resample(x, SR*k, SR); out.add(hp(lp(y, 6500), 160), abs(rng.normal(0, spread)), .5+.5*rng.random(), rng.uniform(-.85, .85))
    return out.b/np.abs(out.b).max()
CR = {"laugh": (["x1", "x2", "x3"], 16, .35, .5), "gasp": (["x4", "x5"], 14, .05, .5), "cheer": (["x6", "x7", "x8"], 18, .22, .5), "scream": (["x9", "x10"], 5, .25, .45)}
for e in E["ev"]:
    if e["type"] in CR:
        ns, n, sp, g = CR[e["type"]]; ns = [f"{k}-1" for k in ns if (H/"crowd"/f"{k}-1.flac").exists()]
        if not ns: raise SystemExit(f"no crowd recordings for {e['type']}: crowd/ is empty (tools/takes.py --lines crowd.json)")
        b = crowd(ns, n, sp); k = min(len(b), int(e.get("d", 1.4)*SR)); b = b[:k].copy(); q = min(k, int(.35*SR)); b[-q:] *= np.linspace(1, 0, q)[:, None]; room.add(b, e["t"], g*e.get("v", 1.))
for a, b, x in CFG.get("applause", []): pass
for e in E["ev"]:   # the toad's laugh: one voice, close; from `off` on he is outside the picture
    if e["type"] != "cuoi": continue
    x, _ = sf.read(H/"crowd"/f"{e['id']}.flac"); x = norm(x[:int(e["d"]*SR)]); q = min(len(x), int(.12*SR)); x[-q:] *= np.linspace(1, 0, q)
    if "off" in e: i = int(e["off"]*SR); far = lp(x, 2200)*.6; k = np.clip((np.arange(len(x))-i)/(.05*SR), 0, 1); x = x*(1-k)+far*k
    vo_ = x*CFG.get("cuoi", .5)*e.get("v", 1.); sfx.add(vo_, e["t"], 1., .05); hallB.add(vo_, e["t"], .22)
def comp(x, thr=.22, ratio=3.2): e = np.sqrt(uniform_filter1d(x**2, int(.012*SR))+1e-12); g = np.where(e > thr, (thr+(e-thr)/ratio)/e, 1.); return x*uniform_filter1d(g, int(.02*SR))
for e in E["ev"]:
    if e["type"] != "vo": continue
    y, _ = sf.read(H/"voice"/f"{e['id']}.wav"); y = comp(norm(y)); v = np.abs(y) > .05; y = y/np.sqrt((y[v]**2).mean())*.155; w = [s for s in S if s["t"] <= e["t"]+.01][-1]["world"]
    g = CFG["voice"].get(e["who"], 1.)*CFG.get("line", {}).get(e["id"], 1.); vo.add(y, e["t"], g, CFG["pan"].get(e["who"], 0)); hallB.add(y, e["t"], CFG["wet"].get(w, .05)*g*(2.2 if e["who"] == CFG.get("giant") else 1))
vox = vo.b+reverb(hallB.b, 1.6, .42); sfxb = sfx.b+room.b+reverb(room.b, 1.3, .35)*.3; amb = np.zeros((N, 2))
for s in S:
    a, L = int(s["t"]*SR), int(s["d"]*SR); amb[a:a+L] += fd(lp(nz(s["d"]+.01), 320), .05, .05)[:min(L, N-a)][:, None]*CFG["air"].get(s["world"], .01)
sc, _ = sf.read(H/"out/score.wav"); sc = np.pad(sc, ((0, max(0, N-len(sc))), (0, 0)))[:N]
act = (np.abs(vo.b).max(1) > .012).astype(float); d = np.clip(uniform_filter1d(maximum_filter1d(act, int(.34*SR)), int(.16*SR)), 0, 1)[:, None]
mus = sc*CFG["music"]*(1-CFG["duck"]*d); fx_ = sfxb*CFG["sfx"]*(1-.3*d); mix = mus+fx_+vox+amb
def limit(x, c=.93): p = maximum_filter1d(np.abs(x).max(1), int(.006*SR)); g = np.minimum(1, c/np.maximum(p, 1e-9)); return x*uniform_filter1d(g, int(.006*SR))[:, None]
mix = limit(mix*CFG.get("drive", 1.15)); sf.write(H/"out/mix.wav", mix.astype(np.float32), SR); db = lambda x: 20*np.log10(np.sqrt((x**2).mean())+1e-9)
print("mix %.1f voice %.1f music %.1f fx %.1f dB" % tuple(map(db, (mix, vox, mus, fx_))), "| unknown events:", sorted(miss)); (H/"out/sfx_credits.txt").write_text("\n".join(credits()), "utf-8")
if "-v" in sys.argv:
    bad = []
    for e in E["ev"]:
        if e["type"] == "vo": a = int(e["t"]*SR); L = len(sf.read(H/"voice"/f"{e['id']}.wav")[0]); s = slice(a, a+L); m, f = db(vox[s])-db(mus[s]), db(vox[s])-db(fx_[s]); print(f"{e['id']} {m:.0f}/{f:.0f}", end=" | ")
    print("\nshots:", " ".join(f"{s['id']} {db(mix[int(s['t']*SR):int((s['t']+s['d'])*SR)]):.0f}" for s in S))
