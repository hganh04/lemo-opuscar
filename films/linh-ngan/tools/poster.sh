#!/bin/bash
# poster.sh <t41 …> <seconds>: the cover, drawn over a frame of the film
. "$(dirname "$0")/env.sh"; cd $LIB; F=films/linh-ngan/$1; rm -rf $WORK/st/poster_$1; node core/render/still.mjs $F $2 --q poster --size 1080x1920 --out $WORK/st/poster_$1 2>&1 | grep -v "note\|optional"; cp $WORK/st/poster_$1/*.jpg $F/poster.jpg
