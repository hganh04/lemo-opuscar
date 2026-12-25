#!/bin/bash
# pics.sh <film> <out.jpg> <width> <columns> t t t …: single frames at the given seconds, side by side
. "$(dirname "$0")/env.sh"; cd $LIB; F=$1; O=$2; W=$3; C=$4; shift 4; D=$(mktemp -d); node core/render/still.mjs films/$F "$@" --size 1080x1920 --out $D 2>&1 | grep -v "ms$\|note\|optional"; montage $(for t in "$@"; do ls $D/t_$t*.jpg 2>/dev/null | head -1; done) -tile ${C}x -geometry ${W}x+3+3 -background '#222' $O; rm -r $D
