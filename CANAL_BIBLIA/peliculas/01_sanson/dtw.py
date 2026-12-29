"""Compara la voz que trae cada clip hablado con la voz real (dtw sobre bandas mel) -> dtw.json: clave -> [[seg voz, seg clip], ...]"""
import subprocess,json,numpy as np
from scipy.signal import stft
from concurrent.futures import ProcessPoolExecutor as P
R=json.load(open("voice/ref.json"));sr=16000;hop=160
def au(f):return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-vn","-ac","1","-ar",str(sr),"-f","s16le","-"]),np.int16)/32768
ed=np.geomspace(90,7000,27);B=None
def mel(x):
    f,t,Z=stft(x,sr,nperseg=512,noverlap=512-hop);A=np.abs(Z)**2;M=np.array([A[(f>=a)&(f<max(b,a+32))].sum(0) for a,b in zip(ed,ed[1:])]);M=np.log(M+1e-7*M.max()+1e-12)
    e=M.max()if 0 else np.log((A.sum(0))+1e-12);return (M-M.mean(1,keepdims=True))/(M.std(1,keepdims=True)+1e-6)/5,e
def f(k):
    a,b=au(f"voice/ref/{k}.mp3"),au(f"vid/crudo/{k}.mp4");X,ea=mel(a);Y,eb=mel(b);n,m=X.shape[1],Y.shape[1]
    D=((X[:,:,None]-Y[:,None,:])**2).sum(0);C=np.full((n+1,m+1),np.inf);C[0,:]=0;S=np.zeros((n+1,m+1),np.int8);p=.06
    for i in range(1,n+1):
        for j in range(1,m+1):
            o=(C[i-1,j-1],C[i-1,j]+p,C[i,j-1]+p);q=int(np.argmin(o));C[i,j]=o[q]+D[i-1,j-1];S[i,j]=q
    j=int(C[n,max(1,m//2):].argmin())+max(1,m//2);i=n;r=[]
    while i>0 and j>0:
        r.append((i,j));q=S[i,j];i-=q!=2;j-=q!=1
    r=np.array(r[::-1]);g=[[round(t/100,2),round(float(np.median(r[r[:,0]==t,1]))/100,2)] for t in range(1,n+1,5) if (r[:,0]==t).any() and ea[min(t,n-1)]>ea.max()-7]
    return k,g,round(n/100,2),round(m/100,2),float(C[n].min()/n)
if __name__=="__main__":
    O={}
    with P(4) as p:
        for k,g,n,m,c in p.map(f,R):
            d=np.array([y-x for x,y in g]);O[k]=g;print(k,n,m,"coste %.2f"%c,"desfase med %.2f min %.2f max %.2f"%(np.median(d),d.min(),d.max()))
    json.dump(O,open("dtw.json","w"))
