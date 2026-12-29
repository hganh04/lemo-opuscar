#!/bin/bash
# kiem.sh [film …]: does this machine make the same films? One frame of every film against kiem/<film>.jpg, and the levels of its sound (voice, music, effects) against kiem/tieng.txt. All 23: about 3 minutes; films whose name is given: only those.
# kiem.sh --mau: writes the samples again, after a change that is meant (a new engine, a new cut) has been looked at.
. "$(dirname "$0")/env.sh"; cd $LIB; K=$LIB/films/linh-series/kiem; D=$WORK/kiem; rm -rf $D; mkdir -p $D; [ "$1" = --mau ] && { MAU=1; shift; }; export K D T
while read f t; do [ $# = 0 ] || [[ " $* " = *" $f "* ]] && echo "$f $t"; done < $K/phim.txt > $D/list
xargs -P 4 -L1 bash -c 'n=${0//\//_}; mkdir -p $D/$n; node core/render/still.mjs films/$0 $1 --size 1080x1920 --out $D/$n > $D/$n.log 2>&1' < $D/list
xargs -P 4 -L1 bash -c 'n=${0//\//_}; bash $T/sound.sh $0 2>&1 | tail -1 > $D/$n.snd; grep -hm1 "no song" films/$0/out/sound.log >> $D/$n.snd' < $D/list
MAU=$MAU .venv/bin/python - <<'P'
import os, re, sys, glob, numpy as np; from pathlib import Path; from PIL import Image
K, D = Path(os.environ["K"]), Path(os.environ["D"]); mau = os.environ.get("MAU"); bad = 0; L = {}
if (K/"tieng.txt").exists(): L = {l.split()[0]: [float(x) for x in l.split()[1:]] for l in (K/"tieng.txt").read_text().splitlines()}
for f in [l.split()[0] for l in (D/"list").read_text().splitlines()]:
    n = f.replace("/", "_"); p = glob.glob(f"{D}/{n}/*.jpg"); s = (D/f"{n}.snd").read_text(); lv = [float(x) for x in re.findall(r"(?:mix|voice|music|fx) (-?[\d.]+)", s)]; r = []; ok = True
    if not p: r.append("NO PICTURE"); ok = False
    else:
        im = Image.open(p[0]).convert("RGB").resize((360, 640), Image.LANCZOS)
        if mau: im.save(K/f"{n}.jpg", quality=88)
        d = np.abs(np.asarray(im, float)-np.asarray(Image.open(K/f"{n}.jpg").convert("RGB"), float)); far = 100*(d.max(2) > 40).mean(); ok = far < 1; r.append(f"picture {far:.2f}% different")
    if len(lv) == 4:
        if mau: L[f] = lv
        g = max(abs(a-b) for a, b in zip(lv, L.get(f, [0]*4))); ok &= g < .5; r.append(f"sound {g:.1f} dB off")
    elif "no song" in s: r.append("sound: needs the commercial's tune, see BAN-GIAO.md (expected)")
    else: r.append("NO SOUND, see out/sound.log"); ok = False
    bad += not ok; print("same     " if ok else "DIFFERENT", f"{f:18s}", " · ".join(r))
if mau: (K/"tieng.txt").write_text("".join(f"{f} {' '.join(map(str, v))}\n" for f, v in sorted(L.items())))
print("ALL-SAME" if not bad else f"{bad} DIFFERENT"); sys.exit(bool(bad))
P
