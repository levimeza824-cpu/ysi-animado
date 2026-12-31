# python3 arma.py carpeta_cuadros salida.mp4
import json,glob,subprocess,sys,os
O,out=sys.argv[1:3];fs=[f for k in range(1,13) for f in sorted(glob.glob(f'{O}/p{k}_*.jpg'))]
open(O+'/l.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in fs));L=json.load(open(O+'/l.json'))
c=['ffmpeg','-v','error','-y','-r','24','-f','concat','-safe','0','-i',O+'/l.txt'];f='[0:v]setpts=N/(24*TB),scale=720:1280[v0];'
for i,(a,b) in enumerate(L):
    c+=['-loop','1','-t',str(b),'-i',f'{O}/L{i}.png'];f+=f"[{i+1}:v]format=rgba,fade=in:st={a}:d=0.15:alpha=1,fade=out:st={b-.2:.2f}:d=0.2:alpha=1[l{i}];[v{i}][l{i}]overlay=enable='between(t,{a},{b})':eof_action=pass[v{i+1}];"
c+=['-i',O+'/s.wav','-filter_complex',f[:-1],'-map',f'[v{len(L)}]','-map',f'{len(L)+1}:a','-r','24','-t',str(len(fs)/24),'-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-movflags','+faststart',out]
subprocess.run(c,check=True);print(len(fs),len(fs)/24)
