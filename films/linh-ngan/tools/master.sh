#!/bin/sh
# master.sh <picture.mp4> <mix.wav> <out.mp4>: −14 LUFS in two passes, true peak ≤ −1 dBTP, BT.709 limited range (what phones and TikTok expect), checks the lengths
set -e
V=$1; A=$2; O=$3; J=$(ffmpeg -hide_banner -nostats -i "$A" -af loudnorm=I=-14:TP=-1.5:LRA=11:print_format=json -f null - 2>&1 | sed -n '/{/,/}/p'); g() { echo "$J" | grep "\"$1\"" | sed 's/.*: "\(.*\)".*/\1/'; }
LN="loudnorm=I=-14:TP=-1.5:LRA=11:measured_I=$(g input_i):measured_TP=$(g input_tp):measured_LRA=$(g input_lra):measured_thresh=$(g input_thresh):offset=$(g target_offset):linear=true,aresample=192000,alimiter=limit=0.813:attack=10:release=200:level=disabled:latency=1,aresample=48000"
ffmpeg -y -loglevel error -i "$V" -i "$A" -filter_complex "[0:v]scale=in_range=pc:out_range=tv:out_color_matrix=bt709,format=yuv420p,setparams=range=tv:colorspace=bt709:color_primaries=bt709:color_trc=bt709[v];[1:a]$LN[a]" -map "[v]" -map "[a]" -c:v libx264 -preset ${PRESET:-faster} -crf ${CRF:-19} -r 24 -color_range tv -colorspace bt709 -color_primaries bt709 -color_trc bt709 -c:a aac -b:a 256k -movflags +faststart "$O"
d() { ffprobe -v error -show_entries stream=codec_type,duration -of csv=p=0 "$1" | tr '\n' ' '; }; echo "$O $(d "$O") $(du -h "$O" | cut -f1)"; ffmpeg -hide_banner -nostats -i "$O" -vn -af ebur128=peak=true -f null - 2>&1 | grep -E "^\s+(I|LRA|Peak):" | tr '\n' ' '; echo
