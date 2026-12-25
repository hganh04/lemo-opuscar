#!/bin/bash
# fin.sh <mp4> <out prefix> [offset] [step] [cols] [width]: contact sheets of the finished film, four rows each, with the second written on
M=$1; O=$2; A=${3:-0.27}; ST=${4:-0.5}; C=${5:-12}; W=${6:-164}; rm -f $O-*.jpg
nice ffmpeg -y -loglevel error -ss $A -i $M -vf "fps=1/$ST,scale=$W:-1:flags=area,drawtext=fontfile=/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf:text='%{eif\:(t+$A)*100\:d}':x=3:y=3:fontsize=14:fontcolor=white:box=1:boxcolor=black@0.6,tile=${C}x4:padding=3:color=0x222222" -q:v 3 $O-%02d.jpg; ls $O-*.jpg | wc -l
