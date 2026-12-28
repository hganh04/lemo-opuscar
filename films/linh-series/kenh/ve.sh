#!/bin/bash
# ve.sh: draws the logo and the cover of the channel again, here
cd "$(dirname "$0")"; export NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules}
node chup.mjs 'nguoi.html?v=mat' mat.png 1600 1600 & node chup.mjs 'nguoi.html?v=nhom' nhom.png 2560 1440 & wait
node chup.mjs 'kenh.html?v=logo' tra-sua-doi-bo-sung-logo.png 1600 1600 & node chup.mjs 'kenh.html?v=bia' tra-sua-doi-bo-sung-anh-bia.png 2560 1440 & wait
