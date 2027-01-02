#!/bin/bash
# bia.sh: the six covers -> tNN/poster.jpg (1080 × 1920, the layout of episodes 1 to 14: engine/phim.js, cover)
. "$(dirname "$0")/../../linh-series/tools/env.sh"; cd $LIB
for a in "t15 0.9" "t16 2.6" "t17 7.4" "t18 4.2" "t19 1.9" "t20 2.6"; do set -- $a; D=$WORK/st/bia_$1; rm -rf $D; node core/render/still.mjs films/linh-que/$1 $2 --q poster --size 1080x1920 --out $D > /dev/null 2>&1; convert $D/*.jpg -quality 92 films/linh-que/$1/poster.jpg && echo $1; done
