# une.sh: junta los tramos y el sonido en las dos versiones
N=Jesus_le_arruino_el_dia
printf "file fb_0.mp4\nfile fb_15.mp4\nfile fb_31.mp4\nfile fb_47.mp4\n" > out/fb.txt; printf "file fb_0.mp4\nfile yt_15.mp4\nfile fb_31.mp4\nfile yt_47.mp4\n" > out/yt.txt
u(){ ffmpeg -v error -y -f concat -i out/$1.txt -i sound/mix_$2.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart out/${N}_$3.mp4; }
[ "$1" = yt ] && u yt youtube suscribete || u fb facebook sigueme
