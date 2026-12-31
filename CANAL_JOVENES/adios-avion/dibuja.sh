#!/bin/bash
# ./dibuja.sh <three/build> <carpeta>: 12 escenas a 1080x1920, 4 a la vez, sin guardar cuadros
python3 - > $2/t.txt <<'P'
T=[0,5,9.4,14,18.2,25.6,30.8,36.2,42.4,47.2,53.4,58.8];F=[round(x*24) for x in T]+[1629]
for k in range(12):print(k+1,(F[k+1]-F[k]-1)/24)
P
export TH=$1 D=$2; export W=1080
xargs -P4 -L1 bash -c 'node ver.js $TH - "$0:0-$1" | ffmpeg -v error -y -f image2pipe -framerate 24 -c:v mjpeg -i - -vf format=yuv420p -c:v libx264 -crf 19 -preset veryfast $D/e$0.mp4' < $2/t.txt; echo fin
