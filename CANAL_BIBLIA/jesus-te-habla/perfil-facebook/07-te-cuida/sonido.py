"""sonido.py: voz + música + ambientes reales -> tmp/mix.wav"""
import subprocess
from plan import TOTAL
s="sound/"; O=s+"ovejas"
E=[(O,5,0,9.6,-7,.5),(s+"fuego",5,14.4,3.6,-9,.4),(s+"lluvia",8,17.7,4.9,0,.5),(O,25,22.4,4.4,-8,.5),(s+"cerdos",3,26.5,4.7,-13,.4),("../04-llore/sound/viento",10,30.9,3.8,-24,.5),(s+"lluvia",60,34.4,5.0,0,.5),(O,45,39.2,6.0,-8,.6),(s+"pasos",.7,44.95,1.6,-3,.2),(O,60,46.5,9.9,-9,.6),(s+"fiesta",4,56.2,3.8,-4,.4),(O,75,59.6,8.5,-9,.6),(s+"tel",0,68.0,1.5,-5,.08),(O,90,72.0,12,-7,.8),("../02-pajarito/sound/pajarito",0,77.0,4.5,-26,.6)]
c=["ffmpeg","-v","error","-y","-i","voice/voice.wav","-i","../../../_motor/musica/jesus_te_habla_B.mp3"]; f=["[0]aresample=48000,aformat=channel_layouts=stereo,loudnorm=I=-15:TP=-2:LRA=7,aresample=48000[v]",f"[1]atrim=0:{TOTAL},asetpts=PTS-STARTPTS,loudnorm=I=-26:TP=-6,aresample=48000,afade=t=in:d=0.6,afade=t=out:st={TOTAL-2}:d=2[m]"]; J="[v][m]"
for i,(n,ss,t,d,db,fa) in enumerate(E):
    c+=["-ss",str(ss),"-t",str(d),"-i",f"{n}.wav"]; f.append(f"[{i+2}]aformat=channel_layouts=stereo,volume={db}dB,afade=t=in:d={fa},afade=t=out:st={max(0,d-fa):.2f}:d={fa},adelay={int(t*1000)}:all=1[e{i}]"); J+=f"[e{i}]"
f.append(f"{J}amix=inputs={len(E)+2}:duration=longest:normalize=0,alimiter=limit=0.85:level=0,apad,atrim=0:{TOTAL}[o]")
subprocess.run(c+["-filter_complex",";".join(f),"-map","[o]","-ar","48000","tmp/mix.wav"],check=True)
