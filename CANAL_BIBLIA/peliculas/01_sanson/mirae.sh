# mirae.sh salida piezas…: hoja con 1 cuadro por segundo
o=$1; shift; for p in "$@"; do echo "file $PWD/sal/yt_$p.mp4"; done > /tmp/l_$$.txt; ffmpeg -v error -y -f concat -safe 0 -i /tmp/l_$$.txt -vf "fps=2,scale=250:-1,tile=8x8" -frames:v 1 $o; rm /tmp/l_$$.txt
