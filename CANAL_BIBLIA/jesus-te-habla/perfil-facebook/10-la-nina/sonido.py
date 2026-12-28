"""sonido.py: voz + música + ambientes reales -> tmp/mix.wav"""
import subprocess
from plan import TOTAL
s="sound/"; L=s+"lluvia"
O=s+"campo"; N=s+"noche"; B=s+"cordero"
E=[(L,0,0,13.8,-8,.5),(L,0,13.3,13.4,-9,.5),(L,1,24.8,12.5,-15,.6),(L,0,36.8,4.4,-15,.5),(N,0,40.5,8.3,-10,.6),(O,0,48.2,13.6,-11,.7),(O,0,61.0,13.6,-11,.7),(L,0,71.2,4.4,-15,.5),(O,0,75.2,13.6,-12,.7),(O,0,88.1,13.8,-12,.7),(B,0,56.0,1.5,-14,.1),(B,0,69.6,1.5,-12,.1),(B,0,90.4,1.5,-13,.1)]
import re
def med(n,ss,d): return float(re.search(r"mean_volume: (\S+)",subprocess.run(["ffmpeg","-ss",str(ss),"-t",str(d),"-i",f"{n}.mp3","-af","volumedetect","-f","null","-"],capture_output=True,text=True).stderr)[1])
E=[(n,ss,t,d,db+(min(32,-23-med(n,ss,d)) if d>1.5 else 6),fa) for n,ss,t,d,db,fa in E]   # todos al mismo nivel de partida
K=["ffmpeg","-v","error","-y","-i","voice/voice.wav","-i","../../../_motor/musica/jesus_te_habla_B.mp3"]; F=["[0]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000[v]",f"[1]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,loudnorm=I=-26:TP=-6,aresample=48000,afade=t=in:d=0.6,afade=t=out:st={TOTAL-2}:d=2[m]"]; J="[v][m]"
for i,(n,ss,t,d,db,fa) in enumerate(E):
    K+=["-ss",str(ss),"-t",str(d),"-i",f"{n}.mp3"]; F.append(f"[{i+2}]aformat=channel_layouts=stereo,volume={db}dB,afade=t=in:d={fa},afade=t=out:st={max(0,d-fa):.2f}:d={fa},adelay={int(t*1000)}:all=1[e{i}]"); J+=f"[e{i}]"
F.append(f"{J}amix=inputs={len(E)+2}:duration=longest:normalize=0,alimiter=limit=0.85:level=0,apad,atrim=0:{TOTAL}[o]")
subprocess.run(K+["-filter_complex",";".join(F),"-map","[o]","-ar","48000","tmp/mix.wav"],check=True)
