#!/bin/bash
# rec.sh "<films>" ["<seeds>"] ["<ids>"]: records in the background; the kernel is told to spare it when memory is short; starts again if it stops
. "$(dirname "$0")/env.sh"; cd $LIB/films/linh-ngan/tools; for i in 1 2 3 4 5; do $TTSPY takes.py "$1" "${2:-1}" "$3" & P=$!; echo -900 > /proc/$P/oom_score_adj 2>/dev/null; wait $P && break; done; echo REC-DONE
