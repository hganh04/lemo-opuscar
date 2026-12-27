"""sfxfrom.py <film>: a film that uses a sound for the first time takes its recording (and the credit) from the sfx/ of another film. Run after events.json is new, before mix.py."""
import json, os, shutil, sys
from pathlib import Path
F = Path(__file__).resolve().parents[2]; A = F/sys.argv[1]; B = A if (A/"audio/foley.py").exists() else A.parent; os.environ["FILM"] = str(A); sys.path.insert(0, str(B/"audio")); import foley
real, C, miss = foley.rec, [], set()
def rec(id, *a, **k):
    loc = B/"sfx"/f"{id}.flac"
    if not loc.exists():
        s = next((p for p in sorted(F.glob("linh-*/sfx/"+f"{id}.flac")) if p != loc), None)
        if not s: miss.add(id); return foley.nz(.1)*0
        shutil.copy(s, loc); u = s.parent/"used.json"; m = B/"sfx/used.json"; c = json.loads(u.read_text("utf-8")).get(id) if u.exists() else None; C.append(f"{id} <- {s.parents[1].name}")
        if c: m.write_text(json.dumps({**(json.loads(m.read_text("utf-8")) if m.exists() else {}), id: c}, ensure_ascii=False, indent=1), "utf-8")
        else: print("no credit found for", id)
        foley.CAT.setdefault(id, {})
    return real(id, *a, **k)
foley.rec = rec
for t in sorted({e["type"] for e in json.load(open(A/"events.json"))["ev"]}):
    for _ in range(6):
        try: foley.FX[t][0]() if t in foley.FX else foley.LONG[t][0](.5) if t in foley.LONG else None
        except Exception as e: print("?", t, type(e).__name__, str(e)[:90]); break
print(sys.argv[1], "copied:", C or "nothing", "| nowhere:", sorted(miss) or "none")
