# final.sh yt|sig: copia de entrega (<100 MB) en dos pasadas, con las citas de la Biblia
r=$1; python3 citas.py; python3 escenas.py orden $r | sed 's/^/file /' > l_$r.txt
for p in 1 2; do o="-an -f null /dev/null"; [ $p = 2 ] && o="-af alimiter=limit=0.68:level=disabled:attack=3:release=60 -ar 48000 -c:a aac -aac_coder fast -b:a 160k -movflags +faststart out/Sanson_$r.mp4"
ffmpeg -v error -y -f concat -safe 0 -i l_$r.txt -i sound/mix_$r.flac -map 0:v -map 1:a -vf "hqdn3d=1.5:1.5:4:4,ass=citas.ass:fontsdir=." -c:v libx264 -preset fast -b:v 880k -maxrate 2600k -bufsize 5000k -pass $p -passlogfile sal/pl_$r -pix_fmt yuv420p $o; done; rm -f l_$r.txt sal/pl_$r*; ls -la out
