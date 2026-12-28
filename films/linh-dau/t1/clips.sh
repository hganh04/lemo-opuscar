#!/bin/bash
# clips.sh: the frames of the season trailer in the opening (D.season in open.js), taken from the other episodes without their captions -> clips/<nn>_<k>.jpg, 24 a second.
# Run it again when one of these shots is drawn anew. nn film shot seconds-inside-the-shot frames; the order is the order of the episodes
. "$(dirname "$0")/../../linh-series/tools/env.sh"; cd $LIB; O=films/linh-dau/t1/clips; mkdir -p $O; D=$WORK/clips; rm -rf $D; mkdir -p $D
go() { local t0=$(node $T/times.mjs $LIB/films/$2 2>/dev/null | awk -v s=$3 '$1==s{print $2}'); node core/render/still.mjs films/$2 $(awk -v t=$t0 -v a=$4 -v n=$5 'BEGIN{for(i=0;i<n;i++)printf "%.4f ",t+a+i/24}') --q nocap=1 --size 1080x1920 --out $D/$1 2>&1 | grep -iE "error|not found"
  local k=0; for f in $(ls $D/$1/*.jpg | awk -F't_' '{print $NF" "$0}' | sort -n | cut -d' ' -f2-); do convert $f -quality 84 $O/$1_$k.jpg; k=$((k+1)); done; echo "$1 $2 $3 $k"; }
go 02 linh-dau/t2 arrows .95 12 & go 03 linh-dau/t3 race 2.62 6 & go 04 linh-dau/t4 open 1.2 6 & wait
go 05 linh-act-of-god giant .17 12 & go 06 linh-jointly lips .7 6 & go 07 linh-attorney trans 2.65 6 & wait
go 08 linh-liquidated refund 1.45 12 & go 09 linh-quiet drop 2.25 6 & go 10 linh-tet boom .75 6 & wait
go 11 linh-parachute fall 1.0 6 & go 12 linh-blindtrust drop .9 6 & wait
