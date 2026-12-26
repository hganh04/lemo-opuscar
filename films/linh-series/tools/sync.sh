#!/bin/bash
# sync.sh [film …]: copy the shared engine (films/linh-series/engine) over the engine files a film already has, plus the ones they import. Run after every change to the shared engine.
cd "$(dirname "$0")/../.."; E=linh-series/engine; [ $# = 0 ] && set -- linh-act-of-god linh-jointly linh-attorney linh-liquidated linh-quiet linh-tet linh-parachute linh-blindtrust linh-silent linh-cooling linh-ngan linh-dau
for f in "$@"; do for x in $f/engine/*.js $f/engine/RIG.md; do b=$(basename $x); [ -f $E/$b ] && cp $E/$b $x; done; [ -f $f/engine/RIG.md ] || cp $E/RIG.md $f/engine/
  for i in 1 2 3; do for b in $(grep -ohE "from '\./[a-z0-9]+\.js'|import '\./[a-z0-9]+\.js'" $f/engine/*.js | grep -oE "[a-z0-9]+\.js" | sort -u) $(grep -ohE "'\.\.?/engine/[a-z0-9]+\.js'" $f/main.js $f/t*/main.js 2>/dev/null | grep -oE "[a-z0-9]+\.js" | sort -u); do [ -f $f/engine/$b ] || { cp $E/$b $f/engine/ && echo "$f + $b"; }; done; done; done
