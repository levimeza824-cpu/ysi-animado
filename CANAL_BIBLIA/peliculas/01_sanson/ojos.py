"""Escena añadida (29 dic): le quitan la vista a Sansón, sin mostrar la herida. Entra en el cuadro C0 y vuelve en C1.
ojos.py -> sal/{yt}_34a.mp4, _ojos.mp4, _34b.mp4 (iguales en las dos versiones: ahí no hay botón)"""
import sys,subprocess,os,numpy as np
import monta as M
C0,C1=10878,10885          # 453,25 s y 453,54 s: el fundido de la lámpara al portón de Gaza
#      clip  ini   fin   desde hasta (segundos del clip)
P=[("x1",0,3.2,0,3.5),("x3",3.2,6.7,.0,3.2),("x2",6.7,10.35,.1,3.85),("x4",10.35,14.75,0,4.1),("x3",14.75,16.75,3.2,4.95),("x4",16.75,18.55,4.1,5.95),("x5",19.25,22.5,.1,3.8)]
NI=540;D=(NI-(C1-C0))/24;CT=C0/24;H2=.12
S=lambda t:t if t<CT else t+D     # segundo viejo -> segundo nuevo
def paso(a,b,t):q=float(np.clip((t-a)/(b-a),0,1));return q*q*(3-2*q)
LETR=(7.0,10.1,"Jueces 16:21","Le sacaron los ojos")
def letras():
    from PIL import Image,ImageDraw,ImageFilter
    im=Image.new("RGBA",(M.W,M.H));sh=im.copy()
    for s,sz,y in((LETR[3],46,M.H-138),(LETR[2],28,M.H-76)):
        f=M.fuente(sz);x=(M.W-f.getlength(s))/2;ImageDraw.Draw(sh).text((x,y),s,font=f,fill=(0,0,0,255),stroke_width=6,stroke_fill=(0,0,0,255));ImageDraw.Draw(im).text((x,y),s,font=f,fill=(252,238,208,255))
    o=sh.filter(ImageFilter.GaussianBlur(7));return np.asarray(Image.alpha_composite(Image.alpha_composite(o,o),im),np.float32)
def plano(q,t):
    k,a,b,c,d=q;f=M.clip(k);u=float(np.clip(c+(t-a)/(b-a)*(d-c),0,(len(f)-1.01)/24))*24;j=int(u);w=u-j
    return f[j].astype(np.float32) if w<.07 else f[j+1].astype(np.float32) if w>.93 else M.morph(f[j],f[j+1],w)
IP={p[0]:i for i,p in enumerate(M.PL)}
def crudo(n):
    t=n/24;z=None
    for q in P:
        if q[1]-H2<=t<q[2]+H2:
            if q[0]=="x5" and t<q[1]:continue
            if q[1]==16.75 and t>=q[2]:continue
            z=plano(q,t) if z is None else z*(1-paso(q[1]-H2,q[1]+H2,t))+plano(q,t)*paso(q[1]-H2,q[1]+H2,t)
    if z is None:z=np.zeros((M.H,M.W,3),np.float32)
    # el hierro llena todo de luz, y luego oscuridad
    a=paso(17.75,18.5,t)
    if 17.7<t<19.3:
        luz=np.array((255,226,170),np.float32)*(1-.75*paso(18.5,18.8,t))+np.array((-60,-110,-150),np.float32)*paso(18.5,18.95,t)
        z=z*(1-a)+np.clip(luz,0,255)*(1-paso(18.55,19.0,t))*a
    if 19.2<t<20:z=z*paso(19.2,19.9,t)
    if n<7:w=paso(0,7,n+.5);z=M.del_plano(IP["o8"],C0+n)*(1-w)+z*w
    if n>=NI-7:w=paso(NI-7,NI,n+.5);z=z*(1-w)+M.del_plano(IP["p01"],C1-(NI-n))*w
    return z
def cuadro(n):
    b=crudo(n);t=n/24;g=b@np.array((.299,.587,.114),np.float32);b=g[...,None]+(b-g[...,None])*.88;b=(b-118)*1.05+118;l=np.clip(g/255,0,1)[...,None];b=(b+np.array((5,1,-6))*l+np.array((-3,0,4))*(1-l)*.7)*M.VI
    r=np.random.default_rng(90000+n);y,x=r.integers(0,64,2);b=b+M.RU[n%3][y:y+M.H,x:x+M.W]*2.6*(.5+l*(1-l)*2)
    if LETR[0]<=t<LETR[1]:b=M.pon(b,LT,float(np.clip(min((t-LETR[0])/.4,(LETR[1]-t)/.4),0,1)))
    return np.clip(b,0,255).astype(np.uint8)
LT=letras()
def graba(v,g):
    p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{M.W}x{M.H}","-r","24","-i","-","-c:v","libx264","-crf","19","-preset","veryfast","-threads","1","-pix_fmt","yuv420p",v+".tmp.mp4"],stdin=subprocess.PIPE)
    for x in g:p.stdin.write(x.tobytes())
    p.stdin.close();p.wait();os.replace(v+".tmp.mp4",v)
if __name__=="__main__":
    A,B=M.rango(34);assert A<C0<C1<B
    q=sys.argv[1]
    if q=="a":graba("sal/yt_34a.mp4",(M.cuadro(n,"yt") for n in range(A,C0)))
    if q=="b":graba("sal/yt_34c.mp4",(M.cuadro(n,"yt") for n in range(C1,B)))
    if q[0]=="i":k=int(q[1]);graba(f"sal/yt_34b{k}.mp4",(cuadro(n) for n in range(k*NI//3,(k+1)*NI//3)))
