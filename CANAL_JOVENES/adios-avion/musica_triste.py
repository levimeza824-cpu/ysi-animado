# Lamento propio en re menor (violin + cuerdas + piano suave), hecho con codigo. python3 musica_triste.py salida.wav
import sys,numpy as np;sys.path.insert(0,'../../_kit/motor_sonido')
import instruments as I,dsp
R=48000;n=int(58*R);seco=np.zeros((2,n));eco=np.zeros((2,n));rg=np.random.default_rng(12);m=I.m2f
def pon(b,x,at,g,p=0):
    x=np.asarray(x);x=np.stack([x*(1-max(0,p)),x*(1+min(0,p))]) if x.ndim==1 else x;j=int(at*R);x=x[:,:max(0,n-j)];b[:,j:j+x.shape[1]]+=x*g
def arco(notas,t0,vol,octava=0,seed=0):      # linea ligada: portamento, vibrato que crece y arco que respira
    r=np.random.default_rng(seed);D=sum(d for _,d in notas);N=int((D+1.2)*R);x=np.arange(N)/R;f=np.zeros(N);am=np.zeros(N);vb=np.zeros(N);a=0
    for k,d in notas:
        i,j=int(a*R),int((a+d)*R);u=np.arange(j-i)/R;f[i:j]=k+12*octava;vb[i:j]=np.clip((u-.25)/.7,0,1);am[i:j]=.72+.28*np.sin(np.pi*np.clip(u/d,0,1))**.8;am[i:i+int(.05*R)]*=np.linspace(.72,1,int(.05*R));a+=d
    j=int(a*R);f[j:]=f[j-1];am[j:]=am[j-1]*np.exp(-(x[j:]-a)*4.5);vb[j:]=1
    k=int(.075*R);K=np.hanning(k);K/=K.sum();f=np.convolve(np.r_[np.full(k,f[0]),f,np.full(k,f[-1])],K,'same')[k:-k];am=np.convolve(am,K,'same')*np.clip(x/.35,0,1);y=np.zeros((2,N))
    for q in range(4):
        ce=[-6,5,-2,8][q]+4*np.sin(2*np.pi*r.uniform(.15,.35)*x+q);vi=vb*(22+4*q)*np.sin(2*np.pi*(5.2+.17*q)*x+q*1.3);ph=2*np.pi*np.cumsum(440*2**((f-69)/12+(ce+vi)/1200))/R;s=np.zeros(N);f0=440*2**((f.mean()-69)/12)
        for h in range(1,17):
            if h*f0>9000:break
            hz=h*f0;s+=np.sin(h*ph+r.uniform(0,6))*h**-1.05*(1/(1+(hz/2600)**2))*(1+.9*np.exp(-((hz-480)/170)**2)+.7*np.exp(-((hz-1050)/300)**2))
        s+=dsp.bp(r.normal(size=N),1500,5000)*.035;p=[-.5,.5,-.2,.25][q];y[0]+=s*(1-p)*.5;y[1]+=s*(1+p)*.5
    y*=am;pon(seco,y,t0,vol*.55);pon(eco,y,t0,vol*.7)
def piano(k,at,v):                            # piano de fieltro
    x=np.arange(int(3.6*R))/R;f=m(k);y=sum(np.sin(2*np.pi*f*h*np.sqrt(1+3e-4*h*h)*x)*[1,.42,.2,.1,.05,.03][h-1]*np.exp(-x*(.9+.55*h)*(f/260)**.35) for h in range(1,7))
    y*=(1-np.exp(-x*160));y+=dsp.lp(rg.normal(size=len(x)),500)*np.exp(-x*70)*.05;y[-4800:]*=np.linspace(1,0,4800);p=np.clip((k-60)/40,-.35,.35);pon(seco,y,at,v*.7,p);pon(eco,y,at,v*.5,p)
AC=[(38,57,62,65),(34,58,62,65),(41,57,60,65),(36,55,60,64),(43,55,58,62),(38,57,62,65),(34,58,62,65),(33,57,61,64),(38,57,62,65),(34,58,62,65),(43,55,58,62),(33,57,61,64),(38,57,62,65)]
Q=4.05
for i,c in enumerate(AC):
    at=.1+i*Q;fu=[.5,.55,.65,.6,.7,.7,.8,.75,1,.95,.8,.75,.5][i]
    pon(eco,I.pad([m(x) for x in c],Q-.1,.5,rg,.9,1.3,800,6),at,.032*fu);pon(seco,I.pad([m(x) for x in c],Q-.1,.5,rg,.9,1.3,700,6),at,.022*fu)
    for j,(k,o) in enumerate([(c[0]+12,0),(c[2],1),(c[3],2),(c[1]+12,3)] if i<12 else [(c[0]+12,0)]):piano(k,at+o*Q/4+rg.uniform(0,.012),(.2 if j==0 else .13)*(.7+.4*fu))
me=[(69,2.5),(72,.75),(70,.75), (70,1),(69,1),(65,2), (72,2.5),(74,.75),(72,.75), (67,3),(64,1), (70,2),(74,1),(72,1), (69,2.5),(65,1.5), (65,1),(67,1),(69,1),(74,1), (73,3),(69,1), (77,2.5),(76,.75),(74,.75), (74,2),(70,1),(72,1), (70,2.5),(67,1.5), (69,2),(73,2), (74,3.4)]
me=[(k,d*Q/4) for k,d in me];arco(me[6:],.1+2*Q,.105,0,3)                                   # violin entra con el dialogo
arco([(k,d) for k,d in me[:6]],.1,.1,-1,5)                                                   # primero el violonchelo
arco([(62,Q),(62,Q),(60,Q),(64,Q)],.1+4*Q+0*Q,.0001,0,6)
arco([(53,Q*.5),(55,Q*.5),(53,Q),(58,Q*.5),(55,Q*.5),(55,Q*.5),(57,Q*.5)],.1+8*Q,.07,0,8)    # segunda voz grave en el momento de la bufanda
ir=dsp.make_ir(3.4,7,pre=.025);y=seco+.62*dsp.convolve_st(eco,ir)[:,:n]/max(1,np.abs(ir).sum()**0)
y/=np.abs(y).max();y*=.8;dsp.write_wav(sys.argv[1],y);print('rms',np.sqrt((y**2).mean()))
