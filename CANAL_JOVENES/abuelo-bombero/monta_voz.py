"""Une las 4 voces en el orden del guion -> voz/voz.mp3 (YouTube) y voz/voz_fb.mp3 ("follow"), con voz/tiempos*.json para bocas y subtitulos."""
import json,re,subprocess,sys,numpy as np
SR=48000
def carga(p): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{p}.mp3','-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True).stdout,np.float32).copy()
P={p:(carga(p),json.load(open(f'voz/{p}.json'))) for p in ['n1','n2','n3','n4','grandpa','brad','captain']}
norm=lambda s:re.sub(r'[^a-z]','',re.sub(r'\[.*?\]','',s.lower()))
def env(a):  # volumen cada 10 ms, en dB
    n=SR//100; m=len(a)//n; return 20*np.log10(np.sqrt((a[:m*n].reshape(m,n)**2).mean(1))+1e-6)
E={p:env(a) for p,(a,_) in P.items()}
def parrafos(p):
    d={}
    for i,w,a,b in P[p][1]: d.setdefault(i,[]).append((w,a,b))
    return d
PISTA={'Narrator':['n1','n2','n3','n4'],'Grandpa':['grandpa'],'Brad':['brad'],'Captain':['captain']}
CLAVE=[(p,i,norm(''.join(w for k,(w,_,_) in enumerate(v) if not('-' in w and k and v[k-1][0]==w)))) for p in P for i,v in parrafos(p).items()]
def busca(t,per,usadas):  # solo en las pistas de ese personaje, y cada toma una sola vez
    k=norm(re.sub(r'\s+','',t)); c=[(p,i) for p,i,q in CLAVE if p in PISTA[per] and (p,i) not in usadas and (q==k or (q[:14]==k[:14] and q[-10:]==k[-10:]))]
    assert c,(per,t[:50]); usadas.add(c[0]); return c[0]
def trozo(p,i):
    a,_=P[p]; ks=sorted(parrafos(p)); v=parrafos(p)[i]; j=ks.index(i)
    lo=parrafos(p)[ks[j-1]][-1][2] if j else 0; hi=parrafos(p)[ks[j+1]][0][1] if j<len(ks)-1 else len(a)/SR
    e=E[p]
    def quieto(t0,t1):  # centro del tramo mas silencioso entre dos parrafos
        i0,i1=int(max(0,t0-.12)*100),int(min(len(e)/100,t1+.12)*100); s=np.where(e[i0:i1]<-38)[0]
        if not len(s): return (t0+t1)/2
        g=max(np.split(s,np.where(np.diff(s)>1)[0]+1),key=len); return (i0+(g[0]+g[-1])/2)/100
    t0=quieto(lo,v[0][1]) if j else 0; t1=quieto(v[-1][2],hi) if j<len(ks)-1 else len(a)/SR
    h=np.where(e[int(t0*100):int(t1*100)]>-38)[0]
    s=max(t0,t0+h[0]/100-.03); f=min(t1,t0+h[-1]/100+.09)
    x=a[int(s*SR):int(f*SR)].copy(); n=int(.008*SR); x[:n]*=np.linspace(0,1,n); x[-n*3:]*=np.linspace(1,0,n*3)
    act=e[int(s*100):int(f*100)]; act=act[act>-38]; g=10**((-19.5-10*np.log10((10**(act/10)).mean()))/20)
    if len(act)<60: g=min(g,1.6)
    return x*g,s,v
def arma(sal,fb):
    L=[l.split('|',2) for l in open('voz/orden.txt').read().split('\n') if l.strip()]; out=np.zeros(0,np.float32); T=[]; ant=None; us=set()
    for esc,per,t in L:
        p,i=busca(t,per,us); x,s,v=trozo(p,i)
        if fb and t.startswith("If you've ever"):
            y,s2,v2=trozo('n2',7); k=[z for z in v if z[0]=='Because'][0][1]-.12; x2=x[int((k-s)*SR):]
            piezas=[(y,s2,v2),(x2,k,[z for z in v if z[1]>=k])]
        elif fb and t.startswith('Now tell me'):
            y,s2,v2=trozo('n4',9); k=[z for z in v if z[0]=='Subscribe'][0][1]-.12
            piezas=[(x[:int((k-s)*SR)],s,[z for z in v if z[1]<k]),(y,s2,v2)]
        else: piezas=[(x,s,v)]
        for q,(x,s,v) in enumerate(piezas):
            g=0 if ant is None else .2 if q else .75 if esc!=ant[0] else .26 if per!=ant[1] else .5
            out=np.concatenate([out,np.zeros(int(g*SR),np.float32)]); t0=len(out)/SR; out=np.concatenate([out,x]); ant=(esc,per)
            T.append(dict(escena=int(esc),quien=per,ini=round(t0,3),fin=round(len(out)/SR,3),pista=p,palabras=[[w,round(max(t0,t0+a-s),3),round(t0+b-s,3)] for w,a,b in v]))
    out=np.tanh(out/.92)*.92 if abs(out).max()>.92 else out
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ar',str(SR),'-ac','1','-i','-','-b:a','160k',f'voz/{sal}.mp3'],input=out.astype(np.float32).tobytes())
    json.dump(T,open(f'voz/tiempos{"_fb" if fb else ""}.json','w')); return T,len(out)/SR
for sal,fb in [('voz',0),('voz_fb',1)]:
    T,d=arma(sal,fb); print(sal,f'{int(d//60)}:{d%60:04.1f}',len(T),'lineas'); 
    if not fb:
        for e in range(1,13): z=[t for t in T if t['escena']==e]; print(e,z[0]['ini'],z[-1]['fin'])
