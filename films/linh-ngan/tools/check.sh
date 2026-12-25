#!/bin/bash
# check.sh <t41 …>: the finished file: length, loudness, black or frozen pictures, what a machine hears in the mix, a contact sheet of the mp4 itself
. "$(dirname "$0")/env.sh"; F=$LIB/films/linh-ngan/$1; . $F/name.sh; M=$F/$NAME.mp4; ffprobe -v error -show_entries stream=codec_type,width,height,r_frame_rate,duration -of csv=p=0 $M; ffmpeg -hide_banner -nostats -i $M -vf "blackdetect=d=.05:pix_th=.08,freezedetect=n=-60dB:d=1.2" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_start|^ +(I|Peak):"
$TTSPY $T/mixhear.py $WORK/tts/wm $F/out/mix.wav 0 60 2>/dev/null; ffmpeg -v error -y -i $M -vf "fps=2,scale=150:-1,tile=20x5" -frames:v 1 $WORK/v/fin_$1.jpg
