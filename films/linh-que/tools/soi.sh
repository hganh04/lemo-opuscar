#!/bin/bash
# soi.sh tNN <out.jpg> [fraction] [regex] [columns] [width]: sync the engine, then anh.mjs
D0=$(cd "$(dirname "$0")/../.." && pwd); bash $D0/linh-series/tools/sync.sh linh-que; timeout ${TO:-100} node $(dirname $0)/anh.mjs "$@"
