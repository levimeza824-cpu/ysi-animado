# Musica y efectos 100 % propios (sintesis). python3 sonido.py salida.wav
import numpy as np,sys
from scipy.signal import butter,sosfilt,fftconvolve
SR=48000;D=38.0;N=int(SR*D);R=np.random.default_rng(7);B=.5
L=lambda:np.zeros((N,2))
bp=lambda x,a,b:sosfilt(butter(2,[a,b],'band',fs=SR,output='sos'),x);lp=lambda x,f:sosfilt(butter(2,f,'low',fs=SR,output='sos'),x);hp=lambda x,f:sosfilt(butter(2,f,'high',fs=SR,output='sos'),x)
def pon(m,t,x,g=1,p=0):
    i=int(t*SR);
    if i>=N:return
    if i<0:x=x[-i:];i=0
    x=x[:N-i];m[i:i+len(x),0]+=x*g*np.sqrt((1-p)/2)*1.414;m[i:i+len(x),1]+=x*g*np.sqrt((1+p)/2)*1.414
T=lambda d:np.arange(int(d*SR))/SR
f=lambda n:440*2**((n-69)/12)
def cencerro(n,d=.42):
    t=T(d);q=f(n);x=np.sign(np.sin(2*np.pi*q*t))+.8*np.sign(np.sin(2*np.pi*q*1.4983*t))+.3*np.sign(np.sin(2*np.pi*q*2.01*t));x=bp(x,q*.8,min(q*6,9000));return np.tanh(x*1.6)*(np.exp(-t*7.5)*.75+np.exp(-t*45)*.6)
def kick(d=.5):
    t=T(d);return np.tanh(2.2*np.sin(2*np.pi*(46*t+(150/32)*(1-np.exp(-t*32))))*np.exp(-t*6.5))+.25*R.standard_normal(len(t))*np.exp(-t*300)
def bajo(n,d=.9,desl=0):
    t=T(d);q=f(n);fr=q*2**(desl/12*np.clip(t/d,0,1));ph=2*np.pi*np.cumsum(fr)/SR;x=np.tanh(3.4*np.sin(ph)+.5*np.sin(2*ph));return lp(x,900)*np.minimum(1,t*200)*np.minimum(1,(d-t)*30)*np.exp(-t*.9)
def palma():
    t=T(.35);x=bp(R.standard_normal(len(t)),900,5200);e=sum(np.exp(-np.maximum(0,t-k)*(26 if k>.02 else 90))*(t>=k) for k in(0,.011,.024));return x*e*.8+np.sin(2*np.pi*190*t)*np.exp(-t*28)*.5
def plato(d=.06):t=T(d);return hp(R.standard_normal(len(t)),7500)*np.exp(-t*(70 if d<.1 else 14))
def pad(ns,d,br=900):
    t=T(d);x=0
    for n in ns:
        for c in(-.09,.0,.08):q=f(n+c);x=x+2*((q*t+R.random())%1)-1
    x=lp(x/len(ns)/3,br);return x*np.minimum(1,t/.5)*np.minimum(1,(d-t)/.4)
def caja(n,d=1.9):t=T(d);q=f(n);return (np.sin(2*np.pi*q*t)+.35*np.sin(2*np.pi*q*3.01*t)*np.exp(-t*6)+.15*np.sin(2*np.pi*q*5.4*t)*np.exp(-t*14))*np.exp(-t*2.3)*np.minimum(1,t*600)
def soplo(d,a,b,pico=.6):
    t=T(d);x=R.standard_normal(len(t));u=t/d;w=np.where(u<pico,(u/pico)**2,((1-u)/(1-pico))**1.6);y=np.zeros(len(t));K=24;s=len(t)//K+1
    for k in range(K):
        c=a+(b-a)*k/K;z=bp(x[max(0,k*s-2000):(k+1)*s],c*.6,min(c*1.7,20000));z=z[-len(x[k*s:(k+1)*s]):];y[k*s:k*s+len(z)]=z
    return y*w
# ---- Mi menor, 120 (medio tiempo 60). melodia propia
mus=L();cen=L();bat=L();baj=L();fx=L()
M=[(0,76),(1,79),(1.5,78),(2,76),(3,71),(3.5,74),(4,76),(5,83),(5.5,81),(6,79),(6.5,78),(7,74)]           # corcheas de 8 tiempos (4 s)
M2=[(0,76),(.75,76),(1.5,79),(2,78),(3,74),(3.5,71),(4,72),(4.75,72),(5.5,76),(6,74),(7,71),(7.5,74)]
BA=[(0,40,1.4,0),(1.5,40,.45,0),(3,43,.9,0),(4,36,1.4,0),(5.5,36,.45,0),(6,38,1,0),(7,38,.9,-3)]
def grupo(t0,mel,vol=1,comp=8,lleno=True):
    for b,n in mel:
        if b<comp:
            t=t0+b*B;pon(cen,t,cencerro(n),.30*vol,.25*np.sin(b*2));
            if lleno:pon(cen,t,cencerro(n+12,.3),.09*vol,-.4)
    for b,n,d,s in BA:
        if b<comp:pon(baj,t0+b*B,bajo(n-0,d*B,s),.55*vol)
    for b in(0,1.5,3,4,5.5,6.5):
        if b<comp:pon(bat,t0+b*B,kick(),.85*vol)
    for b in(2,6):
        if b<comp:pon(bat,t0+b*B,palma(),.62*vol)
    for k in range(int(comp*4)):
        b=k/4
        if k%2==0 or (lleno and k%16 in(13,15)):pon(bat,t0+b*B,plato(),(.17 if k%4==0 else .11)*vol,.3*(-1)**k)
    pon(bat,t0,plato(.6),.16*vol,.2)
grupo(0,M,.85);grupo(4,M2);grupo(8,M,1.0,8);grupo(12,[(0,71),(1,71),(1.5,70),(2,71)],1,3.5)
# el gigante (14-20): solo graves y tension
for k,t in enumerate([14.0,14.6,15.2,15.8,16.4]):pon(baj,t,bajo(28,.6),.6)
pon(mus,14,pad([40,46,52],5.4,700),.55);pon(mus,14,pad([64,70,75],5.4,1600),.16)
for k in range(9):pon(bat,16.8+k*.25*(1-.0*k),kick(.25),.25+.05*k)
# oscuridad (20-24): caja de musica
for t,n in[(20.1,76),(20.6,79),(21.1,78),(21.6,71),(22.1,72),(22.6,76),(23.1,74),(23.5,78)]:pon(mus,t,caja(n),.24,.2*np.sin(t*5))
pon(mus,20,pad([40,52,59,64],4.2,600),.34)
x=soplo(1.6,300,7000,.97);pon(mus,22.4,x,.55)
# estallido (24) y final en mayor-menor con todo
pon(bat,24,kick(1.2),1.2);grupo(24,M,1.1);grupo(28,M2,1.1);grupo(32,M,1.1);grupo(36,[(0,76),(1,79),(1.5,78),(2,76),(3,71),(3.5,74)],1.1,4)
for t,c in[(24,[52,59,64,67]),(26,[48,55,64,67]),(28,[55,59,62,67]),(30,[50,57,62,66]),(32,[52,59,64,67]),(34,[48,55,64,67]),(36,[50,57,62,66])]:pon(mus,t,pad(c,2.15,2400),.42);pon(mus,t,pad([c[-1]+12],2.15,3200),.12)
for t,c in[(0,[40,52,55]),(4,[40,52,55]),(8,[36,48,55]),(12,[38,50,54])]:pon(mus,t,pad(c,4.2 if t<12 else 2.1,900),.3)
# ---- efectos
def paso(g=1):t=T(.12);return (lp(R.standard_normal(len(t)),700)*np.exp(-t*45)*1.4+np.sin(2*np.pi*75*t)*np.exp(-t*40))*g
def tierra(d=1.6,q=34):t=T(d);return np.tanh(2*np.sin(2*np.pi*(q*t+3*(1-np.exp(-t*14))))*np.exp(-t*3))+lp(R.standard_normal(len(t)),260)*np.exp(-t*4)*1.6
for a,b in((0,9.85),(34,38)):
    t=a;k=0
    while t<b:pon(fx,t,paso(),.22,.2*(-1)**k);t+=np.pi/9.5;k+=1
for a,b,g in((0,10.6,.10),(34,38,.05)):
    for k in range(int((b-a)*24)):pon(fx,a+k/24+R.random()*.03,paso(),g*(.5+R.random()),R.uniform(-.8,.8))
pon(fx,9.75,soplo(1.3,500,1800,.5),.5);pon(fx,11.1,paso(3),.3);pon(fx,11.1,tierra(.7,60),.25)
for t in(10.6,11.0,11.5,12.0,12.6,13.0):pon(fx,t,soplo(.8,1400,300,.2),.16,R.uniform(-.6,.6))
for t in(14.05,14.65,15.25,15.85,16.45):pon(fx,t,tierra(),.62)
t=T(2.4);g=np.tanh(3*np.sin(2*np.pi*np.cumsum(52+18*np.sin(2*np.pi*.4*t)+9*np.sin(2*np.pi*23*t))/SR))*np.sin(np.pi*t/2.4)**.7;pon(fx,16.3,lp(g+.5*R.standard_normal(len(t)),620),.34)
pon(fx,17.0,soplo(2.4,350,1500,.7),.95);pon(fx,19.1,soplo(.5,3000,300,.15),.5);pon(fx,19.15,tierra(1.4,30),.5)
for a,b,g in((20.6,24,.10),(26,38,.045)):
    for _ in range(int((b-a)*16)):
        z=T(.012);pon(fx,R.uniform(a,b),hp(R.standard_normal(len(z)),2500)*np.exp(-z*500),g*R.uniform(.5,3),R.uniform(-.5,.5))
pon(fx,24,tierra(2.2,38),.8);pon(fx,24,soplo(1.8,5000,400,.05),.7);pon(fx,24.5,soplo(1.9,900,2600,.5),.3)
for t0,ns in((30.45,[76,79,83,88]),(31.5,[79,83,86,91]),(32.1,[83,88,91,95])):
    for k,n in enumerate(ns):pon(fx,t0+k*.07,caja(n+12,1.2),.13,-.4+.25*k)
# ---- mezcla
ir=R.standard_normal((int(1.9*SR),2))*np.exp(-np.arange(int(1.9*SR))/SR*3.6)[:,None];ir=np.stack([hp(lp(ir[:,c],5200),250) for c in(0,1)],1);ir/=np.sqrt((ir**2).sum(0))
rev=lambda m,g:np.stack([fftconvolve(m[:,c],ir[:,c])[:N] for c in(0,1)],1)*g
env=np.ones(N)
ki=[t0+b*B for t0,cc in((0,8),(4,8),(8,8),(12,3.5),(24,8),(28,8),(32,8),(36,4)) for b in(0,1.5,3,4,5.5,6.5) if b<cc]
for t in ki:
    i=int(t*SR);n=int(.28*SR);w=.35+.65*(np.arange(n)/n)**.8;j=min(N,i+n);env[i:j]=np.minimum(env[i:j],w[:j-i])
mu=(mus+rev(mus,.35)+cen+rev(cen,.42))*env[:,None]+baj*(.45+.55*env)[:,None]+bat+rev(bat,.07)
y=np.tanh((mu*.8+fx*.8+rev(fx,.16))*1.15);y=y/np.abs(y).max()*.9
n=int(.012*SR);y[:n]*=np.linspace(0,1,n)[:,None];y[-n:]*=np.linspace(1,0,n)[:,None]
from scipy.io import wavfile;wavfile.write(sys.argv[1],SR,(y*32767).astype('i2'))
