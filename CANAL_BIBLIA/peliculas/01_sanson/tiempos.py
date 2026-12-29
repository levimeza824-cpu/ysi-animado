"""Tiempos de cada palabra cuando ElevenLabs no los da: reparte las frases del guion entre los silencios del audio (programación dinámica).
uso: tiempos.py n1 n2 sanson"""
import sys,re,subprocess,numpy as np
from guion import L
def silencios(x,sr,um):
    h=sr//100;e=np.sqrt(np.mean(x[:len(x)//h*h].reshape(-1,h)**2,1)+1e-12);q=e<um;R=[];s=None
    for k,z in enumerate(list(q)+[False]):
        if z and s is None:s=k
        if not z and s is not None:
            if k-s>=7:R.append((s/100,k/100))
            s=None
    return R
if __name__=="__main__":
    for v in sys.argv[1:]:
        x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f"voice/{v}.mp3","-ac","1","-ar","16000","-f","f32le","-"]),np.float32)
        D=len(x)/16000;S=silencios(x,16000,.012*np.sqrt((x**2).mean())/.06)
        if S[0][0]>.02:S=[(0,0)]+S
        if S[-1][1]<D-.05:S=S+[(D,D)]
        # frases cortadas en la puntuación: (palabras, fin de línea, fin de frase)
        F=[]
        for l in L:
            if l[1]!=v:continue
            c=[]
            W=l[2].split()
            for i,w in enumerate(W):
                c.append(w)
                if i==len(W)-1 or re.search(r"[.,:?!]$",w):F.append((c,2 if i==len(W)-1 else 1 if w[-1] in ".?!" else 0));c=[]
        dur=lambda W:sum(len(re.sub(r"\W","",w))*.058+.045 for w in W)
        voz=S[-1][0]-S[0][1]-sum(b-a for a,b in S[1:-1]);n,m=len(F),len(S);K=voz/sum(dur(f[0]) for f in F)
        C=np.full((n+1,m),1e9);P=np.zeros((n+1,m),int);C[0,0]=0;cs=np.cumsum([b-a for a,b in S])
        for i,(W,f) in enumerate(F,1):
            d=dur(W)*K
            for j in range(1,m):
                for k in range(max(0,j-9),j+1):
                    if C[i-1,k]>1e8:continue
                    if k==j:
                        c=C[i-1,k]+(9 if f else .35)+d   # coma sin silencio: se suma a la siguiente
                        continue
                    r=S[j][0]-S[k][1]-(cs[j-1]-cs[k] if j-1>k else 0)
                    c=C[i-1,k]+np.log(max(r,.05)/d)**2*3*min(1,d)+.0+(j-k-1)*.12-min(S[j][1]-S[j][0],.6)*(.5+f*.9)
                    if c<C[i,j]:C[i,j]=c;P[i,j]=k
        # comas sin silencio: se permiten uniendo frases de antemano si hace falta
        j=m-1;out=[];
        if C[n,j]>1e8:print(v,"no alinea");continue
        for i in range(n,0,-1):
            k=P[i,j];a,b=S[k][1],S[j][0];W=F[i-1][0];p=np.cumsum([0]+[len(re.sub(r"\W","",w))*.058+.045 for w in W]);p=a+(b-a)*p/p[-1]
            out[:0]=[f"{w}@{p[z]:.2f}-{p[z+1]-.03:.2f}" for z,w in enumerate(W)];j=k
        open(f"voice/{v}_w.txt","w").write(" ".join(out));print(v,round(D,1),"s",n,"frases",m,"silencios, costo",round(C[n,m-1],1),len(out),"palabras")
