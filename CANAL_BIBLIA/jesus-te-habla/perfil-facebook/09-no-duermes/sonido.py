"""sonido.py: voz + música + ambientes reales -> tmp/mix.wav"""
import subprocess
from plan import TOTAL
s="sound/"; O=s+"ovejas"
f=s+"fogata";v=s+"viento";p=s+"plaza";r=s+"rio";l=s+"lluvia";c=s+"monedas";g=s+"pajaros"
E=[(f,20,0,7.6,-13,.4),(l,30,7.4,6.3,-7,.4),(g,20,13.5,3.5,-13,.4),(O,20,16.8,6.5,-9,.5),(g,60,16.8,6.5,-14,.5),(O,50,23.1,3.1,-10,.4),(g,40,23.1,5.6,-9,.5),(s+"pasos",3,26.1,2.5,-10,.2),(p,20,28.5,10.7,-9,.5),(O,80,28.5,3.5,-13,.4),(v,20,33.4,9.8,-14,.5),(p,60,39.0,4.2,-14,.5),(g,90,43.0,4.9,-11,.5),(O,100,43.0,4.9,-13,.5),(f,50,47.7,12.6,-13,.5),(c,5.3,48.8,2.2,-9,.15),(c,24.5,52.2,3.6,-8,.15),(v,60,60.1,6.8,-9,.5),(O,30,60.1,6.8,-13,.5),(s+"pasos",10,66.8,3.0,-9,.2),(v,80,66.8,3.0,-13,.3),(O,120,69.7,3.5,-13,.5),(g,10,73.0,6.2,-11,.5),(r,20,79.1,3.5,-10,.4),(O,60,79.1,3.4,-12,.4),(p,90,82.4,5.3,-15,.5),(s+"aviso",0,87.75,1.6,-10,.08),(f,80,87.6,5.4,-17,.5),(f,30,92.8,8.5,-8,.6),(O,140,92.8,8.5,-14,.7)]
import re
def med(n,ss,d): return float(re.search(r"mean_volume: (\S+)",subprocess.run(["ffmpeg","-ss",str(ss),"-t",str(d),"-i",f"{n}.mp3","-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr)[1])
E=[(n,ss,t,d,db+(min(26,-23-med(n,ss,d)) if d>1.5 else 6),fa) for n,ss,t,d,db,fa in E]   # todos al mismo nivel de partida
K=["ffmpeg","-v","error","-y","-i","voice/voice.wav","-i","../../../_motor/musica/jesus_te_habla_B.mp3"]; F=["[0]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000[v]",f"[1]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,loudnorm=I=-26:TP=-6,aresample=48000,afade=t=in:d=0.6,afade=t=out:st={TOTAL-2}:d=2[m]"]; J="[v][m]"
for i,(n,ss,t,d,db,fa) in enumerate(E):
    K+=["-ss",str(ss),"-t",str(d),"-i",f"{n}.mp3"]; F.append(f"[{i+2}]aformat=channel_layouts=stereo,volume={db}dB,afade=t=in:d={fa},afade=t=out:st={max(0,d-fa):.2f}:d={fa},adelay={int(t*1000)}:all=1[e{i}]"); J+=f"[e{i}]"
F.append(f"{J}amix=inputs={len(E)+2}:duration=longest:normalize=0,alimiter=limit=0.85:level=0,apad,atrim=0:{TOTAL}[o]")
subprocess.run(K+["-filter_complex",";".join(F),"-map","[o]","-ar","48000","tmp/mix.wav"],check=True)
