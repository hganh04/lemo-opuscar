#!/bin/bash
# Once per machine, 10-20 minutes, about 16 GB: voice model (VoxCPM2), whisper small, ffmpeg 7+. Run it in the background.
. "$(dirname "$0")/env.sh"; mkdir -p $WORK/tts/VoxCPM2 $WORK/tts/wm; cd $WORK/tts
# newer torch cannot run this model: torch.jit.script is gone
(python3 -m venv venv && ./venv/bin/pip install -q -U pip && ./venv/bin/pip install -q torch==2.9.1 torchaudio==2.9.1 voxcpm==2.0.3 faster-whisper soundfile librosa imageio-ffmpeg > pip.log 2>&1; ln -sf $(ls $PWD/venv/lib/python3*/site-packages/imageio_ffmpeg/binaries/ffmpeg-* | head -1) $WORK/bin/ffmpeg; echo pip-done >> pip.log) &
for f in config.json special_tokens_map.json tokenization_voxcpm2.py tokenizer.json tokenizer_config.json audiovae.pth model.safetensors; do curl -sSL --retry 5 -C - -o VoxCPM2/$f https://huggingface.co/openbmb/VoxCPM2/resolve/main/$f & done
for f in config.json model.bin tokenizer.json vocabulary.txt; do curl -sSL --retry 5 -o wm/$f https://huggingface.co/Systran/faster-whisper-small/resolve/main/$f & done
wait; ls -la VoxCPM2 wm; tail -2 pip.log; echo SETUP-DONE
