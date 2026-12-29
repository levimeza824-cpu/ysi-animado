import numpy as np, scipy.io.wavfile as W
from scipy.signal import butter,sosfilt,fftconvolve
sr=48000;T=30.6;N=int(sr*T);t=np.arange(N)/sr;rng=np.random.default_rng(3)
C=[3.8,8.4,12.2,16.0,20.8,24.6]     # fin de cada plano
M=np.zeros((N,2)); F=np.zeros((N,2))
def hz(m):return 440*2**((m-69)/12)
def put(B,y,at,g,pan=0):
    a=int(at*sr);y=y[:max(0,N-a)]
    if y.ndim==1:y=np.c_[y*(1-pan*.5),y*(1+pan*.5)]
    B[a:a+len(y)]+=y*g
def cuerda(m,at,d,g,sube=False):
    n=int(d*sr);x=np.arange(n)/sr;s=0
    for k in range(7):
        f=hz(m)*2**(rng.uniform(-.09,.09)/12); ph=np.cumsum(f*(1+.0025*np.sin(2*np.pi*(4.6+k*.13)*x+k)))/sr
        s=s+((ph+rng.random())%1*2-1)
    s=sosfilt(butter(2,min(2400,hz(m)*5),fs=sr,output='sos'),s)/7
    e=np.clip(x/(d*.8 if sube else 1.1),0,1)**(2 if sube else 1)*np.clip((d-x)/(.25 if sube else 1.2),0,1)
    put(M,s*e,at,g,rng.uniform(-.7,.7))
def tambor(at,g,f=52):
    n=int(1.6*sr);x=np.arange(n)/sr
    y=np.sin(2*np.pi*(f*x+22*(1-np.exp(-x*28))/28*2))*np.exp(-x*4.2)+sosfilt(butter(2,900,fs=sr,output='sos'),rng.normal(0,1,n))*np.exp(-x*30)*.7
    put(M,y,at,g)
# re menor
for m in(26,38):cuerda(m,0,13,.30)
for m,a,d in((50,0,5),(53,3.4,5.5),(57,3.4,5.5),(46,8.2,4.6),(50,8.2,4.6),(53,8.2,4.6),(62,8.4,4),(45,12,4.6),(49,12,4.6),(52,12,4.6),(26,12,9),(38,12,9)):cuerda(m,a,d,.2)
for i,m in enumerate((50,53,57,62,65,69,74)):cuerda(m,16.0+i*.32,4.9-i*.32,.15,True)
for m in(26,38,50,57,62,65,69):cuerda(m,20.9,4.4,.21)
for m in(26,38,45,50,57):cuerda(m,24.7,5.8,.2)
for a in np.arange(.2,8.2,1.9):tambor(a,.55);tambor(a+.38,.3)
for a in np.arange(12.2,16,.95):tambor(a,.5)
a=16.0;p=.62
while a<20.5:tambor(a,.35+.35*(a-16)/4.5);a+=p;p=max(.2,p*.9)
for a in(20.8,24.65):tambor(a,1.1,40)
def fx(n,at,g,ini=0,d=None,fi=.02,fo=.3):
    r,y=W.read(n+'.wav');y=y.astype(float)/32768;y=y[int(ini*sr):];y=y[:int(d*sr)] if d else y
    y=y[:max(0,N-int(at*sr))].copy();y/=np.abs(y).max()+1e-9;a=int(fi*sr);b=int(fo*sr)
    y[:a]*=np.linspace(0,1,a)[:,None];y[-b:]*=np.linspace(1,0,b)[:,None];put(F,y,at,g)
fx('cadenas',0,.75,.45,2.4,.01);fx('cadenas',2.3,.7,4.4,2.6);fx('cadenas',5.2,.35,8,2.6)
fx('fuego',0,.22,0,16,.3,1);fx('risas',.4,.24,0,7.8,.8,.35);fx('risas',12.2,.5,2,2.3,.05,.25)
fx('grieta',14.5,.6,.63,2.2,.05,.3);fx('grieta',16,.8,.9,4.8,.02,.2);fx('gritos',18.2,.22,0,5.6,.8,1.2)
fx('derrumbe',20.6,1.0,.65,6.6,.02,2.4);fx('boom',20.8,.8,0,None);fx('boom',24.65,.8,0,None)
n=int(2.6*sr);ir=rng.normal(0,1,(n,2))*np.exp(-np.arange(n)/sr*2.4)[:,None];ir/=np.sqrt((ir**2).sum(0))
M=M*.8+.5*np.c_[fftconvolve(M[:,0],ir[:,0])[:N],fftconvolve(M[:,1],ir[:,1])[:N]]
mix=M/np.abs(M).max()*.62+F*.62
e=np.clip((T-t)/1.3,0,1);mix=np.tanh(mix*1.15)*e[:,None]
W.write('mix.wav',sr,(mix/np.abs(mix).max()*.93*32767).astype(np.int16))
