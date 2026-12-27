"""sonido.py: voz + música + ambientes reales -> tmp/mix.wav"""
import subprocess
from plan import TOTAL
E=[("ovejas",20,31.4,6.1,-17,1),("ovejas",60,62.1,7.4,-15,1),("noche",5,12.0,9.6,-19,1),("alas",2,21.5,3.6,-17,.6),("pajarito",0,5.9,2,-20,.1),("pajarito",0,25.2,2,-18,.1),("pajarito",0,40.3,2,-19,.1),("moneda",0,37.6,2,-16,.05),("lluvia",10,46.0,4.6,-19,.6),("pajarito",0,49.6,2,-21,.1)]
c=["ffmpeg","-v","error","-y","-i","voice/voice.wav","-i","../../../_motor/musica/jesus_te_habla_B.mp3"]; f=["[0]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000[v]",f"[1]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,loudnorm=I=-26:TP=-6,aresample=48000,afade=t=in:d=0.6,afade=t=out:st={TOTAL-2}:d=2[m]"]; L="[v][m]"
for i,(n,ss,t,d,db,fa) in enumerate(E):
    c+=["-ss",str(ss),"-t",str(d),"-i",f"sound/{n}.wav"]; f.append(f"[{i+2}]aformat=channel_layouts=stereo,volume={db}dB,afade=t=in:d={fa},afade=t=out:st={max(0,d-fa):.2f}:d={fa},adelay={int(t*1000)}:all=1[e{i}]"); L+=f"[e{i}]"
f.append(f"{L}amix=inputs={len(E)+2}:duration=longest:normalize=0,alimiter=limit=0.85:level=0,apad,atrim=0:{TOTAL}[o]")
subprocess.run(c+["-filter_complex",";".join(f),"-map","[o]","-ar","48000","tmp/mix.wav"],check=True)
