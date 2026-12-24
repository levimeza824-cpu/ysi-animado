#!/bin/bash
# Une p1a (0–7 s, ganchos sin subtítulo) con el resto ya hecho.
cd "$(dirname "$0")"
X="-c:v libx264 -preset veryfast -crf 21 -maxrate 5M -bufsize 10M -c:a aac -b:a 192k -movflags +faststart"
ffmpeg -v error -y -i p1a.mp4 -i p1.mp4 -i p2.mp4 -i p3.mp4 -i p4.mp4 -i sound/mix.wav -filter_complex "[1:v]trim=start_frame=210,setpts=PTS-STARTPTS[b];[0:v][b][2:v][3:v][4:v]concat=n=5:v=1:a=0[v]" -map "[v]" -map 5:a $X out/Doce.mp4
ffmpeg -v error -y -loop 1 -framerate 30 -t 0.2 -i out/mini_vertical.jpg -i out/Doce.mp4 -filter_complex "[0:v]scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];[1:a]adelay=200:all=1[au]" -map "[v]" -map "[au]" $X out/Doce_portada.mp4
echo LISTO
