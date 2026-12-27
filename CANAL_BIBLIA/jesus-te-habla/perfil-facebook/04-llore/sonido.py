"""sonido.py: voz + música + ambientes reales -> tmp/mix.wav"""
import subprocess
from plan import TOTAL
E=[("ventana",10,0,4.9,-18,.4),("gotas",10,4.5,6.8,-19,.6),("ventana",40,10.9,14.4,-18,.5),("llanto",0,25.3,4.0,-21,.4),("viento",5,28.9,8.3,-22,.6),("llanto",8,34.7,2.6,-24,.4),("viento",20,36.8,14.6,-23,.8),("viento",36,51.0,11.0,-20,.8),("gotas",60,53.7,4.3,-20,.5),("ovejas",10,61.6,11.0,-17,1)]
c=["ffmpeg","-v","error","-y","-i","voice/voice.wav","-i","../../../_motor/musica/jesus_te_habla_B.mp3"]; f=["[0]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000[v]",f"[1]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,loudnorm=I=-26:TP=-6,aresample=48000,afade=t=in:d=0.6,afade=t=out:st={TOTAL-2}:d=2[m]"]; L="[v][m]"
for i,(n,ss,t,d,db,fa) in enumerate(E):
    c+=["-ss",str(ss),"-t",str(d),"-i",f"sound/{n}.wav"]; f.append(f"[{i+2}]aformat=channel_layouts=stereo,volume={db}dB,afade=t=in:d={fa},afade=t=out:st={max(0,d-fa):.2f}:d={fa},adelay={int(t*1000)}:all=1[e{i}]"); L+=f"[e{i}]"
f.append(f"{L}amix=inputs={len(E)+2}:duration=longest:normalize=0,alimiter=limit=0.85:level=0,apad,atrim=0:{TOTAL}[o]")
subprocess.run(c+["-filter_complex",";".join(f),"-map","[o]","-ar","48000","tmp/mix.wav"],check=True)
