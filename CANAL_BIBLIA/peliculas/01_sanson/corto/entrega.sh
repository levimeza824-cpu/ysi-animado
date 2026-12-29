# entrega.sh yt|sig: copia de menos de 90 MB con el sonido definitivo
r=$1; ffmpeg -v error -y -i corto/out/Sanson_short_$r.mp4 -i corto/mix_$r.wav -map 0:v -map 1:a -vf hqdn3d=1:1:3:3 -c:v libx264 -preset veryfast -b:v 3900k -maxrate 6500k -bufsize 9000k -pix_fmt yuv420p -c:a aac -b:a 192k -shortest -movflags +faststart corto/out/_$r.mp4 && mv corto/out/_$r.mp4 corto/out/Sanson_short_$r.mp4
