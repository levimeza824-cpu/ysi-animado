# baja.sh clave:hora_id ... -> vid/nuevo/clave.mp4
for x in "$@"; do curl -sf -o vid/nuevo/${x%%:*}.mp4 https://d8j0ntlcm91z4.cloudfront.net/user_3MhEZWjRE9CLDzIA9JcoAFEQQmE/hf_20261229_${x#*:}.mp4 & done; wait
