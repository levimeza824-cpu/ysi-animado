"""Versiones por red: boton SUBSCRIBE (YouTube) o FOLLOW (resto), vertical para TikTok/Instagram y portada vertical.
python3 redes.py carpeta_temporal  (0 creditos)"""
import sys,os,subprocess as sp,wave
sys.path.insert(0,'../../CANAL_HISTORIA/caso_premio_escondido')
import boton as B
from PIL import Image,ImageDraw,ImageFont
D=sys.argv[1];os.makedirs(D,exist_ok=True);V='what_if_every_lie.mp4';T0=74.0;N=90;B.DUR=9
B.R={'youtube':('SUBSCRIBE','SUBSCRIBED',(214,20,30)),'facebook':('+ FOLLOW','FOLLOWING',(24,104,242))}
for r in B.R:
    os.makedirs(f'{D}/{r}',exist_ok=True)
    for i in range(N):B.capa(i/24,r).crop((0,0,1080,760)).save(f'{D}/{r}/{i:03d}.png',compress_level=1)
a=B.campana()
with wave.open(D+'/b.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((a*.5*32767).astype('<i2').tobytes())
def txt(d,s,xy,tam,c):
    f=ImageFont.truetype(B.FB,tam)
    for dx,col in ((8,'#14182c'),(0,c)):d.text((xy[0]+dx,xy[1]+dx),s,font=f,fill=col,stroke_width=tam//8,stroke_fill='#14182c',anchor='mm')
# titulo del vertical
t=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(t);txt(d,'WHAT IF EVERY LIE',(540,390),88,'white');txt(d,'MADE YOU HEAVIER?',(540,505),86,'#ffcd28');t.save(D+'/tit.png')
# portada vertical
sp.run(['ffmpeg','-v','error','-y','-ss',os.environ.get('TP','35.0'),'-i',V,'-frames:v','1',D+'/p.png'],check=True)
X=int(os.environ.get('XP','656'));p=Image.open(D+'/p.png').convert('RGB').crop((X,0,X+608,1080)).resize((1080,1920),Image.LANCZOS)
d=ImageDraw.Draw(p);txt(d,'+1 KG',(540,400),210,'#ff3b30');txt(d,'PER LIE',(540,600),170,'white');p.save('portada_vertical.jpg',quality=92)
A='[1:a]adelay=74000:all=1[b];[0:a][b]amix=2:normalize=0:duration=first[a]'
def saca(red,fc,sal,extra=()):
    sp.run(['ffmpeg','-v','error','-y','-i',V,'-i',D+'/b.wav','-framerate','24','-i',f'{D}/{red}/%03d.png',*extra,'-filter_complex',fc+';'+A,'-map','[v]','-map','[a]','-r','24','-c:v','libx264','-crf','20','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',sal],check=True)
H=f'[2:v]scale=756:-1,setpts=PTS+{T0}/TB[k];[0:v][k]overlay=1130:500:eof_action=pass'
saca('youtube',H+'[v]',D+'/youtube.mp4')
saca('facebook',H+"[w];[3:v]scale=1920:1080[m];[w][m]overlay=enable='lt(t,0.2)'[v]",D+'/facebook.mp4',('-i','miniatura_2.jpg'))
saca('facebook',f"[0:v]split[x][y];[x]scale=270:480:force_original_aspect_ratio=increase,crop=270:480,gblur=12,eq=brightness=-.12,scale=1080:1920[f];[y]scale=1080:-2[g];[f][g]overlay=0:650[h];[h][3:v]overlay[j];[2:v]setpts=PTS+{T0}/TB[k];[j][k]overlay=0:1060:eof_action=pass[w];[w][4:v]overlay=enable='lt(t,0.2)'[v]",D+'/vertical.mp4',('-i',D+'/tit.png','-i','portada_vertical.jpg'))
