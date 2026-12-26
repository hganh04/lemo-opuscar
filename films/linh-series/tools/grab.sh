#!/bin/bash
# grab.sh <mp4> <out.jpg> <width> <cols> t t …: frames of a finished film
M=$1; O=$2; W=$3; C=$4; shift 4; D=$(mktemp -d); i=0; for t in "$@"; do i=$((i+1)); nice ffmpeg -y -loglevel error -ss $t -i $M -frames:v 1 -vf scale=$W:-1 $D/$(printf %02d $i).png; done; montage $D/*.png -tile ${C}x -geometry +3+3 -background '#222' -quality 88 $O; rm -r $D
