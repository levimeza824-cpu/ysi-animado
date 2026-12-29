# arma.sh: dibuja 32 partes (4 a la vez) y une con el sonido. Las partes que no cambian entre YouTube y las otras redes se comparten.
mkdir -p corto/trozos corto/out; D=32
P=$(PYTHONPATH=corto python3 -c "
import rotulos as R
from tramos import *
c=[(R.at(4)-.1,R.at(5)+.3),(R.F2-1.6,N/FPS)]
print(*[k for k in range($D) if any(k*N//$D/FPS<b and (k+1)*N//$D/FPS>a for a,b in c)])")
{ for k in $(seq 0 31); do echo $k yt; done; for k in $P; do echo $k sig; done; } | xargs -P 4 -L1 sh -c '[ -s $(printf "corto/trozos/%s_%02d.mp4" $1 $0) ] || python3 corto/imagen.py parte $0 32 $1'
for r in yt sig; do : > corto/l_$r.txt; for k in $(seq -w 0 31); do f=trozos/${r}_$k.mp4; [ -s corto/$f ] || f=trozos/yt_$k.mp4; echo "file $f" >> corto/l_$r.txt; done
ffmpeg -v error -y -f concat -safe 0 -i corto/l_$r.txt -i corto/mix_$r.wav -map 0:v -map 1:a -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart corto/out/Sanson_short_$r.mp4; rm corto/l_$r.txt; done; ls -la corto/out
