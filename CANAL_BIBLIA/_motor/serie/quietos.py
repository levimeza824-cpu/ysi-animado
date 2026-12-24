import subprocess,numpy as np,cv2,json,sys
from concurrent.futures import ThreadPoolExecutor as P
sys.path.insert(0,'.')
from plan import S
cv2.setNumThreads(1);T=json.load(open('times.json'));B={i:b-a+.34 for (i,a),(_,b) in zip(T,T[1:])};A=dict(map(tuple,T))
Y,X=np.mgrid[0:240:4,0:180:4];M=np.c_[X.ravel(),Y.ravel(),np.ones(X.size)]
def f(s):
    v=s[2][1] if isinstance(s[2],tuple) else f'vid/{s[0]}.mp4'
    x=np.frombuffer(subprocess.check_output(['ffmpeg','-v','error','-i',v,'-vf','scale=180:320','-pix_fmt','gray','-f','rawvideo','-']),np.uint8).reshape(-1,320,180)[:,50:290];L=len(x)/24
    x=x[:int(B[s[0]]*24)+1];o=[];t=[]
    for i in range(0,len(x)-4,2):
        g=cv2.DISOpticalFlow_create(1).calc(x[i],x[i+4],None);t.append(np.percentile(np.hypot(g[...,0],g[...,1]),90)*24)
        g=g[::4,::4].reshape(-1,2);k=np.ones(len(M),bool)
        for _ in range(3):
            c=np.linalg.lstsq(M[k],g[k],rcond=None)[0];r=np.hypot(*(g-M@c).T);k=r<=np.percentile(r,70)
        o.append(np.percentile(r,95)*24)
    o=np.convolve(o,np.ones(5)/5,'valid');t=np.convolve(t,np.ones(5)/5,'valid')
    q=(o<18);return s[0],v,round(A[s[0]],1),round(B[s[0]],2),round(L,2),round(q.sum()/12,1),round(float(o.min())),round(float(t.min())),round(q.argmax()/12,1)
for r in P(4).map(f,S):
    if r[5]>=.25 or r[4]<r[3]: print('plano %s %s empieza %s dura %s (clip %s) quieto %ss mín %s total %s desde %s'%r)
