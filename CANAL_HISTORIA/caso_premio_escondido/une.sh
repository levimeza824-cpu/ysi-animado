#!/bin/bash
# une los 4 tramos + el tramo del botón (yt: pm; fb: p5 y p6) + sonido + miniatura al inicio. Uso: une.sh yt|fb
cd "$(dirname "$0")"; printf "file '%s'\n" p1.mp4 p2.mp4 p3.mp4 p4.mp4 > p0.txt
X="-c:v libx264 -preset veryfast -crf 20 -maxrate 4300k -bufsize 8M -c:a aac -b:a 192k -movflags +faststart"; Z="setpts=PTS-STARTPTS,setsar=1"; L="alimiter=limit=0.8:level=false"
if [ $1 = yt ]; then
 ffmpeg -v error -y -f concat -safe 0 -i p0.txt -i pm.mp4 -i sound/mix.wav -loop 1 -framerate 24 -t 0.208 -i out/mini_vertical.jpg -filter_complex "[0:v]split[a][b];[a]trim=end_frame=1224,$Z[a1];[1:v]trim=end_frame=168,$Z[m];[b]trim=start_frame=1392,$Z[b1];[a1][m][b1]concat=n=3:v=1:a=0,split=3[v][w][u];[w]scale=720:-2:flags=lanczos[w1];[3:v]scale=1080:1920,setsar=1,format=yuv420p[p];[p][u]concat=n=2:v=1:a=0[u1];[2:a]$L,asplit=3[s1][s2][s3];[s3]adelay=208:all=1[s4]" \
  -map "[v]" -map "[s1]" $X out/Premio.mp4 -map "[w1]" -map "[s2]" -c:v libx264 -preset veryfast -crf 23 -maxrate 1450k -bufsize 3M -c:a aac -b:a 128k -movflags +faststart out/Premio_ligero.mp4 -map "[u1]" -map "[s4]" $X out/Premio_portada.mp4
else
 ffmpeg -v error -y -f concat -safe 0 -i p0.txt -i fb/p5.mp4 -i fb/p6.mp4 -i fb/sound/mix.wav -loop 1 -framerate 24 -t 0.208 -i out/mini_vertical.jpg -filter_complex "[0:v]split[a][b];[a]trim=end_frame=1224,$Z[a1];[1:v]trim=end_frame=168,$Z[m];[b]trim=start_frame=1392:end_frame=3600,$Z[b1];[2:v]$Z[f];[4:v]scale=1080:1920,setsar=1,format=yuv420p[p];[p][a1][m][b1][f]concat=n=5:v=1:a=0,split[v][w];[w]scale=720:-2:flags=lanczos[w1];[3:a]$L,adelay=208:all=1,asplit[s1][s2]" \
  -map "[v]" -map "[s1]" $X fb/out/Premio_sigueme.mp4 -map "[w1]" -map "[s2]" -c:v libx264 -preset veryfast -crf 23 -maxrate 1450k -bufsize 3M -c:a aac -b:a 128k -movflags +faststart fb/out/Premio_sigueme_ligero.mp4
fi; echo LISTO $1
