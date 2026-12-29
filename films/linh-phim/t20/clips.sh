#!/bin/bash
# clips.sh: one frame of each earlier episode, without its caption, for the moment the narrator says how long he has been telling this story -> clips/NN.jpg (300 × 533)
cd "$(dirname "$0")/../../.."; D=/tmp/linh-work/clips; mkdir -p $D
one() { n=$1; f=$2; t=$3; rm -rf $D/$n; mkdir -p $D/$n; node core/render/still.mjs films/$f $t --size 1080x1920 --q nocap=1 --out $D/$n > /dev/null 2>&1; ffmpeg -v error -y -i $D/$n/*.jpg -vf scale=300:-2 -q:v 3 films/linh-phim/t20/clips/$n.jpg && echo $n; }; export -f one; export D
printf '%s\n' "01 linh-dau/t1 60" "03 linh-dau/t3 52" "05 linh-act-of-god 62" "06 linh-jointly 60" "07 linh-attorney 50" "08 linh-liquidated 80" "09 linh-quiet 60" "10 linh-tet 80" "11 linh-parachute 60" "12 linh-blindtrust 60" "13 linh-silent 60" "14 linh-cooling 90" "15 linh-phim/t15 2.3" "16 linh-phim/t16 3.6" "17 linh-phim/t17 3.2" "18 linh-phim/t18 4.6" "19 linh-phim/t19 3.2" | xargs -P 2 -L1 bash -c 'one $0 $1 $2'
