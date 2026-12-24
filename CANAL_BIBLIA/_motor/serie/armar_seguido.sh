#!/bin/bash
# uso: armar_seguido.sh <carpeta> <Nombre> <total>   (cfg.json con "suave"): 24 cuadros/s, 4 tramos sobre la misma línea de tiempo, sin costuras
M="$(cd "$(dirname "$0")/.." && pwd)"; cd "$1"; N=$2; T=$3; export FPS=24 OMP_NUM_THREADS=1; rm -f p[1-4].mp4
q=$(python3 -c "print(int($T/4))"); r(){ TRAMO=$1 python3 $M/fa_video.py . $2 $3 >$1.log 2>&1; }
r p1 0 $q & r p2 $q $((2*q)) & r p3 $((2*q)) $((3*q)) & r p4 $((3*q)) $T & wait
printf "file '%s'\n" p1.mp4 p2.mp4 p3.mp4 p4.mp4 > p0.txt; A="-af alimiter=limit=0.8:level=false -c:a aac -b:a 192k -movflags +faststart"
ffmpeg -v error -y -f concat -safe 0 -i p0.txt -i sound/mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -maxrate 4300k -bufsize 8M $A -shortest out/$N.mp4 &
ffmpeg -v error -y -f concat -safe 0 -i p0.txt -i sound/mix.wav -map 0:v -map 1:a -vf scale=720:-2:flags=lanczos -c:v libx264 -preset veryfast -crf 23 -maxrate 1700k -bufsize 3M $A -shortest out/${N}_ligero.mp4 & wait
[ -f out/mini_vertical.jpg ] && ffmpeg -v error -y -loop 1 -framerate 24 -t 0.208 -i out/mini_vertical.jpg -i out/$N.mp4 -filter_complex "[0:v]scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];[1:a]adelay=208:all=1[au]" -map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 20 -maxrate 4300k -bufsize 8M -c:a aac -b:a 192k -movflags +faststart out/${N}_portada.mp4
echo LISTO; ls -la out
