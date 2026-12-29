#!/bin/bash
# moi.sh: everything a new machine needs, one command, 3-10 minutes, about 16 GB. Run it in the background; what is there already is kept. Then kiem.sh.
# Hosts beside GitHub, PyPI and npm: huggingface.co, us.aws.cdn.hf.co (voice, recogniser, voice converter).
. "$(dirname "$0")/env.sh"; L=$WORK/log; mkdir -p $L "$WORK/ov/ckpt" "$WORK/ov/src"
get() { [ -s "$1" ] || { curl -fsSL --retry 5 -o "$1.part" "$2" && mv "$1.part" "$1"; } || echo "FAILED $2"; }
(cd $LIB && sh plugin/skills/lemo-opuscar/scripts/setup.sh deps music) > $L/deps.log 2>&1 &
( [ -x "$TTSPY" ] && [ -s "$MODEL/model.safetensors" ] && [ -s $WORK/tts/wm/model.bin ] || bash $T/setup.sh ) > $L/voice.log 2>&1 &
# the converter that gives an English reading the character's own voice (timbre.py; OpenVoice V2, MIT)
( for f in config.json checkpoint.pth; do get $WORK/ov/ckpt/$f https://huggingface.co/myshell-ai/OpenVoiceV2/resolve/main/converter/$f; done
  for f in models modules commons attentions transforms mel_processing utils __init__; do get $WORK/ov/src/$f.py https://raw.githubusercontent.com/myshell-ai/OpenVoice/main/openvoice/$f.py; done; touch $WORK/ov/src/__init__.py ) > $L/ov.log 2>&1 &
# the sound library, for sounds no film has used yet
( [ -d "$WORK/sfx/.git" ] || git clone -q --depth 1 https://github.com/hganh04/stickman-video-director "$WORK/sfx" ) > $L/sfx.log 2>&1 &
wait; grep -h FAILED $L/*.log
ok() { [ -e "$2" ] && echo "ok      $1" || { echo "MISSING $1 ($3)"; BAD=1; }; }
ok "library (render, score)" $LIB/.venv/bin/python "$L/deps.log"; ok "voice model" $MODEL/model.safetensors "$L/voice.log"; ok "voice packages" $TTSPY "$L/voice.log"; ok "speech recogniser" $WORK/tts/wm/model.bin "$L/voice.log"
ok "ffmpeg 7+" $WORK/bin/ffmpeg "$L/voice.log"; ok "voice converter" $WORK/ov/ckpt/checkpoint.pth "$L/ov.log"; ok "sound library" $WORK/sfx/skills/directing-stickman-videos/assets/b-audio-library/INDEX.md "$L/sfx.log"
[ -z "$BAD" ] && echo "MACHINE-READY: now films/linh-series/tools/kiem.sh" || echo "NOT-READY"
