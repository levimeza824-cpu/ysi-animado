# une los 4 tramos con el sonido a -15 LUFS (c0-c3 = p0-p3 a 6,5 Mb/s para que pese menos)
for k in 0 1 2 3; do echo "file 'c$k.mp4'"; done > tmp/lista.txt
mkdir -p salida
ffmpeg -v error -y -f concat -safe 0 -i tmp/lista.txt -i tmp/mix.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart salida/La_nina_que_lloraba_sola.mp4
