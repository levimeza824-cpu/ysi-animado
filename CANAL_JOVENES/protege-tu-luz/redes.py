"""Versiones por red: portada en los primeros 0,2 s y boton SUBSCRIBE (YouTube) o FOLLOW (resto). python3 redes.py carpeta (0 creditos)"""
import sys,os,subprocess as sp,wave
from concurrent.futures import ThreadPoolExecutor as P
sys.path.insert(0,'../../CANAL_HISTORIA/caso_premio_escondido')
import boton as B
D=sys.argv[1];T0=33.9;B.DUR=9;os.makedirs(D,exist_ok=True)
B.R={'youtube':('SUBSCRIBE','SUBSCRIBED',(214,20,30)),'facebook':('+ FOLLOW','FOLLOWING',(24,104,242))}
with wave.open(D+'/b.wav','wb') as w:w.setnchannels(1);w.setsampwidth(2);w.setframerate(48000);w.writeframes((B.campana()*.5*32767).astype('<i2').tobytes())
def saca(r):
    os.makedirs(f'{D}/{r}',exist_ok=True)
    for i in range(100):B.capa(i/24,r).crop((0,0,1080,760)).save(f'{D}/{r}/{i:03d}.png',compress_level=1)
    sp.run(['ffmpeg','-v','error','-y','-i','protect_your_light.mp4','-i',D+'/b.wav','-framerate','24','-i',f'{D}/{r}/%03d.png','-i','miniatura_2.jpg','-filter_complex',
    f"[2:v]scale=756:-1,setpts=PTS+{T0}/TB[k];[0:v][k]overlay=162:40:eof_action=pass[w];[w][3:v]overlay=enable='lt(t,0.2)'[v];[1:a]adelay={int(T0*1000)}:all=1[b];[0:a][b]amix=2:normalize=0:duration=first[a]",
    '-map','[v]','-map','[a]','-c:v','libx264','-crf','19','-preset','veryfast','-pix_fmt','yuv420p','-c:a','aac','-b:a','192k','-movflags','+faststart',f'{D}/luz_{r}.mp4'],check=True)
with P(2) as p:list(p.map(saca,B.R))
