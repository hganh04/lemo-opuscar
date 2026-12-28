#!/bin/bash
# ve.sh: draws the avatars and the cover of the channel again, here
cd "$(dirname "$0")"; export NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules}; N=tra-sua-doi-bo-sung
node chup.mjs 'avatar.html?v=nhay' $N-logo.png 1600 1600 & node chup.mjs 'avatar.html?v=luoi' $N-logo-le-luoi.png 1600 1600 &
node chup.mjs nguoi.html?v=nhom nhom.png 2560 1440 && node chup.mjs kenh.html $N-anh-bia.png 2560 1440 & wait
