#!/bin/bash
# ve.sh: draws every picture of the channel again, here (the avatar and YouTube's cover) and in trang/hinh (what the kit page offers)
cd "$(dirname "$0")"; export NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules}; N=tra-sua-doi-bo-sung; H=trang/hinh; mkdir -p $H
node chup.mjs 'avatar.html?v=uong&nen=cam' $N-logo.png 1600 1600 &
(node chup.mjs 'nguoi.html?v=nhom' nhom.png 2560 1440 && node chup.mjs kenh.html $N-anh-bia.png 2560 1440) &
(node chup.mjs 'nguoi.html?v=fb' nguoi-fb.png 2460 1080 && node chup.mjs 'hinh.html?v=fb' $H/facebook-anh-bia.png 2460 1080) &
(node chup.mjs 'nguoi.html?v=dung&x=476&y=1222&z=.9' nguoi-dung-1350.png 1080 1350 && node chup.mjs 'hinh.html?v=dung' $H/poster-ra-mat-4x5.png 1080 1350) &
(node chup.mjs 'nguoi.html?v=dung&x=470&y=1606&z=1' nguoi-dung-1920.png 1080 1920 && node chup.mjs 'hinh.html?v=dung' $H/poster-ra-mat-9x16.png 1080 1920) &
(node chup.mjs 'nguoi.html?v=dung&x=660&y=1000&z=1.24' nguoi-dau.png 1500 840 && node chup.mjs 'hinh.html?v=dau' $H/dau-trang.png 1500 840) &
node chup.mjs 'nguoi.html?v=ly' $H/youtube-hinh-mo.png 600 600 & wait
cp $N-logo.png $H/avatar-chung.png; cp $N-anh-bia.png $H/youtube-anh-bia.png
