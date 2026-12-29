# une.sh yt|sig: trozos + sonido -> sal/Sanson_<red>.mp4
r=$1; : > l_$r.txt
for k in $(seq -w 0 47); do f=sal/${r}_$k.mp4; [ -s $f ] || f=sal/yt_$k.mp4; echo "file $f" >> l_$r.txt; done
ffmpeg -v error -y -f concat -safe 0 -i l_$r.txt -i sound/mix_$r.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -movflags +faststart sal/Sanson_$r.mp4; rm l_$r.txt
