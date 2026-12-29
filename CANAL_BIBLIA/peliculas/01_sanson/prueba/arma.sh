D=(3.8 4.6 3.8 3.8 4.8 3.8)
for i in 1 2 3 4 5 6; do d=${D[$((i-1))]}; (
T=""; IN=""; if [ $i -lt 6 ]; then IN="-loop 1 -t $d -i t$i.png"; o=$(python3 -c "print($d-.45)"); T="[1]format=rgba,fade=in:st=0.35:d=0.4:alpha=1,fade=out:st=$o:d=0.35:alpha=1[t];[v][t]overlay,"; else T="[v]"; fi
ffmpeg -v error -y -i c$i.mp4 $IN -filter_complex "[0]trim=0:$d,setpts=PTS-STARTPTS,fps=24,scale=1280:720:force_original_aspect_ratio=increase,crop=1280:720,eq=saturation=0.86:contrast=1.05,noise=alls=7:allf=t[v];${T}format=yuv420p" -t $d -an -c:v libx264 -crf 16 -preset veryfast -threads 1 p$i.mp4 ) & done; wait
ffmpeg -v error -y -loop 1 -t 6 -i titulo.png -vf "scale=2560:-1,zoompan=z='1+.0006*on':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s=1280x720:fps=24,fade=in:d=0.5,fade=out:st=4.9:d=1.1,format=yuv420p" -t 6 -c:v libx264 -crf 16 -preset veryfast p7.mp4
for i in 1 2 3 4 5 6 7; do echo "file p$i.mp4"; done > l.txt
ffmpeg -v error -y -f concat -i l.txt -i mix.wav -map 0:v -map 1:a -c:v libx264 -crf 18 -preset veryfast -c:a aac -b:a 192k -shortest -movflags +faststart prueba.mp4
