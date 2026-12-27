"""sonido.py: voz + música + ambientes reales -> tmp/mix.wav"""
import subprocess
from plan import TOTAL
E=[("fuego",10,0,4.9,-15,.4),("olas",20,4.3,8.4,-22,.6),("fuego",40,16.0,3.6,-19,.4),("fuego",50,19.3,2.9,-22,.3),("gallo",0,21.3,2.45,-17,.1),("lluvia",30,22.0,3.0,-19,.4),("olas",60,32.3,8.6,-20,.6),("brasa",20,37.9,3.0,-19,.3),("fuego",70,40.6,6.9,-19,.5),("olas",90,47.2,5.0,-22,.5),("ovejas",5,52.0,4.3,-17,.6),("ovejas",30,61.7,10,-19,1)]
c=["ffmpeg","-v","error","-y","-i","voice/voice.wav","-i","../../../_motor/musica/jesus_te_habla_B.mp3"]; f=["[0]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000[v]",f"[1]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,loudnorm=I=-26:TP=-6,aresample=48000,afade=t=in:d=0.6,afade=t=out:st={TOTAL-2}:d=2[m]"]; L="[v][m]"
for i,(n,ss,t,d,db,fa) in enumerate(E):
    c+=["-ss",str(ss),"-t",str(d),"-i",f"sound/{n}.wav"]; f.append(f"[{i+2}]aformat=channel_layouts=stereo,volume={db}dB,afade=t=in:d={fa},afade=t=out:st={max(0,d-fa):.2f}:d={fa},adelay={int(t*1000)}:all=1[e{i}]"); L+=f"[e{i}]"
f.append(f"{L}amix=inputs={len(E)+2}:duration=longest:normalize=0,alimiter=limit=0.85:level=0,apad,atrim=0:{TOTAL}[o]")
subprocess.run(c+["-filter_complex",";".join(f),"-map","[o]","-ar","48000","tmp/mix.wav"],check=True)
