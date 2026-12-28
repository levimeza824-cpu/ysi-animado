"""sonido.py: voz + música + ambientes reales -> tmp/mix.wav"""
import subprocess
from plan import TOTAL
s="sound/"; O=s+"ovejas"
E=[(O,8,0,7.9,-12,.5),(s+"bosque",5,7.6,3.9,-6,.4),(O,30,7.8,3.5,-10,.4),(s+"bus",60,11.2,4.8,-16,.5),(s+"cocina",4,15.7,3.5,-8,.35),(O,45,18.9,3.7,-9,.5),(s+"mercado",10,26.2,4.9,-9,.5),(s+"mercado",30,30.7,4.2,-14,.5),(s+"sinagoga",8,34.5,10.8,-8,.6),(s+"asombro",.3,43.9,3.2,-10,.4),(s+"sinagoga",30,45.0,3.6,-5,.4),(O,60,48.3,5.4,-9,.5),(s+"sinagoga",50,53.4,3.8,-12,.5),(O,75,56.9,4.8,-9,.5),(s+"olas",60,61.3,5.0,-20,.6),(O,90,65.9,4.6,-8,.5),(s+"bosque",30,70.1,5.0,-7,.5),(s+"mensaje",0,74.55,1.2,-8,.08),(s+"bosque",45,79.0,2.5,-8,.4),(s+"bus",20,81.1,6.1,-7,.5),(s+"olas",10,86.9,8.7,-13,.7),(O,20,86.9,8.7,-12,.7)]
import re
def med(n,ss,d): return float(re.search(r"mean_volume: (\S+)",subprocess.run(["ffmpeg","-ss",str(ss),"-t",str(d),"-i",f"{n}.mp3","-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr)[1])
E=[(n,ss,t,d,db+(min(26,-23-med(n,ss,d)) if d>1.5 else 6),fa) for n,ss,t,d,db,fa in E]   # todos al mismo nivel de partida
c=["ffmpeg","-v","error","-y","-i","voice/voice.wav","-i","../../../_motor/musica/jesus_te_habla_B.mp3"]; f=["[0]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000[v]",f"[1]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,loudnorm=I=-26:TP=-6,aresample=48000,afade=t=in:d=0.6,afade=t=out:st={TOTAL-2}:d=2[m]"]; J="[v][m]"
for i,(n,ss,t,d,db,fa) in enumerate(E):
    c+=["-ss",str(ss),"-t",str(d),"-i",f"{n}.mp3"]; f.append(f"[{i+2}]aformat=channel_layouts=stereo,volume={db}dB,afade=t=in:d={fa},afade=t=out:st={max(0,d-fa):.2f}:d={fa},adelay={int(t*1000)}:all=1[e{i}]"); J+=f"[e{i}]"
f.append(f"{J}amix=inputs={len(E)+2}:duration=longest:normalize=0,alimiter=limit=0.85:level=0,apad,atrim=0:{TOTAL}[o]")
subprocess.run(c+["-filter_complex",";".join(f),"-map","[o]","-ar","48000","tmp/mix.wav"],check=True)
