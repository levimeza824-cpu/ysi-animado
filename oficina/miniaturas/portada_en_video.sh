#!/bin/bash
# Pone la miniatura de cada red como los primeros 0,2 s del video (TikTok y Facebook toman ese cuadro de portada).
# Uso: oficina/miniaturas/portada_en_video.sh <nombre> [tiktok facebook]
n=$1; shift; redes=${@:-tiktok facebook}
for r in $redes; do
  ffmpeg -v error -y -loop 1 -framerate 30 -t 0.2 -i publicados/miniaturas/$r/${n}_$r.jpg -i publicados/$n.mp4 \
    -filter_complex "[0:v]scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]setsar=1,format=yuv420p[b];[a][b]concat=n=2:v=1:a=0[v];[1:a]adelay=200:all=1[au]" \
    -map "[v]" -map "[au]" -c:v libx264 -preset medium -crf 20 -r 30 -c:a aac -b:a 192k -movflags +faststart publicados/${n}_$r.mp4 && echo "ok ${n}_$r"
done
