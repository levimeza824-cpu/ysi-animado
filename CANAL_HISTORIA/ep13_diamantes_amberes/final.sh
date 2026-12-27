# une el audio nuevo sin volver a codificar la imagen
A="-c:v copy -c:a aac -b:a 192k -movflags +faststart"
for f in Diamantes:0 Diamantes_ligero:0 Diamantes_portada:208; do n=${f%:*}; d=${f#*:}
ffmpeg -v error -y -i out/$n.mp4 -i sound/mix.wav -map 0:v -map 1:a -af "adelay=$d:all=1,alimiter=limit=0.8:level=false" $A out/_$n.mp4 && mv out/_$n.mp4 out/$n.mp4 & done; wait
