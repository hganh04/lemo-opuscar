#!/bin/bash
# shots.sh <film> <fraction 0..1> <out.jpg> ["^(a|b) " shots] [columns] [width]: one still per shot
. "$(dirname "$0")/env.sh"; cd $LIB; F=films/$1; D=$WORK/st/$1_$2; rm -rf $D; mkdir -p $D
node $T/times.mjs $LIB/$F 2>/dev/null | grep -E "${4:-.}" | awk -v f=$2 '{printf "%.2f\n", $2+$3*f}' > $D/ts; split -n l/${N:-2} $D/ts $D/p.
for p in $D/p.a?; do [ -s $p ] && node core/render/still.mjs $F $(cat $p) --size 1080x1920 --out $D 2>&1 | grep -v "ms$\|note\|optional" & done; wait
montage $(ls $D/*.jpg | awk -F't_' '{print $NF" "$0}' | sort -n | cut -d' ' -f2-) -tile ${5:-6}x -geometry ${6:-420}x+4+4 -background '#222' $3
