#!/bin/bash
# sheet.sh <film> <out prefix> [step .25]: the whole episode as contact sheets, 14 pictures a row, 6 rows a sheet
. "$(dirname "$0")/env.sh"; cd $LIB; F=films/$1; D=$WORK/sheet/$1; rm -rf $D; mkdir -p $D; DUR=$(node $T/times.mjs $LIB/$F 2>&1 >/dev/null | awk '{print $2}'); awk -v d=$DUR -v s=${3:-.25} 'BEGIN{for(x=.02;x<d;x+=s)printf "%.3f\n",x}' > $D/ts; split -n l/${N:-2} $D/ts $D/p.
for p in $D/p.??; do node core/render/still.mjs $F $(cat $p) --size 1080x1920 --out $D 2>&1 | grep -v "ms$\|note\|optional" & done; wait; cd $D; for f in t_*.jpg; do echo "${f#t_} $f"; done | sort -n | cut -d' ' -f2 > list; montage $(cat list) -tile 14x6 -geometry 180x+2+2 -background '#222' $2-%d.jpg; ls $2-*.jpg
