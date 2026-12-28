"""lagrimas.py: refuerza las lágrimas de la toma 3 (caminos húmedos y gotas que ruedan, pegados a la cara). vid/3.mp4 -> tmp/3l.mp4"""
import cv2,numpy as np,subprocess
from scipy.interpolate import splprep,splev
c=cv2.VideoCapture("vid/3.mp4"); F=[]
while 1:
    ok,f=c.read()
    if not ok: break
    F.append(f)
REF=40; g=[cv2.cvtColor(f,cv2.COLOR_BGR2GRAY) for f in F]; M=np.zeros_like(g[0]); cv2.fillPoly(M,[np.array([(215,400),(340,380),(400,390),(500,390),(505,500),(430,515),(330,515),(225,530)])],255)
P0=cv2.goodFeaturesToTrack(g[REF],300,.004,5,mask=M); T={REF:np.eye(3)[:2]}
for d in(1,-1):
    p=P0.copy(); ok=np.ones(len(p),bool); i=REF
    while 0<=i+d<len(F):
        q,s,_=cv2.calcOpticalFlowPyrLK(g[i],g[i+d],p,None,winSize=(25,25),maxLevel=3); ok&=s[:,0]>0; i+=d
        T[i],_=cv2.estimateAffinePartial2D(P0[ok],q[ok],ransacReprojThreshold=4); p=q
    print("puntos vivos",ok.sum())
K=np.array([T[i] for i in range(len(F))]); 
for a in range(2):
    for b in range(3): K[:,a,b]=cv2.GaussianBlur(K[:,a,b].astype(np.float32).reshape(-1,1),(1,5),0).ravel()
C=[([(269,430),(267,445),(263,470),(262,497),(257,530),(254,565)],.2,2.3),([(449,405),(455,420),(462,447),(470,480),(480,515),(488,550)],.9,2.6)]
Q=4; X0,Y0,WW,HH=190,370,340,230; yy,xx=np.mgrid[0:HH*Q,0:WW*Q].astype(np.float32); R=np.random.default_rng(4)
def cam(pts):
    tk,_=splprep(np.array(pts,float).T,s=0); u=np.linspace(0,1,240); x,y=splev(u,tk); n=np.convolve(R.normal(size=280),np.ones(41)/41,"valid")*9; return np.c_[x+n,y]
CA=[cam(p) for p,_,_ in C]
def br():
    n=np.convolve(R.normal(size=280),np.hanning(23),"same")[20:260]; n=(n-n.min())/(n.max()-n.min()); return np.clip((n-.3)*1.7,.12,1)
BR=[br(),br()]
def capa(t):
    luz=np.zeros((HH*Q,WW*Q),np.float32); som=luz.copy()
    for j0,((pts,t0,dur),ca) in enumerate(zip(C,CA)):
        for j,(r0,dd) in enumerate(((t0,dur),(t0+2.,2.2))):
            k=np.clip((t-r0)/dd,0,1); 
            if k<=0: continue
            k=k*k*(3-2*k)*.35+k*.65; n=int(k*239); z=((ca[:n+1]-(X0,Y0))*Q*16).astype(np.int32).reshape(-1,1,2)
            if j==0:
                l=np.zeros_like(luz); m=np.zeros_like(luz)
                for q in range(0,n,4):
                    e=float(BR[j0][q])*min(1,q/25); cv2.line(l,z[q,0],z[min(q+5,n),0],e,int((1.1+1.3*BR[j0][-q-1])*Q),cv2.LINE_AA,4); cv2.line(m,z[q,0]+np.array([int(1.6*Q*16),0],np.int32),z[min(q+5,n),0]+np.array([int(1.6*Q*16),0],np.int32),min(1,q/25)*1.,int(3.4*Q),cv2.LINE_AA,4)
                luz=np.maximum(luz,l*.62); som=np.maximum(som,cv2.GaussianBlur(m,(0,0),3)*.36)
            if k<.97:
                x,y=(ca[n]-(X0,Y0))*Q; r=3.6*Q; e=((xx-x)/r)**2+((yy-y)/(r*1.55))**2; som=np.maximum(som,np.clip(1.25-e,0,1)*.45)
                luz=np.maximum(luz,np.exp(-(((xx-x+r*.3)/(r*.38))**2+((yy-y+r*.5)/(r*.6))**2))*1.); luz=np.maximum(luz,np.exp(-(((xx-x-r*.25)/(r*.5))**2+((yy-y-r*.95)/(r*.25))**2))*.6)
    f=lambda a:cv2.resize(cv2.GaussianBlur(a,(0,0),1.6),(WW,HH),interpolation=cv2.INTER_AREA)
    return f(luz),f(som)
p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s","720x1280","-r","24","-i","-","-c:v","libx264","-crf","12","-preset","veryfast","-pix_fmt","yuv420p","tmp/3l.mp4"],stdin=subprocess.PIPE)
for i,f in enumerate(F):
    l,s=capa(i/24); A=K[i]@np.array([[1,0,X0],[0,1,Y0],[0,0,1.]]); w=lambda a:cv2.warpAffine(a,A,(720,1280),flags=1)[...,None]
    l,s=w(l),w(s); x=f.astype(np.float32); x=x*(1-.42*s); x=x+(np.array([225,235,245],np.float32)-x)*l*.72; p.stdin.write(np.clip(x,0,255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
