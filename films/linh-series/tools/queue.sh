#!/bin/bash
# queue.sh <film:name> …: picture (4 browsers) and the files for the page, one film after the other; the sound must be there (sound.sh). One line per film, at the end QUEUE-DONE. A film whose picture is already there is not drawn again (delete out/video.mp4)
. "$(dirname "$0")/env.sh"; cd $LIB; export WEB=${WEB:-$WORK/web}; mkdir -p $WEB
for F in "$@"; do N=$(. films/$F/name.sh; echo $NAME); O=films/$F/out; s=$SECONDS; [ -f $O/mix.wav ] || { echo "NO SOUND $F"; continue; }
  if [ ! -f $O/video.mp4 ]; then nice node core/render/video.mjs films/$F --fps 24 --workers ${NW:-4} --size 1080x1920 --out $O/video.mp4 > $O/video.log 2>&1 || { echo "FAILED picture $F: $(tail -1 $O/video.log)"; continue; }; fi
  p=$((SECONDS-s)); $T/publish.sh $F $N > $O/publish.log 2>&1 || { echo "FAILED file $F: $(tail -1 $O/publish.log)"; continue; }; echo "$F picture ${p}s file $((SECONDS-s-p))s $(ls -l $WEB/$N.mp4 $WEB/$N.xem.mp4 | awk '{printf "%.1f MB  ", $5/1e6}')"; done; echo QUEUE-DONE
