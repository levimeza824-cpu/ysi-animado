"""voz.py: recorta los silencios largos de la voz (máx. 0,24 s; 0,34 s tras punto) -> voice/voice.wav"""
import numpy as np, wave
w=wave.open("voice/o.wav"); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).astype(np.float32)/32768; R=48000; h=480
e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]); q=e<np.percentile(e,95)*.03
o=[];p=0;i=0;c=[]
while i<len(q):
    if q[i]:
        j=i
        while j<len(q) and q[j]: j+=1
        d=(j-i)/100; m=.3 if d<.55 else .44
        if d>m+.02:
            a=int((i+m*50)*h); b=int((j-m*50)*h); s=x[p:a].copy(); f=240; s[-f:]*=np.linspace(1,0,f); o.append(s); p=b; c.append((round(i/100,2),round(d,2)))
        i=j
    else: i+=1
s=x[p:].copy(); o.append(s)
for s in o[1:]: s[:240]*=np.linspace(0,1,240)
y=np.concatenate(o); v=wave.open("voice/voice.wav","w"); v.setparams((1,2,R,0,"NONE","")); v.writeframes((y*32767).astype(np.int16).tobytes()); v.close(); print(len(x)/R,"->",len(y)/R,len(c),"pausas",c[:8])
