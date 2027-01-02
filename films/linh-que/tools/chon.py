"""chon.py tNN id=seed …: which take of a line (or of a part, b1.0=2) goes into the film; "c1=a1-1" borrows another line's take. Rewrites picks.json; then voice.py picks.json <ids>."""
import json, re, sys
from pathlib import Path
P = Path(__file__).resolve().parents[1]/sys.argv[1]/"picks.json"; pk = json.loads(P.read_text())
for a in sys.argv[2:]:
    k, v = a.split("="); l = k.split(".")[0]; new = f"{k}-{v}" if v.isdigit() or v == "en" else v
    for w in [l]+[x for x, q in pk.items() if x != l and any(isinstance(p, str) and p.startswith(k+"-") for p in q)]:
        pk[w] = [re.sub(rf"^{re.escape(k)}-[^~#]+(#\S+)?", new, p) if isinstance(p, str) and p.startswith(k+"-") else p for p in pk[w]]
    print(l, pk[l])
P.write_text(json.dumps(pk, ensure_ascii=False, indent=1))
