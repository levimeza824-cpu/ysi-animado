"""inicio2.py: inicio dentro de la casa (voz nina7) + Jesús llega por detrás. Desde 8,2 s queda la voz de voice_v2.wav, con "Yo me quedo" un poco después."""
import subprocess,json,numpy as np
SR=48000
R=lambda f:np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-ar","48000","-ac","1","-f","f32le","-"]),np.float32).copy()
def W(x,f,*o): subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar","48000","-ac","1","-i","-",*o,f],input=x.astype(np.float32).tobytes(),check=True)
def pon(d,x,a,b,t,f=480): q=x[int(a*SR):int(b*SR)].copy(); q[:f]*=np.linspace(0,1,f); q[-f:]*=np.linspace(1,0,f); i=int(t*SR); d[i:i+len(q)]+=q[:len(d)-i]
x=R("voice/nina7_orig.mp3"); n=np.zeros(int(8.2*SR),np.float32)
for a,b,t in [(.12,1.12,0.0),(1.29,2.45,1.24),(2.53,4.02,2.44),(4.07,5.52,3.98),(5.58,6.06,5.36),(6.62,7.90,5.62),(8.58,9.80,6.85),(10.05,10.31,7.92)]: pon(n,x,a,b,t)
W(n,"tmp/n1.wav","-af","acompressor=threshold=0.1:ratio=2.5:attack=8:release=120,loudnorm=I=-17:TP=-2:LRA=9"); n=R("tmp/n1.wav")[:int(8.2*SR)]
v=R("voice/voice_v2.wav"); v[:int(8.2*SR)]=0; v[:len(n)]+=n
i,j=int(12.40*SR),int(13.96*SR); z=v[i:j].copy(); v[i:j]=0; g=np.zeros_like(v); g[i:j]=z   # No. / Yo me quedo.
pon(v,g,12.42,12.90,12.38); pon(v,g,12.92,13.74,13.10)
W(v,"voice/voice.wav","-af","alimiter=limit=0.9:level=false")
t=json.load(open("voice/turnos_v2.json")); t["n1"]=[0,8.1]; t["j2"]=[12.38,13.92]; json.dump(t,open("voice/turnos.json","w"))
