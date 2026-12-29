#!/bin/bash
# fin.sh <t1 …> <out prefix> [fps 1.6]: the finished file itself: length, loudness, black or frozen pictures, contact sheets (9 × 4)
. "$(dirname "$0")/env.sh"; F=$LIB/films/linh-dau/$1; . $F/name.sh; M=$F/$NAME.mp4; ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration -of csv=p=0 $M
ffmpeg -hide_banner -nostats -threads 2 -i $M -vf "scale=270:-1,blackdetect=d=.05:pix_th=.08,freezedetect=n=-60dB:d=1.2" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_start|^ +(I|Peak):"; rm -f $2-*.jpg; ffmpeg -v error -y -threads 2 -i $M -vf "fps=${3:-1.6},scale=214:-1,tile=9x4:padding=3" -q:v 3 $2-%02d.jpg; ls $2-*.jpg | wc -l
