"""aprieta.py <entrada> <salida.wav> [tope]: deja las pausas de la voz en 'tope' segundos como máximo (cortes en silencio, con fundido)."""
import sys,subprocess,re,numpy as np
from scipy.io import wavfile
i,o=sys.argv[1:3]; top=float(sys.argv[3]) if len(sys.argv)>3 else .36
x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",i,"-ac","1","-ar","48000","-f","s16le","-"]),np.int16).astype(float)
e=subprocess.run(["ffmpeg","-hide_banner","-i",i,"-af","silencedetect=n=-38dB:d=0.18","-f","null","-"],capture_output=True,text=True).stderr
A=[float(v) for v in re.findall(r"silence_start: ([\d.]+)",e)];B=[float(v) for v in re.findall(r"silence_end: ([\d.]+)",e)]
P=[];p=0;f=240
for a,b in zip(A,B):
    if b-a>top: c=int((a+top/2)*48000);d=int((b-top/2)*48000);P.append(x[p:c].copy());p=d
P.append(x[p:].copy())
for q in P: q[:f]*=np.linspace(0,1,f); q[-f:]*=np.linspace(1,0,f)
y=np.concatenate(P); wavfile.write(o,48000,y.astype(np.int16)); print(len(x)/48000,'->',len(y)/48000)
