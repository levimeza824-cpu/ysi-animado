#!/bin/bash
# ./arma.sh carpeta : une los trozos corregidos + sonido; saca version limpia y con subtitulos en espanol
D=$1; T="split=5[a][b][c][d][e];[a]trim=end_frame=437,setpts=PTS-STARTPTS[a0];[b]trim=start_frame=475:end_frame=593,setpts=PTS-STARTPTS[b0];[c]trim=start_frame=734:end_frame=972,setpts=PTS-STARTPTS[c0];[d]trim=start_frame=1020,setpts=PTS-STARTPTS[d0];[e]nullsink;[a0][1:v][b0][2:v][3:v][c0][4:v][d0]concat=n=8:v=1"
I="-i $D/limpio.mp4 -i $D/x1.mp4 -i $D/x2.mp4 -i $D/x3.mp4 -i $D/x4.mp4 -i $D/mix.wav"
ffmpeg -v error -y $I -filter_complex "[0:v]$T,split[v][w];[w]ass=$D/es.ass:fontsdir=../../CANAL_HISTORIA/_fuentes[s]" -map "[v]" -map 5:a -r 24 -c:v libx264 -crf 20 -preset veryfast -c:a aac -b:a 192k -shortest -movflags +faststart what_if_every_lie.mp4 -map "[s]" -map 5:a -r 24 -c:v libx264 -crf 21 -preset veryfast -c:a aac -b:a 192k -shortest -movflags +faststart con_subtitulos_espanol.mp4
