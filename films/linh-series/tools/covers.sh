#!/bin/bash
# covers.sh: draws the covers that show a student's shirt again (after a change of uniform.js or of a wardrobe line), then bia/ and nho/ of the page
. "$(dirname "$0")/env.sh"; cd $LIB; C=$T/cover.sh
P() { local o=$WORK/st/pk_${1//\//_}; rm -rf $o; node core/render/still.mjs films/$1 $2 --q poster --size 1080x1920 --out $o >/dev/null 2>&1; convert $o/*.jpg -quality 90 films/$1/poster.jpg; }   # these pages letter their own cover
(P linh-dau/t3 2.62; P linh-ngan/t41 2.703; P linh-ngan/t51 5.395; P linh-ngan/t61 1.22; P linh-ngan/t71 .72; P linh-ngan/t81 5.178; P linh-ngan/t91 2.02; P linh-ngan/t101 1.02; P linh-ngan/t231 1.02) &
$C linh-act-of-god 2.362 "TẬP 5" "ACT OF GOD" "LINH KIỆN~190~112~#fff6dd|ÔNG TRỜI?!~325~112~#ffd23f"
$C linh-jointly 41.953 "TẬP 6" "JOINTLY AND SEVERALLY" "BA NGƯỜI KÝ~190~112~#fff6dd|SAO MÌNH LINH TRẢ?!~325~78~#ffd23f"
$C linh-attorney 7.0 "TẬP 7" "POWER OF ATTORNEY" "AI ĐANG Ở~190~112~#fff6dd|NHÀ CỦA LINH?!~325~106~#ffd23f"
$C linh-liquidated 146.578 "TẬP 8" "LIQUIDATED DAMAGES" "TRỄ 1 PHÚT~190~112~#fff6dd|= 1 LY TRÀ SỮA~325~100~#ffd23f"
$C linh-quiet 3.262 "TẬP 9" "QUIET ENJOYMENT" "ĐỪNG NHAI!~215~134~#ffd23f"; wait; films/linh-series/trang/bia.sh
