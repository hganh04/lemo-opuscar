#!/bin/bash
# ve.sh <folder>: both pictures of the three directions into <folder>
cd "$(dirname "$0")"; export NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules}; O=$1; mkdir -p $O
node chup.mjs 'nguoi.html?v=mat' mat.png 1600 1600 & node chup.mjs 'nguoi.html?v=nhom' nhom.png 2560 1440 & wait
for d in a b c; do node chup.mjs "$d.html?v=logo" $O/$d-logo.png 1600 1600 & node chup.mjs "$d.html?v=bia" $O/$d-bia.png 2560 1440 & done; wait
