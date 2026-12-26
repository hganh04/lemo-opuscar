"""thay.py <key> <name> <light id> <part id …>: puts an uploaded film into kho.json and builds the page again. Prints the ids of the film it replaces, which nothing uses any more once the new page is live"""
import json, os, subprocess, sys; from pathlib import Path
H = Path(__file__).resolve().parents[1]/"trang"; W = Path(os.environ.get("WEB", "/tmp/linh-work/web")); k, n, v, *p = sys.argv[1:]
K = json.loads((H/"kho.json").read_text()); o = K.get(k); m = W/f"{n}.mp4"; assert len(list(W.glob(n+".p?.mp4"))) == len(p), "parts"
s = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(m)], capture_output=True, text=True).stdout)
K[k] = {"v": v, "p": p, "mb": round(m.stat().st_size/1e6), "cb": m.stat().st_size, "s": round(s, 1), "ten": n}; K = dict(sorted(K.items(), key=lambda x: float(x[0].replace("-", ".")) if x[0] != "10-1" else 10.1)); (H/"kho.json").write_text(json.dumps(K, indent=1))
subprocess.run([sys.executable, H/"ghep.py"], check=True); print(k, n, K[k]["mb"], "MB", "no longer used:" if o else "", *([o["v"], *o["p"]] if o else []))
