"""Comprueba labios: la voz del clip, pasada por el mapa final, contra la voz de la película (parecido y desfase)"""
import monta as M,numpy as np,subprocess
au=lambda f:np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-vn","-ac","1","-ar","8000","-f","s16le","-"]),np.int16)/32768.
e=lambda x:np.log(np.convolve(x**2,np.ones(400)/400,"same")+1e-5)
V=e(au("voice/voice_full48.wav"));o=[]
for i,p in enumerate(M.PL):
    if not p[4]:continue
    n0,m=M.mapa(i);E=e(au(f"vid/crudo/{p[0]}.mp4"));t=(n0+np.arange(len(m)))/24;a,b=p[4][1:3];k=(t>=a)&(t<=b);y=np.interp(m[k],np.arange(len(E))/8000,E);r=[]
    for s in np.arange(-.4,.41,.04):r.append((np.corrcoef(y,np.interp(t[k]+s,np.arange(len(V))/8000,V))[0,1],round(s,2)))
    c=max(r);z=r[10][0];o.append(abs(c[1]));
    if z<.6 or abs(c[1])>.09:print(p[0],"parecido %.2f mejor %.2f a %+.2f s"%(z,*c))
print("planos",len(o),"desfase medio %.3f"%np.mean(o))
