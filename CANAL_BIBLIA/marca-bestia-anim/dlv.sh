#!/bin/bash
# uso: bash dlv.sh i:HHMMSS ...   (baja clips de clip_ids.txt a vid/<i>.mp4)
cd "$(dirname "$0")"; mkdir -p vid
for p in "$@"; do i=${p%%:*}; t=${p##*:}; id=$(awk -v k=$i '$1==k{print $2}' clip_ids.txt)
  curl -sSL -o vid/$i.mp4 "https://d8j0ntlcm91z4.cloudfront.net/user_3MhEZWjRE9CLDzIA9JcoAFEQQmE/hf_20261220_${t}_${id}.mp4" &
done; wait; ls vid | wc -l
