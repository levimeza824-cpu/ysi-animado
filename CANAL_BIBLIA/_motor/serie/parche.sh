#!/bin/bash
# uso: parche.sh <carpeta> <Nombre> <total> <desde> <hasta>  -> rehace solo ese trozo (usa los p1–p4 que dejó armar_seguido.sh)
M="$(cd "$(dirname "$0")/.." && pwd)"; cd "$1"; N=$2; T=$3; A=$4; B=$5; export FPS=24 OMP_NUM_THREADS=1; X=$(python3 -c "print(($A+$B)/2)")
TRAMO=p5 python3 $M/fa_video.py . $A $X >p5.log 2>&1 & TRAMO=p6 python3 $M/fa_video.py . $X $B >p6.log 2>&1 & wait
f(){ python3 -c "print(round($1*24))"; }; a=$(f $A); b=$(f $B)
V="[0:v]split[u][w];[u]trim=end_frame=$a,setpts=PTS-STARTPTS[c];[w]trim=start_frame=$b,setpts=PTS-STARTPTS[d];[c][1:v][2:v][d]concat=n=4:v=1:a=0"
S="-af alimiter=limit=0.8:level=false -c:a aac -b:a 192k -movflags +faststart -shortest"; I="-f concat -safe 0 -i p0.txt -i p5.mp4 -i p6.mp4 -i sound/mix.wav"
ffmpeg -v error -y $I -filter_complex "$V[v]" -map "[v]" -map 3:a -c:v libx264 -preset veryfast -crf 20 -maxrate 4300k -bufsize 8M $S out/$N.mp4 &
ffmpeg -v error -y $I -filter_complex "$V,scale=720:-2:flags=lanczos[v]" -map "[v]" -map 3:a -c:v libx264 -preset veryfast -crf 23 -maxrate 1700k -bufsize 3M $S out/${N}_ligero.mp4 & wait
ffmpeg -v error -y -loop 1 -framerate 24 -t 0.208 -i out/mini_vertical.jpg -i out/$N.mp4 -filter_complex "[0:v]scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];[1:a]adelay=208:all=1[au]" -map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 20 -maxrate 4300k -bufsize 8M -c:a aac -b:a 192k -movflags +faststart out/${N}_portada.mp4
echo LISTO; ls -la out
