"""kho.py <assets.json>: kho.json for the page from the list of uploaded assets (sha256 -> id) and the files in /tmp/linh-work/web. Every file must be among the uploads"""
import hashlib, json, subprocess, sys; from pathlib import Path
import os; W = Path(os.environ.get("WEB", "/tmp/linh-work/web")); H = Path(__file__).parent; F = H.parents[1]
A = {}; [A.__setitem__(a["sha256"], a["opaque_id"]) for a in json.loads(Path(sys.argv[1]).read_text())["assets"]]
L = "1:linh-dau/t1 2:linh-dau/t2 2-1:linh-dau/t21 3:linh-dau/t3 4:linh-dau/t4 4-1:linh-ngan/t41 5:linh-act-of-god 5-1:linh-ngan/t51 6:linh-jointly 6-1:linh-ngan/t61 7:linh-attorney 7-1:linh-ngan/t71 8:linh-liquidated 8-1:linh-ngan/t81 8-2:linh-ngan/t231 9:linh-quiet 9-1:linh-ngan/t91 10:linh-tet 10-1:linh-ngan/t101 11:linh-parachute 12:linh-blindtrust 13:linh-silent 14:linh-cooling"
K, used = {}, set()
for x in L.split():
    n, f = x.split(":"); nf = F/f/"name.sh"; name = nf.read_text().split("NAME=")[1].split()[0].strip("'\"") if nf.exists() else "linh-tap4-consideration"
    i = lambda p: A[hashlib.sha256(p.read_bytes()).hexdigest()]; m = W/f"{name}.mp4"; parts = sorted(W.glob(name + ".p?.mp4")); assert sum(p.stat().st_size for p in parts) == m.stat().st_size, name
    s = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(m)], capture_output=True, text=True).stdout)
    K[n] = {"v": i(W/f"{name}.xem.mp4"), "p": [i(p) for p in parts], "mb": round(m.stat().st_size/1e6), "cb": m.stat().st_size, "s": round(s, 1), "ten": name}; used |= {K[n]["v"], *K[n]["p"]}
(H/"kho.json").write_text(json.dumps(K, indent=1)); print(len(K), "films,", round(sum(k["cb"] for k in K.values())/1e6), "MB; assets nobody uses:", [a for a in A.values() if a not in used])
