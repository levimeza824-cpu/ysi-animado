# portada.sh: pone la portada como primeros 0,2 s (YouTube, Facebook y TikTok no toman bien la portada aparte en videos cortos)
for r in yt sig; do
ffmpeg -v error -y -loop 1 -framerate 24 -i mini_A.jpg -frames:v 5 -vf "scale=1080:1920,format=yuv420p" -c:v libx264 -preset veryfast -b:v 3900k -maxrate 6500k -bufsize 9000k -bsf:v h264_mp4toannexb -f mpegts out/p0_$r.ts
ffmpeg -v error -y -i out/Sanson_short_$r.mp4 -an -c copy -bsf:v h264_mp4toannexb -f mpegts out/p1_$r.ts
ffmpeg -v error -y -i "concat:out/p0_$r.ts|out/p1_$r.ts" -i mix_$r.wav -map 0:v -map 1:a -c:v copy -af "adelay=208:all=1" -c:a aac -b:a 192k -movflags +faststart out/Sanson_short_${r}_portada.mp4; rm out/p?_$r.ts
done
