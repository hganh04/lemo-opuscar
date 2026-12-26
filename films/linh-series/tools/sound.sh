#!/bin/bash
# sound.sh <film dir under films>: events, score and mix of one film -> out/mix.wav. Stops when the crowd is missing; says when the events changed
. "$(dirname "$0")/env.sh"; cd $LIB; F=films/$1; A=$F; case $1 in */*) A=films/${1%%/*};; esac; export FILM=$LIB/$F; PY=.venv/bin/python; mkdir -p $F/out; O=$(cksum < $F/events.json); set -e
node core/render/events.mjs $F --size 1080x1920 > $F/out/sound.log 2>&1; [ "$O" = "$(cksum < $F/events.json)" ] && E=same || E=CHANGED
S=$F/audio/score.py; [ -f $S ] || S=$F/score.py; $PY $S >> $F/out/sound.log 2>&1; $PY $A/audio/mix.py >> $F/out/sound.log 2>&1; ! grep -q "no crowd" $F/out/sound.log
echo "$1 events $E | $(grep -E "^mix|music" $F/out/sound.log | tail -1)"
