#!/bin/bash
# bia.sh: the six covers -> tNN/poster.jpg (1080 × 1920; both lines and the number stay inside the 3:4 crop of a TikTok profile)
. "$(dirname "$0")/../../linh-series/tools/env.sh"; cd $LIB
for a in "t15 2.2" "t16 3.6" "t17 3.85" "t18 4.6" "t19 3.2" "t20 1.8"; do set -- $a; D=$WORK/st/bia_$1; rm -rf $D; node core/render/still.mjs films/linh-phim/$1 $2 --q poster --size 1080x1920 --out $D > /dev/null 2>&1; convert $D/*.jpg -quality 92 films/linh-phim/$1/poster.jpg && echo $1; done
