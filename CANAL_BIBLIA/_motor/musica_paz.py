import numpy as np, wave, sys
sr=44100; T=float(sys.argv[1]) if len(sys.argv)>1 else 40
N=int(sr*T); L=np.zeros(N); R=np.zeros(N)
rng=np.random.default_rng(7)
def hz(m): return 440*2**((m-69)/12)
# F mayor: F - C/E - Dm - Bb - F/A - Gm - Bb - C  (4 s cada uno)
prog=[[41,53,57,60,65],[40,52,55,60,64],[38,50,53,57,62],[34,46,50,53,58],
      [33,45,53,57,60],[31,43,50,55,58],[34,46,53,58,62],[36,48,52,55,60]]
CH=4.0
t=np.arange(N)/sr
def add(sig,start,pan=0.5,g=1.0):
    a=max(0,int(start*sr)); b=min(N,a+len(sig))
    if b<=a: return
    L[a:b]+=sig[:b-a]*g*(1-pan); R[a:b]+=sig[:b-a]*g*pan
# colchón de cuerdas: senos desafinados, ataque lento
for i in range(int(T/CH)+1):
    st=i*CH; ch=prog[i%len(prog)]; d=CH+2.0; n=int(d*sr); tt=np.arange(n)/sr
    env=np.minimum(tt/1.5,1)*np.minimum((d-tt)/1.8,1).clip(0)
    for m in ch[1:]:
        f=hz(m); s=0
        for det in (-0.12,0,0.12):
            ff=f*2**(det/12/8)
            s+=np.sin(2*np.pi*ff*tt+rng.random()*6)+0.25*np.sin(4*np.pi*ff*tt)+0.08*np.sin(6*np.pi*ff*tt)
        add(s*env*0.022,st,pan=0.3+0.4*rng.random())
    # bajo suave
    f=hz(ch[0]); add(np.sin(2*np.pi*f*tt)*env*0.05,st)
# piano: arpegio lento (corcheas a 60 bpm = 1 nota/seg aprox), notas agudas
def piano(m,d=3.5):
    n=int(d*sr); tt=np.arange(n)/sr; f=hz(m)
    s=sum(np.sin(2*np.pi*f*k*tt*(1+0.0004*k*k))*np.exp(-tt*(1.6+0.9*k))/k**1.3 for k in range(1,7))
    return s*np.minimum(tt/0.004,1)
for i in range(int(T/CH)+1):
    ch=prog[i%len(prog)]; up=[m+12 for m in ch[2:]]+[ch[1]+24]
    pat=[up[0],up[1],up[2],up[3]] if i%2==0 else [up[3],up[2],up[1],up[2]]
    for j,m in enumerate(pat):
        add(piano(m),i*CH+j*1.0+rng.normal(0,0.01),pan=0.35+0.3*rng.random(),g=0.09*(0.85+0.3*rng.random()))
# reverb: ruido con caída exponencial
ir_n=int(2.8*sr); ti=np.arange(ir_n)/sr
def rev(x,seed):
    ir=np.random.default_rng(seed).normal(0,1,ir_n)*np.exp(-ti*2.3); ir[0]=0
    from scipy.signal import fftconvolve
    return fftconvolve(x,ir)[:N]*0.035
L2=0.75*L+rev(L,1); R2=0.75*R+rev(R,2)
# suavizar agudos
from scipy.signal import butter, sosfilt
sos=butter(2,5000,'low',fs=sr,output='sos'); L2=sosfilt(sos,L2); R2=sosfilt(sos,R2)
fade=np.ones(N); fi=int(2*sr); fade[:fi]=np.linspace(0,1,fi); fade[-int(3*sr):]=np.linspace(1,0,int(3*sr))
x=np.stack([L2*fade,R2*fade],1); x/=np.abs(x).max()*1.12
w=wave.open(sys.argv[2] if len(sys.argv)>2 else 'musica.wav','wb'); w.setnchannels(2); w.setsampwidth(2); w.setframerate(sr)
w.writeframes((x*32767).astype(np.int16).tobytes()); w.close()
