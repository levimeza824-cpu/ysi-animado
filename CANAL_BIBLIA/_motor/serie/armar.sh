#!/bin/bash
# uso: armar.sh <carpeta> <nombre> corte1 corte2 corte3 total   -> out/<nombre>.mp4 y out/<nombre>_portada.mp4 (4 tramos a la vez)
M="$(cd "$(dirname "$0")/.." && pwd)"; cd "$1"; N=$2; PY=/root/shorts-env/bin/python; [ -x $PY ] || PY=python3
r(){ TRAMO=$1 $PY $M/fa_video.py . $2 $3 >$1.log 2>&1; }
r p1 0 $3 & r p2 $3 $4 & r p3 $4 $5 & r p4 $5 $6 & wait
printf "file '%s'\n" p1.mp4 p2.mp4 p3.mp4 p4.mp4 > p0.txt
X="-c:v libx264 -preset veryfast -crf 21 -maxrate 5M -bufsize 10M -c:a aac -b:a 192k -movflags +faststart"
ffmpeg -v error -y -f concat -safe 0 -i p0.txt -i sound/mix.wav -map 0:v -map 1:a $X out/$N.mp4 && rm -f p[1-4].mp4 p[1-4]*.wav
ffmpeg -v error -y -loop 1 -framerate 30 -t 0.2 -i out/mini_vertical.jpg -i out/$N.mp4 -filter_complex "[0:v]scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];[1:a]adelay=200:all=1[au]" -map "[v]" -map "[au]" $X out/${N}_portada.mp4
# revisión: medidas, volumen, cuadros negros o congelados
ffprobe -v error -show_entries stream=width,height,duration -of csv=p=0 out/$N.mp4
ffmpeg -hide_banner -i out/$N.mp4 -vf "scale=270:-1,blackdetect=d=.15:pix_th=.08,freezedetect=n=-55dB:d=1" -af ebur128=peak=true -f null - 2>&1 | grep -E "black_start|freeze_|^ +I:|Peak:"
