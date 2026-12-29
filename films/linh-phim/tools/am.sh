#!/bin/bash
# am.sh tNN …: sound of one or more films of the season, side by side: words, events, score, mix, subtitles, credits, posting text. One line per film; full logs in $WORK/log/am-tNN.txt
. "$(dirname "$0")/../../linh-series/tools/env.sh"; cd $LIB; PY=.venv/bin/python; mkdir -p $WORK/log
one() { f=$1; F=films/linh-phim/$f; export FILM=$LIB/$F; L=$WORK/log/am-$f.txt; : > $L
  { node core/render/events.mjs $F --size 1080x1920 && $PY $F/score.py && $PY films/linh-phim/audio/mix.py -v && . $F/name.sh && $PY films/linh-phim/tools/srt.py && $PY films/linh-phim/tools/credits.py "$TITLE"; } >> $L 2>&1 && echo "$f ok | $(grep -E '^mix' $L | cut -c1-120)" || echo "$f FAILED: $(tail -2 $L | tr '\n' ' ' | cut -c1-300)"; }
export -f one; export LIB WORK PY; for f in "$@"; do one $f & done; wait
