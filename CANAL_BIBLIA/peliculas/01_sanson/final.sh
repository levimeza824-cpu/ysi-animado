# final.sh: copias de entrega (<100 MB) de las dos versiones, desde los trozos
for r in yt sig; do : > l_$r.txt; for k in $(seq -w 0 33) 34a 34b0 34b1 34b2 34c $(seq -w 35 47); do f=sal/${r}_$k.mp4; [ -s $f ] || f=sal/yt_$k.mp4; echo "file $f" >> l_$r.txt; done
for p in 1 2; do o="-an -f null /dev/null"; [ $p = 2 ] && o="-c:a aac -b:a 128k -movflags +faststart out/Sanson_$r.mp4"
ffmpeg -v error -y -f concat -safe 0 -i l_$r.txt -i sound/mix_$r.wav -map 0:v -map 1:a -vf hqdn3d=1.5:1.5:4:4 -c:v libx264 -preset medium -b:v 1040k -maxrate 2600k -bufsize 5000k -pass $p -passlogfile sal/pl_$r -pix_fmt yuv420p $o; done; rm l_$r.txt; done; rm -f sal/pl_*; ls -la out
