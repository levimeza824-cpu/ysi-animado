"""sonido.py: voz + música + ambientes reales -> tmp/mix.wav"""
import subprocess
from plan import TOTAL
P,O,L="../02-pajarito/sound/","../03-fogata/sound/","../04-llore/sound/"
E=[(O+"ovejas",5,0,13.8,-19,.7),(L+"ventana",12,13.4,6.9,-17,.7),(O+"ovejas",25,19.8,15.6,-20,.8),(O+"fuego",5,35.2,4.9,-15,.5),(O+"olas",5,39.6,10.8,-19,.7),(O+"ovejas",45,50.0,8.6,-19,.7),(P+"pajarito",0,58.2,4.7,-24,.5),(L+"viento",10,62.5,8.2,-24,.7),(O+"ovejas",60,70.3,15.5,-19,1),(P+"pajarito",0,75.0,4.5,-26,.6)]
c=["ffmpeg","-v","error","-y","-i","voice/voice.wav","-i","../../../_motor/musica/jesus_te_habla_B.mp3"]; f=["[0]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000[v]",f"[1]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,loudnorm=I=-26:TP=-6,aresample=48000,afade=t=in:d=0.6,afade=t=out:st={TOTAL-2}:d=2[m]"]; J="[v][m]"
for i,(n,ss,t,d,db,fa) in enumerate(E):
    c+=["-ss",str(ss),"-t",str(d),"-i",f"{n}.wav"]; f.append(f"[{i+2}]aformat=channel_layouts=stereo,volume={db}dB,afade=t=in:d={fa},afade=t=out:st={max(0,d-fa):.2f}:d={fa},adelay={int(t*1000)}:all=1[e{i}]"); J+=f"[e{i}]"
f.append(f"{J}amix=inputs={len(E)+2}:duration=longest:normalize=0,alimiter=limit=0.85:level=0,apad,atrim=0:{TOTAL}[o]")
subprocess.run(c+["-filter_complex",";".join(f),"-map","[o]","-ar","48000","tmp/mix.wav"],check=True)
