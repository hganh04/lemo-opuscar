#!/bin/bash
# xem.sh [folder]: draws every picture of the channel (here, if no folder is given)
cd "$(dirname "$0")"; export NODE_PATH=${NODE_PATH:-/opt/node-tools/node_modules}; O=${1:-.}; mkdir -p $O
node ve.mjs logo $O/sai-mot-ly-logo.png 1600 1600 & node ve.mjs chu $O/sai-mot-ly-chu.png 2400 690 & node ve.mjs bia $O/sai-mot-ly-anh-bia.png 2560 1440 & wait
