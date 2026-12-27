A="-af alimiter=limit=0.8:level=false -c:a aac -b:a 192k -movflags +faststart"
ffmpeg -v error -y -f concat -safe 0 -i p0.txt -i sound/mix.wav -map 0:v -map 1:a -c:v libx264 -preset veryfast -crf 20 -maxrate 4300k -bufsize 8M $A -shortest out/Diamantes.mp4 &
ffmpeg -v error -y -f concat -safe 0 -i p0.txt -i sound/mix.wav -map 0:v -map 1:a -vf scale=720:-2:flags=lanczos -c:v libx264 -preset veryfast -crf 23 -maxrate 1700k -bufsize 3M $A -shortest out/Diamantes_ligero.mp4 & wait
ffmpeg -v error -y -loop 1 -framerate 24 -t 0.208 -i out/mini_vertical.jpg -i out/Diamantes.mp4 -filter_complex "[0:v]scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]setsar=1[b];[a][b]concat=n=2:v=1:a=0[v];[1:a]adelay=208:all=1[au]" -map "[v]" -map "[au]" -c:v libx264 -preset veryfast -crf 20 -maxrate 4300k -bufsize 8M -c:a aac -b:a 192k -movflags +faststart out/Diamantes_portada.mp4
echo LISTO2
