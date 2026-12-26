#!/bin/bash
# cover.sh <film dir under films> <seconds> <"TẬP n"> <TERM> <"LINE~y~size~colour|LINE~y~size~colour"> [&z=1.1&cx=540&cy=800]: the cover, in the look of all the others, over a frame of the film
. "$(dirname "$0")/env.sh"; cd $LIB; n=$(basename $1); rm -rf $WORK/st/po_$n; node core/render/still.mjs films/$1 $2 --q poster --size 1080x1920 --out $WORK/st/po_$n 2>&1 | grep -v "note\|optional\|ms$"; cd films; mkdir -p linh-series/tmp; cp $WORK/st/po_$n/*.jpg linh-series/tmp/$n.jpg
u=$(python3 -c "import sys,urllib.parse as u; print('cover.html?'+u.urlencode({'img':'tmp/'+sys.argv[1]+'.jpg','ep':sys.argv[2],'term':sys.argv[3],'l':sys.argv[4]})+sys.argv[5])" "$n" "$3" "$4" "$5" "$6")
FILM=linh-series node $T/snap.mjs "$u" $WORK/st/$n.png 1080 1920 && convert $WORK/st/$n.png -quality 90 $1/poster.jpg
