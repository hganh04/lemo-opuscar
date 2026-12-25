#!/bin/bash
# [W=300] strip.sh <film> <out.jpg> shot:from:to:step …   motion strips, one row per shot (seconds inside the shot). Step .083 shows every drawing
. "$(dirname "$0")/env.sh"; cd $LIB; FM=$1; O=$2; shift 2; D=$WORK/str/$FM; rm -rf $D; mkdir -p $D; node $T/times.mjs $LIB/films/$FM > $D/tm 2>/dev/null; i=0; FL=""
for a in "$@"; do IFS=: read -r s f to st <<< "$a"; i=$((i+1)); n=$(printf %02d $i)_$s; TS=$(awk -v s=$s -v a=$f -v b=$to -v st=$st '$1==s{for(x=a;x<=b+1e-6;x+=st)printf "%.3f ",$2+x}' $D/tm); FL="$FL $D/$n.png"
( node core/render/still.mjs films/$FM $TS --size 1080x1920 --out $D/$n 2>&1 | grep -v "ms$\|note\|optional"; montage $(ls $D/$n/*.jpg | awk -F't_' '{print $NF" "$0}' | sort -n | cut -d' ' -f2-) -tile x1 -geometry ${W:-220}x+3+3 -background '#222' $D/$n.png ) & [ $((i%2)) = 0 ] && wait; done; wait
convert $FL -background '#222' -append $O
