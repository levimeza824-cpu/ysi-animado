#!/bin/bash
# hoja.sh <salida.jpg> clip.mp4…  -> una fila de 6 cuadros por clip
o=$1; shift; t=$(mktemp -d); k=0; for f in "$@"; do k=$((k+1)); d=$(ffprobe -v error -show_entries format=duration -of csv=p=0 $f); ffmpeg -v error -y -i $f -vf "fps=6/$d,scale=200:-1,tile=6x1" -frames:v 1 $t/$(printf %02d $k).png; done
ffmpeg -v error -y -framerate 1 -i $t/%02d.png -vf "tile=1x$k" -frames:v 1 $o
