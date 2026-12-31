# python3 arma.py carpeta_cuadros salida.mp4
import json,glob,subprocess,sys,os
O,out=sys.argv[1:3];V=[f'{O}/e{k}.mp4' for k in ('1','2','3','4a','4c','5','8','9','6b','6c','7a','7b')]
open(O+'/l.txt','w').write(''.join(f"file '{os.path.abspath(f)}'\n" for f in V));L=json.load(open(O+'/l.json'))
c=['ffmpeg','-v','error','-y','-f','concat','-safe','0','-i',O+'/l.txt'];f='[0:v]setpts=N/(24*TB),scale=1080:1920:flags=lanczos,eq=contrast=1.08:saturation=1.12,vignette=PI/7[v0];'
for i,(a,b) in enumerate(L):
    c+=['-loop','1','-t',str(b),'-i',f'{O}/L{i}.png'];f+=f"[{i+1}:v]format=rgba,fade=in:st={a}:d=0.15:alpha=1,fade=out:st={b-.2:.2f}:d=0.2:alpha=1[l{i}];[v{i}][l{i}]overlay=enable='between(t,{a},{b})':eof_action=pass[v{i+1}];"
c+=['-i',O+'/s.wav','-filter_complex',f[:-1],'-map',f'[v{len(L)}]','-map',f'{len(L)+1}:a','-r','24','-t','48.875','-c:v','libx264','-crf','19','-preset','fast','-pix_fmt','yuv420p','-af','volume=-1dB','-c:a','aac','-b:a','160k','-movflags','+faststart',out]
subprocess.run(c,check=True)
