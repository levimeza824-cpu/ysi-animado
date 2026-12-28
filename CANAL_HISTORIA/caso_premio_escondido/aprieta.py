"""Quita lo que sobra de cada silencio > .24 s en la voz final y mueve todos los tiempos igual. La pausa de la taza (tras T6) se queda."""
import json,numpy as np,wave,shutil,os
from scipy.io import wavfile
if not os.path.exists("voice/antes"): 
    os.makedirs("voice/antes"); [shutil.copy("voice/"+f,"voice/antes/") for f in ("voice_full48.wav","words_scribe.json","lineas.json","linea_words.json")]
sr,y=wavfile.read("voice/antes/voice_full48.wav"); x=y.astype(float)/32768; m=np.abs(x if x.ndim==1 else x.max(1))
h=480; e=np.array([m[k:k+h].max() for k in range(0,len(m),h)]); q=e<10**(-42/20); C=[]; k=0; LI=json.load(open("voice/antes/lineas.json")); T6=[l for l in LI if l[0]=="T6"][0][2]; FIN=[l for l in LI if l[0]=="R7"][0][2]
while k<len(q):
    if q[k]:
        j=k
        while j<len(q) and q[j]: j+=1
        a,b=k*.01,j*.01
        if b-a>.24 and not a-.3<T6<b+.3 and a<FIN-.2 and a>.1: C.append((a+.13,b-.09))
        k=j
    k+=1
f=lambda t: round(t-sum(max(0,min(t,b)-a) for a,b in C),3)
o=[];p=0
for a,b in C:
    s=y[p:int(a*sr)].copy(); o.append(s); p=int(b*sr)
o.append(y[p:]); fd=int(.004*sr)
for s in o[:-1]: s[-fd:]=(s[-fd:].T*np.linspace(1,0,fd)).T.astype(y.dtype)
for i in range(1,len(o)): o[i]=o[i].copy(); o[i][:fd]=(o[i][:fd].T*np.linspace(0,1,fd)).T.astype(y.dtype)
z=np.concatenate(o); wavfile.write("voice/voice_full48.wav",sr,z)
W=json.load(open("voice/antes/words_scribe.json"))
for w in W["words"]: w["start"],w["end"]=f(w["start"]),f(w["end"])
json.dump(W,open("voice/words_scribe.json","w"),ensure_ascii=False); json.dump([[l[0],f(l[1]),f(l[2])]+l[3:] for l in LI],open("voice/lineas.json","w"))
D={l[0]:l[1] for l in LI}; LW=json.load(open("voice/antes/linea_words.json")); json.dump({k:[[w,round(f(D[k]+a)-f(D[k]),3),round(f(D[k]+b)-f(D[k]),3)] for w,a,b in v] for k,v in LW.items()},open("voice/linea_words.json","w"),ensure_ascii=False)
print("cortes",len(C),"quitado",round(sum(b-a for a,b in C),2),"total",len(z)/sr)
