#!/bin/bash
# Cola de trabajos pesados (uno a la vez para no quedarse sin memoria).
# Cada línea de _motor/cola.txt: "sound <carpeta>" o "render <carpeta> <Salida.mp4>"
cd "$(dirname "$0")/.."
PY=/root/shorts-env/bin/python
while pgrep -f "fa_video.py|fa_sound.py" >/dev/null; do sleep 15; done
n=0
while true; do
  n=$((n+1)); line=$(sed -n "${n}p" _motor/cola.txt)
  if [ -z "$line" ]; then sleep 30; line=$(sed -n "${n}p" _motor/cola.txt); [ -z "$line" ] && { echo "COLA VACIA $(date -u +%H:%M)"; exit 0; }; fi
  set -- $line
  echo "START $line $(date -u +%H:%M)"
  if [ "$1" = sound ]; then
    $PY _motor/fa_sound.py $2 > $2/sound.log 2>&1 && echo "OK $line" || echo "FAIL $line"
  else
    ( cd $2 && $PY ../_motor/fa_video.py . > render.log 2>&1 && ffmpeg -v error -y -i out/master.mp4 -c:v libx264 -preset slow -crf 23 -c:a copy -movflags +faststart $3 && echo DONE >> render.log ) && echo "OK $line" || echo "FAIL $line"
  fi
done
