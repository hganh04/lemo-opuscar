#!/bin/sh
# One command: recorded takes → voice → events → score → mix → picture → film.
# Needs out/takes (tools/takes.py records them again) or the finished lines in voice/. SFXLIB=<b-audio-library> only if sfx/ is missing. FFMPEG 7+ first on PATH.
set -e
HERE=$(cd "$(dirname "$0")" && pwd); LIB=${LIB:-$(cd "$HERE/../.." && pwd)}; export LIB
[ -f "$LIB/core/render/video.mjs" ] || { echo "set LIB to the library folder"; exit 1; }
PY="$LIB/.venv/bin/python"; . "$HERE/name.sh"; cd "$LIB"
[ -d "$HERE/out/takes" ] && "$PY" "$HERE/tools/voice.py"
node core/render/events.mjs "$HERE" --size 1080x1920
"$PY" "$HERE/audio/score.py"; "$PY" "$HERE/audio/mix.py"
node core/render/video.mjs "$HERE" --fps 24 --workers 4 --size 1080x1920 --out "$HERE/out/video.mp4"
sh "$HERE/tools/master.sh" "$HERE/out/video.mp4" "$HERE/out/mix.wav" "$HERE/$NAME.mp4"
"$PY" "$HERE/tools/srt.py"; "$PY" "$HERE/tools/credits.py" "$TITLE"
