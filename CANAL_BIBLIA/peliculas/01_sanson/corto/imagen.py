"""Imagen del short vertical 1080x1920. imagen.py parte k de red -> corto/trozos/<red>_<k>.mp4 | imagen.py ver red n1 n2 …"""
import sys,os;sys.path.insert(0,"corto")
import cine as C,numpy as np,cv2,json,subprocess
from cine import M,X,J
from tramos import *
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from functools import lru_cache
import boton as B
import rotulos as R
W,H=1080,1920
M.RU=[r*0 for r in M.RU];_vi=M.VI;M.VI=np.ones_like(_vi)
def centra(z,k,u):
    """pone en el centro la parte del cuadro que interesa"""
    a,b=CX.get(k,(.5,.5));u=min(max(u,0),1);u=u*u*(3-2*u);c=(a+(b-a)*u)*1280;x=c-202.5-6;x=min(max(x,0),1280-417.);o=np.zeros_like(z)
    o[:,431:849]=cv2.warpAffine(z,np.float32([[1,0,-x],[0,1,0]]),(418,720),flags=cv2.INTER_LINEAR);return o
_dp=M.del_plano;_pl=J.plano
def dp(i,n):
    k,a,b=M.PL[i][:3];return centra(_dp(i,n),k,(n/24-a)/min(b-a,4))
def pl(q,t):return centra(_pl(q,t),q[0],(t-q[1])/min(q[2]-q[1],4))
M.del_plano=dp;J.plano=pl
def color(b):
    g=b@np.array((.299,.587,.114),np.float32);b=g[...,None]+(b-g[...,None])*.88;b=(b-118)*1.05+118;l=np.clip(g/255,0,1)[...,None];return np.clip(b+np.array((5,1,-6))*l+np.array((-3,0,4))*(1-l)*.7,0,255)
def fijo(n):
    k,m=C.donde(n);return None if k else [i for i,p in enumerate(M.PL) if p[1]<=m/24][-1]
def peli(n,i=None,ref=None):
    """cuadro n de la película; con i, solo ese plano (sin el fundido con el vecino)"""
    if i is not None:
        k,m=C.donde(ref);return color(dp(i,m+n-ref))
    return C.cuadro(n).astype(np.float32)
def base(n):
    j=[q for q,u in enumerate(U) if u[0]<=n][-1];a,b=U[j][:2]
    def de(q,n):
        a,b,f,_=U[q]
        if type(f) is str:
            c=M.clip(f);u=min(max((n-a)/(b-a)*(len(c)-2),0),len(c)-1.01);j=int(u);w=u-j;return color(centra(c[j].astype(np.float32) if w<.07 else M.morph(c[j],c[j+1],w),f,(n-a)/96))
        p=f+n-a
        if n-a<9:
            i=fijo(f+9);
            if i is not None:return peli(p,i,f+9)
        if b-n<9:
            i=fijo(f+b-a-9)
            if i is not None:return peli(p,i,f+b-a-9)
        return peli(p)
    z=de(j,n);D=6
    if n-a<D and j:w=(n-a+.5)/D;w=w*w*(3-2*w);z=z*w+de(j-1,n)*(1-w)
    return z
VY=np.linspace(0,1,H,dtype=np.float32)[:,None,None];VX=np.linspace(0,1,W,dtype=np.float32)[None,:,None]
VI=(1-.22*np.clip((np.abs(VX-.5)*2)**3,0,1))*(1-.42*np.clip((.22-VY)/.22,0,1)-.5*np.clip((VY-.62)/.38,0,1))
GR=[cv2.GaussianBlur(np.random.default_rng(q).normal(0,1,(H+64,W+64)).astype(np.float32),(0,0),.8)[...,None]*5 for q in range(3)]
def pon(b,c,a=1):
    al=c[...,3:].astype(np.float32)/255*a;ys=np.where(al.max((1,2))>0)[0]
    if len(ys):s=slice(ys[0],ys[-1]+1);b[s]=b[s]*(1-al[s])+c[s,:,:3]*al[s]
    return b
def cuadro(n,red):
    z=base(n)[:,437:843];z=cv2.resize(z.astype(np.float32),(W,H),interpolation=cv2.INTER_LANCZOS4);z=z+(z-cv2.GaussianBlur(z,(0,0),2.2))*.45;z=np.clip(z,0,255)*VI
    r=np.random.default_rng(n);y,x=r.integers(0,64,2);z=z+GR[n%3][y:y+H,x:x+W]*.55
    t=n/FPS;q=R.rotulo(t,red)
    for c,a in q:z=pon(z,c,a)
    for t0 in R.BOT[red]:
        if t0<=t<t0+B.DUR:z=pon(z,np.asarray(B.capa(t-t0,"youtube" if red=="yt" else "facebook")))
    return np.clip(z,0,255).astype(np.uint8)
if __name__=="__main__":
    if sys.argv[1]=="ver":
        for n in sys.argv[3:]:Image.fromarray(cuadro(int(float(n)*24),sys.argv[2])).resize((360,640)).save(f"corto/hojas/v_{sys.argv[2]}_{n}.jpg",quality=85)
    if sys.argv[1]=="parte":
        k,d,red=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4];os.makedirs("corto/trozos",exist_ok=True);v=f"corto/trozos/{red}_{k:02d}.mp4"
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s","1080x1920","-r","24","-i","-","-c:v","libx264","-crf","21","-maxrate","6M","-bufsize","12M","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",v+".tmp.mp4"],stdin=subprocess.PIPE)
        for n in range(k*N//d,(k+1)*N//d):p.stdin.write(cuadro(n,red).tobytes())
        p.stdin.close();p.wait();os.replace(v+".tmp.mp4",v)
