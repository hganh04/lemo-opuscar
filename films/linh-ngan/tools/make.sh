#!/bin/bash
# make.sh <film>: events, score, mix, picture (3-4 min), master (1.5 min), subtitles, credits. Run it in the background; it pauses a running takes.py
. "$(dirname "$0")/env.sh"; cd $LIB; F=films/$1; . $F/name.sh; PY=.venv/bin/python; P=$(pgrep -f "takes.py"); [ -n "$P" ] && kill -STOP $P
node core/render/events.mjs $F --size 1080x1920 && $PY $F/audio/score.py && $PY $F/audio/mix.py && node core/render/video.mjs $F --fps 24 --workers 4 --size 1080x1920 --out $F/out/video.mp4 && sh $F/tools/master.sh $F/out/video.mp4 $F/out/mix.wav $F/$NAME.mp4 && $PY $F/tools/srt.py && $PY $F/tools/credits.py "$TITLE" && echo MADE $1
[ -n "$P" ] && kill -CONT $P
