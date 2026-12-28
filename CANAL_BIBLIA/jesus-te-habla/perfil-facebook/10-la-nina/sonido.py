"""sonido.py: voz + música + ambientes reales -> tmp/mix.wav"""
import subprocess
from plan import TOTAL
s="sound/"; T=s+"tormenta"; K_=s+"calma"; P=s+"prado"; O=s+"ola"; R=s+"trueno"; V=s+"aviso"
E=[(T,0,0,7.6,-11,.4),(R,0,7.3,5.5,-6,.05),(T,8,7.35,3.4,-4,.3),(T,12,10.6,4.8,-15,.4),(K_,0,15.2,6.0,-13,.4),(T,2,21.0,2.5,-14,.4),(K_,6,23.3,4.9,-9,.4),(P,0,27.9,3.6,-8,.4),(T,0,31.3,4.0,-7,.5),(T,5,35.1,2.4,-9,.2),(O,1.2,37.0,1.6,-9,.15),(P,4,37.4,2.5,-8,.2),(T,8,39.7,12.15,-4,.12),(O,0,43.1,3.2,-10,.05),(R,0,45.9,5.4,-8,.05),(K_,2,52.0,2.0,-6,.3),(P,7,53.7,4.7,-8,.4),(T,6,58.1,4.3,-5,.25),(R,0,59.0,3.5,-10,.1),(K_,8,62.2,6.0,-7,.3),(P,2,67.9,7.0,-8,.4),(K_,0,74.6,12.0,-8,.5),(V,0,86.6,1.5,-10,.06),(K_,4,86.4,11.9,-8,.6)]
import re
def med(n,ss,d): return float(re.search(r"mean_volume: (\S+)",subprocess.run(["ffmpeg","-ss",str(ss),"-t",str(d),"-i",f"{n}.mp3","-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr)[1])
E=[(n,ss,t,d,db+(min(32,-23-med(n,ss,d)) if d>1.5 else 6),fa) for n,ss,t,d,db,fa in E]   # todos al mismo nivel de partida
K=["ffmpeg","-v","error","-y","-i","voice/voice.wav","-i","../../../_motor/musica/jesus_te_habla_B.mp3"]; F=["[0]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000[v]",f"[1]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,loudnorm=I=-26:TP=-6,aresample=48000,afade=t=in:d=0.6,afade=t=out:st={TOTAL-2}:d=2[m]"]; J="[v][m]"
for i,(n,ss,t,d,db,fa) in enumerate(E):
    K+=["-ss",str(ss),"-t",str(d),"-i",f"{n}.mp3"]; F.append(f"[{i+2}]aformat=channel_layouts=stereo,volume={db}dB,afade=t=in:d={fa},afade=t=out:st={max(0,d-fa):.2f}:d={fa},adelay={int(t*1000)}:all=1[e{i}]"); J+=f"[e{i}]"
F.append(f"{J}amix=inputs={len(E)+2}:duration=longest:normalize=0,alimiter=limit=0.85:level=0,apad,atrim=0:{TOTAL}[o]")
subprocess.run(K+["-filter_complex",";".join(F),"-map","[o]","-ar","48000","tmp/mix.wav"],check=True)
