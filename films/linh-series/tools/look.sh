#!/bin/bash
# [Q='ao=luat'] [N=2] look.sh <film> <out.jpg> [fraction .55] [columns 9] [width 216] ["^(a|b) " shots]: one still per shot with its name under it, N browsers at once
. "$(dirname "$0")/env.sh"; cd $LIB; F=films/$1; D=$WORK/look/${1//\//_}_${3:-.55}; rm -rf $D; mkdir -p $D; node $T/times.mjs $LIB/$F 2>/dev/null | grep -E "${6:-.}" > $D/tm; awk -v f=${3:-.55} '{printf "%.3f\n", $2+$3*f}' $D/tm > $D/ts; split -n r/${N:-2} $D/ts $D/p.
for p in $D/p.??; do [ -s $p ] && node core/render/still.mjs $F $(cat $p) ${Q:+--q "$Q"} --size 1080x1920 --out $D 2>&1 | grep -iE "error|not found|undefined" & done; wait
A=(); while read id t0 d; do f=$(awk -v a=$t0 -v b=$d -v f=${3:-.55} 'BEGIN{printf "%.3f", a+b*f}'); j=$(ls $D/t_${f}.jpg $D/t_$(awk -v x=$f 'BEGIN{print x+0}').jpg 2>/dev/null | head -1); [ -n "$j" ] && A+=(-label "$id" "$j") || echo "no picture: $id $f"; done < $D/tm
montage "${A[@]}" -tile ${4:-9}x -geometry ${5:-216}x+3+3 -background '#222' -fill white -pointsize 34 $2
