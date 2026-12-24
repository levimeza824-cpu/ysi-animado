#!/bin/bash
# Render en 4 tramos a la vez (rápido), unión con el sonido, versión de entrega y versión con portada para YouTube/TikTok/Facebook.
cd "$(dirname "$0")"; PY=/root/shorts-env/bin/python
r(){ TRAMO=$1 $PY ../_motor/fa_video.py . $2 $3 >$1.log 2>&1; }
r p1 0 41.9666667 & r p2 41.9666667 58.1 & r p3 58.1 96.4333333 & r p4 96.4333333 138.4333333 & wait
printf "file '%s'\n" p1.mp4 p2.mp4 p3.mp4 p4.mp4 > p0.txt
X="-c:v libx264 -preset veryfast -crf 21 -maxrate 5M -bufsize 10M -c:a aac -b:a 192k -movflags +faststart"
ffmpeg -v error -y -f concat -safe 0 -i p0.txt -i sound/mix.wav -map 0:v -map 1:a $X out/Desierto.mp4
ffmpeg -v error -y -loop 1 -framerate 30 -t 0.2 -i out/mini_vertical.jpg -i out/Desierto.mp4 -filter_complex "[0:v]scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];[1:a]adelay=200:all=1[au]" -map "[v]" -map "[au]" $X out/Desierto_portada.mp4
