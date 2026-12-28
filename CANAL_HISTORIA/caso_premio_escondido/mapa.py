"""Dónde dice cada clip cada frase: compara el sonido del clip con la voz de referencia (envolvente + bandas) -> clip_w.txt por plano y vid/<plano>.mp4"""
import json,subprocess,sys,os,numpy as np,shutil
from scipy.signal import stft
from plan import P,MUDO
LAY=json.load(open("voice/ref/lay.json")); LW=json.load(open("voice/antes/linea_words.json")); LF=json.load(open("fb/voice/linea_words.json"))
au=lambda f: np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-ac","1","-ar","16000","-f","f32le","-"]),np.float32)
def feat(x):   # cepstros de 40 bandas, cada 10 ms
    from scipy.fft import dct
    f,t,Z=stft(x,16000,nperseg=512,noverlap=352); e=np.abs(Z)**2; ed=np.geomspace(120,7000,33); B=np.log(np.array([e[(f>=a)&(f<max(b,a+35))].sum(0) for a,b in zip(ed,ed[1:])])+1e-8)
    C=dct(B,axis=0,norm="ortho")[:13]; v=C[0]>np.percentile(C[0],95)-14   # voz / silencio
    C=(C-C[:,v].mean(1,keepdims=True))/(C[:,v].std(1,keepdims=True)+1e-3); C[0]*=1.6; C[:,~v]=0; C[0][~v]=-4; return C
def dtw(R,G):
    n,m=R.shape[1],G.shape[1]; D=np.sqrt(((R[:,:,None]-G[:,None,:])**2).sum(0)); A=np.full((n+1,m+1),1e9); A[0,0]=0; B=np.zeros((n+1,m+1),int)
    for i in range(1,n+1):
        for j in range(1,m+1):
            c=(A[i-1,j-1],A[i-1,j]+.6,A[i,j-1]+.6); k=int(np.argmin(c)); A[i,j]=c[k]+D[i-1,j-1]; B[i,j]=k
    j=m; i=n; M=[[] for _ in range(n+1)]; co=A[n,j]/n
    while i>0 and j>0:
        M[i-1].append(j-1); k=B[i,j]; i-=k in(0,1); j-=k in(0,2)
    return np.array([np.mean(x) if x else np.nan for x in M[:n]]),co
O={}; J=json.load(open("vid_jobs.json")); Q={}
FIJO=json.load(open("fijo.json")) if os.path.exists("fijo.json") else {}   # {clip:[inicio,fin]} de la voz, si un ruido confunde
def tramo(x):
    from scipy.signal import butter,sosfilt
    y=sosfilt(butter(4,[150,4000],"band",fs=16000,output="sos"),x); e=np.array([np.sqrt((y[k:k+320]**2).mean()) for k in range(0,len(y)-320,320)]); d=20*np.log10(e/np.percentile(e,97)+1e-6)>-22
    d=np.convolve(d,np.ones(5),"same")>=4; i=np.where(d)[0]; return max(0,i[0]*2-2),i[-1]*2+4   # en centésimas
def uno(c):
    xr,xg=au(f"voice/ref/c{c}.mp3"),au(f"vid/c{c}.mp4"); r0,r1=tramo(xr[:int((LAY[c][-1][2]+.05)*16000)]); g0,g1=[int(v*100) for v in FIJO[c]] if c in FIJO else tramo(xg)
    R,G=feat(xr),feat(xg); g1=min(g1,G.shape[1]); m,co=dtw(R[:,r0:r1],G[:,g0:g1]); return c,np.r_[g0-np.arange(r0,0,-1),m+g0]/100,co
from concurrent.futures import ProcessPoolExecutor
if __name__!="__main__": sys.exit()
for c,m,co in ProcessPoolExecutor(4).map(uno,[c for c in LAY if os.path.exists(f"vid/c{c}.mp4")]): Q[c]=m; O[c]=co
print("costo",{c:round(v,2) for c,v in O.items()})
def en(c,t): m=Q[c]; return float(np.interp(t*100,np.arange(len(m)),m))
out=open("clip_w.txt","w")
for p in P:
    i,l,c=p[:3]
    if not os.path.exists(f"vid/c{c}.mp4"): continue
    job=J.get(str(c),"x"); jf=f"vid/.{i}.job"
    if c in MUDO:
        shutil.copy(f"vid/c{c}.mp4",f"vid/{i}.mp4"); continue
    if not(os.path.exists(jf) and open(jf).read()==job and os.path.exists(f"vid/{i}_orig.mp4")): 
        shutil.copy(f"vid/c{c}.mp4",f"vid/{i}.mp4"); open(jf,"w").write(job); 
        if os.path.exists(f"vid/.{i}.hecho"): os.remove(f"vid/.{i}.hecho")
    a,b=(p[3],p[4] if len(p)>4 else None) if len(p)>3 else (0,None); L0=[x[1] for x in LAY[str(c)] if x[0]==l][0]
    out.write(f"{i}.mp4 "+" ".join(f"{w.replace(' ','')}@{en(str(c),L0+x):.2f}-{max(en(str(c),L0+x)+.04,en(str(c),L0+y)):.2f}" for w,x,y in LW[l][a:b])+"\n")
# versión "sígueme": plano 22 con el clip 18
L0=LAY["18"][0][1]; job=J["18"]
if not(os.path.exists("fb/vid/.22.job") and os.path.exists("fb/vid/22_orig.mp4")):
    shutil.copy("vid/c18.mp4","fb/vid/22.mp4"); open("fb/vid/.22.job","w").write(job)
open("fb/clip_w.txt","w").write("22.mp4 "+" ".join(f"{w}@{en('18',L0+x):.2f}-{max(en('18',L0+x)+.04,en('18',L0+y)):.2f}" for w,x,y in LF["R5"])+"\n")
json.dump({"22":LF["R5"]},open("fb/voice/plano_words.json","w"))
