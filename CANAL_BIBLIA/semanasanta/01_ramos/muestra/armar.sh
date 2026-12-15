#!/bin/bash
# Arma la muestra: 8 clips 16:9 + titulo + mix.wav
set -e
F=/home/user/YSiAnimado/CANAL_FE/marca/fonts
# (clip, inicio, duracion)
S="1 0 5.0
2 5.0 5.0
3 10.0 4.2
4 14.2 5.8
5 20.0 5.8
6 25.8 3.25
7 29.05 10.15
8 39.2 7.8"
i=0; IN=""; FC=""
while read n a d; do
  src=$(ffprobe -v error -show_entries format=duration -of csv=p=0 vid/$n.mp4)
  f=$(python3 -c "print(max(1.0, $d/$src))")
  IN="$IN -i vid/$n.mp4"
  FC="$FC[$i:v]setpts=$f*(PTS-STARTPTS),scale=1920:1080:flags=lanczos,fps=30,trim=0:$d,setpts=PTS-STARTPTS,format=yuv420p[v$i];"
  i=$((i+1))
done <<< "$S"
FC="${FC}[v0][v1][v2][v3][v4][v5][v6][v7]concat=n=8:v=1:a=0[cat];"
FC="${FC}[cat]drawtext=fontfile=$F/Lora-Bold.ttf:text='SEMANA SANTA · CAPÍTULO 1':fontsize=46:fontcolor=0xFFD54A:x=(w-tw)/2:y=250:shadowcolor=black@0.7:shadowx=3:shadowy=3:enable='between(t,26.0,29.0)':alpha='min(1,(t-26.0)/0.4)',"
FC="${FC}drawtext=fontfile=$F/Lora-BoldItalic.ttf:text='El Rey que llegó en un burrito':fontsize=96:fontcolor=white:x=(w-tw)/2:y=320:shadowcolor=black@0.8:shadowx=4:shadowy=4:enable='between(t,26.3,29.0)':alpha='min(1,(t-26.3)/0.4)',fade=t=in:st=0:d=0.6,fade=t=out:st=46.3:d=0.7[v]"
ffmpeg -loglevel error -y $IN -i sound/mix.wav -filter_complex "$FC;[8:a]loudnorm=I=-14:TP=-1.5:LRA=11[a]" -map "[v]" -map "[a]" -c:v libx264 -crf 19 -preset medium -c:a aac -b:a 192k -ar 48000 -t 47 muestra_ramos.mp4
echo listo
