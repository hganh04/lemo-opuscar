#!/bin/bash
# picks.sh: which recording of every line is in the six films (the takes are not in git; kept as a record and to rebuild voice/ while out/takes exists)
cd "$(dirname "$0")/.."; P=../../.venv/bin/python; for f in t15 t16 t17 t18 t19 t20; do rm -f $f/picks.json; $P tools/prov.py $f; done
c() { $P tools/chon.py "$@" > /dev/null; }
c t15 f2=2 i4=2
c t16 b5=2 f1=2 f3=2 g2=2 c2.1=2
c t17 a2=2 c3.1=2 b2=2
c t18 f2=2 h1=2 d1=2 f4.0=f4.0-1#1
c t19 c1=a1-1 d3.1=2 e3=2 f3=2
# the title: "Linh đi thực tập!" is one reading for every film (17's, the clearest), the number is the film's own
for f in t15 t16 t18 t19; do cp t17/out/takes/n0.0-1.wav $f/out/takes/n0.0-ten.wav; done; cp t17/out/takes/n0.0-1.wav t17/out/takes/n0.0-ten.wav
$P - <<'Q'
import json
N = {"t15": "n0.0-1#2-3", "t16": "n0.0-1#2", "t17": "n0.0-1#2", "t18": "n0.0-1#1", "t19": "n0.0-1#2", "t20": None}
for f, n in N.items(): p = f"{f}/picks.json"; k = json.load(open(p)); k["n0"] = ["n0.0-ten#0-1", .2, n, .14, "f4.0-1#1" if f == "t18" else "n0.1-en"] if n else ["n0.0-3#0-2~0.32", .22, "n0.0-3#3", .14, "n0.1-en"]; json.dump(k, open(p, "w"), ensure_ascii=False, indent=1)
Q
for f in t15 t16 t17 t18 t19 t20; do FILM=$PWD/$f $P tools/voice.py picks.json | tail -1 & done; wait
