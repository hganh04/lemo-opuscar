#!/bin/bash
# make.sh <t41 …> [voice|sound|picture|all]: takes → voice → events → score → mix → picture → master, subtitles, credits
. "$(dirname "$0")/env.sh"; cd $LIB; F=films/linh-ngan/$1; export FILM=$LIB/$F; . $F/name.sh; PY=.venv/bin/python; B=films/linh-ngan; W=${2:-all}; set -e; mkdir -p $F/out
if [ $W = voice ] || [ $W = all ]; then $PY $B/tools/voice.py; rm -f $F/voice/words.json; $TTSPY $B/tools/words.py $WORK/tts/wm 2>/dev/null; fi
if [ $W = sound ] || [ $W = voice ] || [ $W = all ]; then node core/render/events.mjs $F --size 1080x1920 | tail -1; $PY $F/score.py; $PY $B/audio/mix.py -v; fi
if [ $W = picture ] || [ $W = all ]; then node core/render/video.mjs $F --fps 24 --workers ${N:-4} --size 1080x1920 --out $F/out/video.mp4 | tail -2; fi
if [ $W = picture ] || [ $W = all ] || [ $W = master ]; then sh $B/tools/master.sh $F/out/video.mp4 $F/out/mix.wav $F/$NAME.mp4; $PY $B/tools/srt.py; $PY $B/tools/credits.py "$TITLE"; fi
echo MADE $1 $W
