#!/bin/bash
# errs.sh <film>: does the page load? prints every error
. "$(dirname "$0")/env.sh"; cd $LIB; node core/render/still.mjs films/$1 ${2:-1} --size 1080x1920 --out $WORK/st/err 2>&1 | tail -${3:-15}
