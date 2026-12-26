#!/bin/bash
# resound.sh <film dir> <name>: a new sound under the picture that publish.sh already made. Mixes again, masters to −14 LUFS and puts it into <name>.mp4 and .xem.mp4 without encoding the picture again
set -e; cd "$(dirname "$0")/../.."; F=$1; N=$2; W=/tmp/linh-work/web; ../.venv/bin/python $F/audio/mix.py | tail -4
J=$(ffmpeg -hide_banner -nostats -i "$F/out/mix.wav" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p'); g() { echo "$J" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
LN="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=192000,alimiter=limit=0.813:attack=10:release=200:level=disabled:latency=1,aresample=48000"
for k in mp4:256k xem.mp4:96k; do e=${k%%:*}; ffmpeg -y -loglevel error -i $W/$N.$e -i "$F/out/mix.wav" -map 0:v -map 1:a -c:v copy -af "$LN" -c:a aac -b:a ${k#*:} -movflags +faststart $W/tmp.$N.$e; mv $W/tmp.$N.$e $W/$N.$e; done
rm -f $W/$N.p?.mp4; split -b 32000000 -d -a1 --numeric-suffixes=1 --additional-suffix=.mp4 $W/$N.mp4 $W/$N.p; ls -l $W/$N.* | awk '{printf "%s %.1f  ", $9, $5/1048576} END{print ""}'
