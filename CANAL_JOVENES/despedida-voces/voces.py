# Corta las frases, mueve las bocas y mezcla. python3 voces.py bocas | python3 voces.py mezcla <2026|avion> musica.wav salida.wav
import numpy as np,subprocess,sys,json,os
H=os.path.dirname(os.path.abspath(__file__));R=48000
# id:(pista, desde, hasta en la grabacion, segundo en la escena, segundo donde empieza la escena)
A=dict(dontgo=('nino',.52,1.64,.95,12.125),stay=('amiga',.02,1.68,2.4,12.125),cry6=('viejo',.1,1.08,4.1,12.125),want=('nino',2.38,4.48,5.42,12.125),withme=('nino',5.32,6.2,7.98,12.125),
 back=('nino',7.0,7.72,4.0,21.708),left=('amigo',.0,1.28,.8,27.292),cry9=('amigo',1.72,2.56,.56,31.542),lives=('amigo',3.08,4.32,1.62,31.542),thanks=('nino',8.84,9.6,2.98,31.542),
 f1=('narr',0,0,2.85,33.108),f0=('nino2',0,0,4.36,33.108),f2=('amiga',3.32,4.44,5.3,33.108),f5=('amigo',5.94,6.8,6.24,33.108),f6=('narr',0,0,7.02,33.108),asked=('nuevo',4.76,7.7,.62,41.375))
B=dict(bye6=('viejo',1.56,3.4,1.93,9.4),dontgo2=('nino',9.86,10.8,1.52,14),cry62=('viejo',3.76,4.8,.45,18.2),bad=('viejo',5.12,6.8,1.75,18.2),far=('viejo',7.12,8.68,4.45,18.2),
 enough=('nuevo',.34,1.94,2.63,25.6),care=('viejo',9.02,10.1,3.24,30.8),bye=('nino',11.28,12.84,.75,42.4),turn=('nuevo',2.32,4.46,.55,58.8))
N=json.load(open(H+'/cortes.json'));[D.__setitem__(k,(D[k][0],*N[k],*D[k][3:])) for D in (A,B) for k in D if k in N]
P={}
def pista(f):
    if f not in P:P[f]=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'{H}/{f}.mp3','-f','f32le','-ac','1','-ar',str(R),'-'],capture_output=True,check=True).stdout,np.float32).astype(float)
    return P[f]
def corta(v):
    f,a,b,*_=v;s=pista(f)[int(a*R):int(b*R)].copy();q=int(.02*R);z=int(.06*R);s[:q]*=np.linspace(0,1,q);s[-z:]*=np.linspace(1,0,z)
    h=960;e=np.array([np.sqrt((s[i:i+h]**2).mean()) for i in range(0,len(s)-h,h)]);r=np.sqrt((e[e>e.max()*.25]**2).mean());s*=.13/r
    return np.tanh(s*1.4)/1.4
def boca(s):
    h=R//24;e=np.array([np.sqrt((s[i:i+h]**2).mean()) for i in range(0,len(s),h)]);e=np.clip((e/np.percentile(e,90)-.08),0,1.1)**.8*.85
    e=np.convolve(np.pad(e,1),[.15,.7,.15],'valid');e[0]*=.5;e[-1]=0;return [round(float(x),2) for x in e]
if sys.argv[1]=='bocas':
    for D,c in ((A,'adios-2026'),(B,'adios-avion')):open(f'{H}/../{c}/voces.js','w').write('// hecho por despedida-voces/voces.py: [segundo de la escena, abertura de la boca por cuadro]\nexport const BOCA='+json.dumps({k:[v[3],boca(corta(v))] for k,v in D.items()},separators=(',',':'))+';\n')
else:
    D=A if sys.argv[2]=='2026' else B;m=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',sys.argv[3],'-f','f32le','-ac','2','-ar',str(R),'-'],capture_output=True,check=True).stdout,np.float32).reshape(-1,2).astype(float)
    n=len(m);v=np.zeros(n);g=np.zeros(n)
    for k,x in D.items():
        s=corta(x);j=int((x[3]+x[4])*R);s=s[:n-j];v[j:j+len(s)]+=s;g[max(0,j-int(.12*R)):j+len(s)+int(.2*R)]=1
    q=int(.18*R);c=np.cumsum(np.pad(g,(q//2+1,q-q//2)));g=(c[q:]-c[:-q])[:n]/q
    # un poquito de aire (eco corto) para que la voz viva en la escena
    w=v.copy()
    for d,a in ((.031,.10),(.053,.07),(.089,.05)):k=int(d*R);w[k:]+=v[:-k]*a
    mix=m*(1-.62*g)[:,None]+w[:,None]*1.35
    subprocess.run(['ffmpeg','-v','error','-y','-f','f32le','-ac','2','-ar',str(R),'-i','-','-af','alimiter=limit=.8:level=0,loudnorm=I=-15:TP=-1.5:LRA=14','-ar',str(R),sys.argv[4]],input=mix.astype(np.float32).tobytes(),check=True)
