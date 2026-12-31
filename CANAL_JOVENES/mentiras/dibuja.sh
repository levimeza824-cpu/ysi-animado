#!/bin/bash
# ./dibuja.sh carpeta -> 4 trozos en alta (1920x1080), en paralelo y sin guardar cuadros
S=/tmp/claude-0/s/206803743164/scratchpad; for x in a=0-19.375 b=19.41666667-38.75 c=38.79166667-58.125 d=58.16666667-77.625; do W=1920 node ver.js $S/palo/node_modules/three/build - 1:${x#*=} | ffmpeg -v error -y -f image2pipe -framerate 24 -c:v mjpeg -i - -vf format=yuv420p -c:v libx264 -crf 17 -preset veryfast $1/${x%%=*}.mp4 & done; wait; echo fin
