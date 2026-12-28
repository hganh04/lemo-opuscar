"""addvoice.py <film> [id …]: cuts the voices of the lines whose picks are new (or of the given ids) and joins them to the episode's dur.json, lips.json and words.json; what is no longer in lines.json leaves them.
The takes of the older lines are not in git, so voice.py cannot be run for a whole episode again: this runs it for the new ones only."""
import json, os, subprocess, sys
from pathlib import Path
F = Path(__file__).resolve().parents[2]; H = F/sys.argv[1]; T = (F/"linh-ngan/tools") if sys.argv[1].startswith("linh-ngan/") else H/"tools"; V = H/"voice"; env = {**os.environ, "FILM": str(H)}
J = lambda p: json.loads(p.read_text("utf-8")) if p.exists() else {}; L = [l["id"] for l in J(H/"lines.json")]; P = J(H/"picks.json"); old = {k: J(V/f"{k}.json") for k in ("dur", "lips", "words")}
ids = sys.argv[2:] or [i for i in P if i in L and not (V/f"{i}.wav").exists() or i not in old["dur"] and i in L]; (H/"out").mkdir(exist_ok=True); (H/"out/new.json").write_text(json.dumps({i: P[i] for i in ids})); print(sys.argv[1], ids)
subprocess.run([str(F.parent/".venv/bin/python"), str(T/"voice.py"), "out/new.json"], check=True, env=env)
for k in ("dur", "lips"): x = {**old[k], **J(V/f"{k}.json")}; (V/f"{k}.json").write_text(json.dumps({i: x[i] for i in L if i in x}, **({"indent": 0} if k == "dur" else {})), "utf-8")
(V/"words.json").write_text(json.dumps({i: w for i, w in old["words"].items() if i in L and i not in ids}, ensure_ascii=False), "utf-8")
subprocess.run([os.environ["TTSPY"], str(T/"words.py"), os.environ["WORK"]+"/tts/wm", *ids], check=True, env=env, stderr=subprocess.DEVNULL)
for w in V.glob("*.wav"):
    if w.stem not in L: print("not used any more:", w.name); w.unlink()
m = [i for i in L if i not in J(V/"dur.json")]; print("no voice yet:", m) if m else None
