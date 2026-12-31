#!/bin/bash
# ./hoja.sh salida.jpg "t1 t2 ..." -> hoja de cuadros para revisar
S=/tmp/claude-0/s/206803743164/scratchpad; rm -f $S/me/*; a=($2); for k in 0 1 2; do e=""; for i in ${!a[@]}; do ((i%3==k)) && e+="$i:${a[$i]},"; done; [ -n "$e" ] && W=${W:-640} node ver.js $S/palo/node_modules/three/build $S/me "${e%,}" & done; wait
python3 - "$1" "${#a[@]}" "$S/me" "${N:-3}" <<'P'
import sys,glob;from PIL import Image
o,n,d,N=sys.argv[1],int(sys.argv[2]),sys.argv[3],int(sys.argv[4]);I=[]
for i in range(n):
    f=glob.glob(f'{d}/p{i}_*');I.append(Image.open(f[0]) if f else Image.new('RGB',(640,360)))
w,h=I[0].size;s=Image.new('RGB',(w*N,h*((n+N-1)//N)))
for i,a in enumerate(I):s.paste(a,(i%N*w,i//N*h))
s.save(o,quality=88)
P
