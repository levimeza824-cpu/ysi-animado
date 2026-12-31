#!/bin/bash
# ./dibuja.sh <three/build> <carpeta> "escena:t0-t1 ..."  -> un mp4 por escena, borra solo los cuadros que acaba de hacer
V=$(cd "$(dirname "$0")"; pwd); mkdir -p "$2"
for it in $3; do k=${it%%:*}; c="$2/c$k"; mkdir -p "$c"; node "$V/ver.js" "$1" "$c" "$it"
ffmpeg -v error -y -framerate 24 -i "$c/p${k}_%03d.jpg" -filter_complex "$(cat "$V/brillo.txt")" -c:v libx264 -crf 14 -preset fast "$2/e$k.mp4" && find "$c" -name "p${k}_*.jpg" -delete; done
