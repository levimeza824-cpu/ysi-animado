cd "$(dirname "$0")"; export FPS=24 OMP_NUM_THREADS=1; M=../_motor
until grep -q LISTO arma.log; do sleep 2; done
if [ -z "$SOLO_UNIR" ]; then k=0; for x in "0 7.5" "7.5 15" "15 22.5" "22.5 30"; do k=$((k+1)); TRAMO=a$k python3 $M/fa_video.py . $x >a$k.log 2>&1 & done; wait; fi
printf "file '%s'\n" a1.mp4 a2.mp4 a3.mp4 a4.mp4 p2.mp4 p3.mp4 p4.mp4 > p0.txt; A="-af alimiter=limit=0.8:level=false -c:a aac -b:a 192k -movflags +faststart -shortest"; I="-f concat -safe 0 -i p0.txt -i sound/mix.wav"
ffmpeg -v error -y $I -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -maxrate 4300k -bufsize 8M $A out/Doce_nuevo.mp4 &
ffmpeg -v error -y $I -map 0:v -map 1:a -vf scale=720:-2:flags=lanczos -c:v libx264 -preset veryfast -crf 23 -maxrate 1700k -bufsize 3M $A out/Doce_nuevo_ligero.mp4 & wait
ffmpeg -v error -y -loop 1 -framerate 24 -t 0.208 -i out/mini_vertical.jpg -i out/Doce_nuevo.mp4 -filter_complex "[0:v]scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];[1:a]adelay=208:all=1[au]" -map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 20 -maxrate 4300k -bufsize 8M -c:a aac -b:a 192k -movflags +faststart out/Doce_nuevo_portada.mp4
echo FIN; ls -la out
