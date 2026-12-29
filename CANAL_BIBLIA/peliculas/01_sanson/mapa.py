"""Une la voz real con la voz de cada clip hablado: palabras de whisper como guía y dtw para afinar -> mapa.json: clave -> [[seg desde ref.ini, seg clip], ...]"""
import json,re,glob,os,difflib,unicodedata,numpy as np
from dtw import au,mel,R
from concurrent.futures import ProcessPoolExecutor as P
if not os.path.exists("clip_w.txt"):
    t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read();d={}
    for m in re.finditer(r'\\n([a-z]\d{1,2}) ((?:\S+@[\d.]+-[\d.]+ ?)+)',t):
        if m[1] in R:d[m[1]]=m[2].replace('\\','')
    open("clip_w.txt","w").write("\n".join(f"{k} {v}" for k,v in d.items()))
C={l.split()[0]:[(m[0],float(m[1]),float(m[2])) for m in re.findall(r"(\S+)@([\d.]+)-([\d.]+)",l)] for l in open("clip_w.txt")}
W=json.load(open("voice/words_scribe.json"))["words"]
norm=lambda w:re.sub(r"[^a-z0-9ñ]","","".join(c for c in unicodedata.normalize("NFD",w.lower()) if unicodedata.category(c)!="Mn"))
def f(k):
    id,ini,fin=R[k];l=[(w["text"],w["start"]-ini,w["end"]-ini) for w in W if w["who"]==id and w["start"]>=ini-.15 and w["end"]<=fin+.2];c=C[k]
    A=[]
    for tag,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[norm(x[0]) for x in l],[norm(x[0]) for x in c],autojunk=False).get_opcodes():
        if tag=="equal":
            for x,y in zip(l[i1:i2],c[j1:j2]):
                if j1 or x is not l[i1]:A.append((x[1],y[1]))
                A.append((x[2],y[2]))
        elif tag=="replace":
            if j1:A.append((l[i1][1],c[j1][1]))
            A.append((l[i2-1][2],c[j2-1][2]))
    A=sorted(A);x,y=[A[0][0]],[A[0][1]]
    for a,b in A[1:]:
        if a>x[-1]+.03 and b>y[-1]+.01:x.append(a);y.append(b)
    x=[x[0]-3]+x+[x[-1]+3];y=[y[0]-3]+y+[y[-1]+3]
    X,ea=mel(au(f"voice/ref/{k}.mp3"));Y,eb=mel(au(f"vid/crudo/{k}.mp4"));n,m=X.shape[1],Y.shape[1];g=np.interp(np.arange(n)/100,x,y)*100
    D=((X[:,:,None]-Y[:,None,:])**2).sum(0);J=np.arange(m);D=D+.004*np.maximum(0,np.abs(J[None]-g[:,None])-12)**1.5;D[np.abs(J[None]-g[:,None])>45]=9
    Q=np.full((n+1,m+1),np.inf);Q[0,:]=0;S=np.zeros((n+1,m+1),np.int8)
    for i in range(1,n+1):
        for j in range(1,m+1):
            o=(Q[i-1,j-1],Q[i-1,j]+.06,Q[i,j-1]+.06);q=int(np.argmin(o));Q[i,j]=o[q]+D[i-1,j-1];S[i,j]=q
    N=min(n,int((fin-ini)*100));i=N;j=int(Q[N,1:].argmin())+1;r=[]
    while i>0 and j>0:
        r.append((i,j));q=S[i,j];i-=q!=2;j-=q!=1
    r=np.array(r);w=[(a,b) for _,a,b in l];M=[]
    for t in range(1,N,5):
        s=t/100
        if any(a+.0<=s<=b for a,b in w) and (r[:,0]==t).any():M.append([round(s,2),round(float(np.median(r[r[:,0]==t,1]))/100,3)])
    gd=[b-np.interp(a,x,y) for a,b in M];sl=[(q[1]-p[1])/(q[0]-p[0]) for p,q in zip(M,M[1:])]
    return k,M,f"{k} dif con whisper med {np.median(gd):.2f} ({min(gd):.2f},{max(gd):.2f}) vel máx {max(sl):.1f} inicio {M[0]} fin {M[-1]} coste {Q[N].min()/N:.2f}"
if __name__=="__main__":
    print([k for k in R if k not in C]);O={}
    with P(2) as p:
        for k,M,s in p.map(f,R):O[k]=M;print(s)
    json.dump(O,open("mapa.json","w"))
