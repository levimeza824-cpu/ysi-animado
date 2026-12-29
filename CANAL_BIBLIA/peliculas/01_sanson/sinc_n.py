"""Labios de las escenas añadidas: apertura de la boca en la película (movimiento bajo la nariz) contra la voz colocada. sinc_n.py"""
import escenas as X,numpy as np,subprocess
au=lambda f:np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-vn","-ac","1","-ar","8000","-f","s16le","-"]),np.int16)/32768.
e=lambda x:np.log(np.convolve(x**2,np.ones(400)/400,"same")+1e-5)
import os
for k in ("B","D","G","H"):
    V=np.zeros(int(8000*30))
    for a,x,y,s,g in X.E[k]["V"]:
        v=au("voice/"+a)[int(max(x,0)*8000):int(y*8000)];i=int((s+1)*8000);V[i:i+len(v)]+=v
    V=e(V)
    for c,p0,p1,d,h in X.E[k]["P"]:
        if c not in("y7","y8","y14","y19","y21"):continue
        try:E=e(au(f"vid/crudo/{c}.mp4"))
        except Exception as z:print(c,"sin audio");continue
        t=np.arange(p0,p1,.02);y=np.interp(d+(t-p0)*(h-d)/(p1-p0),np.arange(len(E))/8000,E);r=[(np.corrcoef(y,np.interp(t+1+s,np.arange(len(V))/8000,V))[0,1],round(s,2)) for s in np.arange(-.4,.41,.04)]
        print(c,"parecido %.2f"%r[10][0],"mejor %.2f a %+.2f s"%max(r))
