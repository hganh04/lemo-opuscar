#!/bin/bash
# ve.sh: draws the three avatars and the cover of the channel again, here
cd "$(dirname "$0")"; export NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules}; N=tra-sua-doi-bo-sung
node chup.mjs 'avatar.html?v=cuoi&nen=cam' $N-logo-1-cuoi.png 1600 1600 & node chup.mjs 'avatar.html?v=them&nen=xanh' $N-logo-2-them.png 1600 1600 & node chup.mjs 'avatar.html?v=ngau&nen=hong' $N-logo-3-ngau.png 1600 1600 &
node chup.mjs 'nguoi.html?v=nhom' nhom.png 2560 1440 && node chup.mjs kenh.html $N-anh-bia.png 2560 1440 & wait
