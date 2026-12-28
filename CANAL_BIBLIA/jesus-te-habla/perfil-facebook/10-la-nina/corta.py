"""corta.py entrada.mp3 salida.mp3 a b [pausa_max]: trozo de voz con las pausas acortadas"""
import sys,subprocess,numpy as np
e,s,a,b=sys.argv[1:5];a,b=float(a),float(b);P=float(sys.argv[5]) if len(sys.argv)>5 else .2
x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",e,"-ar","48000","-ac","1","-f","f32le","-"]),np.float32)[int(a*48000):int(b*48000)].copy()
h=480;r=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);v=r>max(r.max()*.02,.002)
out=[];i=0;f=240
while i<len(v):
    j=i
    while j<len(v) and v[j]==v[i]: j+=1
    seg=x[i*h:j*h].copy()
    if not v[i] and len(seg)>P*48000:
        k=int(P*24000); l,r2=seg[:k].copy(),seg[-k:].copy(); w=np.linspace(1,0,f); l[-f:]*=w; r2[:f]*=w[::-1]; seg=np.concatenate([l,r2])
    out.append(seg);i=j
y=np.concatenate(out);y[:f]*=np.linspace(0,1,f);y[-f:]*=np.linspace(1,0,f)
print(s,round(len(y)/48000,2))
subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar","48000","-ac","1","-i","-","-b:a","192k",s],input=y.astype(np.float32).tobytes())
