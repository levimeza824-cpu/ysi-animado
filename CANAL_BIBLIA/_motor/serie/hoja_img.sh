#!/bin/bash
# hoja_img.sh salida.jpg columnas a.png b.png …  hoja rápida de imágenes (reduce en paralelo)
o=$1; c=$2; shift 2; d=$(mktemp -d); k=0; for f in "$@"; do ffmpeg -v error -y -i "$f" -vf scale=300:-2 $d/$(printf %03d $k).jpg & k=$((k+1)); done; wait; ffmpeg -v error -y -i $d/%03d.jpg -vf "tile=${c}x$(((k+c-1)/c))" -frames:v 1 "$o"; rm -r $d
