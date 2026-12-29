# . films/linh-dau/tools/env.sh   — LIB: the library root, WORK: downloads and scratch pictures (not in git), ffmpeg 7+ first on PATH
LIB=${LIB:-$(cd "$(dirname "${BASH_SOURCE:-$0}")/../../.." 2>/dev/null && pwd)}; WORK=${WORK:-/tmp/linh-work}; T=$LIB/films/linh-dau/tools; mkdir -p "$WORK/bin" "$WORK/v"; export LIB WORK T PATH="$WORK/bin:$PATH"; TTSPY=$WORK/tts/venv/bin/python; export MODEL=$WORK/tts/VoxCPM2 TTSPY
S=$WORK/sfx/skills/directing-stickman-videos/assets/b-audio-library; [ -z "$SFXLIB" ] && [ -d "$S" ] && export SFXLIB=$S   # the sound library, fetched by linh-series/tools/moi.sh
