#!/bin/bash
# ./dibuja.sh <three/build> <carpeta> "nombre=escena:t0-t1 ..." -> un mp4 por trozo, sin guardar cuadros en el disco
V=$(cd "$(dirname "$0")"; pwd)
for x in $3; do n=${x%%=*}; node "$V/ver.js" "$1" - "${x#*=}" | ffmpeg -v error -y -f image2pipe -framerate 24 -c:v mjpeg -i - -vf format=yuv420p -c:v libx264 -crf 17 -preset fast "$2/e$n.mp4"; done
