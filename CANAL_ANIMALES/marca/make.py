"""Logo y portada de Zoom Salvaje (ojo de reptil muy de cerca). python3 marca/make.py  (0 creditos)"""
import numpy as np
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter as G, map_coordinates
from PIL import Image,ImageDraw,ImageFont,ImageFilter
F="../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf"
mix=lambda a,b,t:a*(1-t)+b*t
st=lambda a,b,x:(lambda t:t*t*(3-2*t))(np.clip((x-a)/(b-a),0,1))
def ojo(W,H,cx,cy,R,seed=4):
    """R = radio del ojo (iris). Devuelve RGB float 0-1"""
    r=np.random.default_rng(seed); Y,X=np.mgrid[0:H,0:W].astype(np.float32); dx,dy=(X-cx)/R,(Y-cy)/R; d=np.hypot(dx,dy); a=np.arctan2(dy,dx)
    P=[];q=1.27;k=0      # escamas en anillos que crecen hacia afuera
    far=np.hypot(max(cx,W-cx),max(cy,H-cy))/R+.6
    while q<far:
        s=min(.115+.085*(q-1.27),.34); n=int(2*np.pi*q/s); o=r.random()*6.28
        for i in range(n):
            t=o+6.283*(i+r.uniform(-.16,.16))/n; z=q+r.uniform(-.14,.14)*s; P.append((z*np.cos(t),z*np.sin(t),s))
        q+=s*.9;k+=1
    P=np.array(P);T=cKDTree(P[:,:2]);D,I=T.query(np.stack([dx.ravel(),dy.ravel()],1),k=2,workers=4)
    D=D.reshape(H,W,2);I0=I[:,0].reshape(H,W);S=P[I0,2]
    edge=np.clip((D[...,1]-D[...,0])/S*1.5,0,1); h=np.sqrt(1-(1-edge)**2)*S
    h=G(h,R*.008); gy,gx=np.gradient(h*R); nz=1/np.sqrt(1+gx**2*2.2+gy**2*2.2); nx,ny=-gx*1.48*nz,-gy*1.48*nz
    L=np.array([-.5,-.62,.6]);L/=np.linalg.norm(L); dif=np.clip(nx*L[0]+ny*L[1]+nz*L[2],0,1); sp=np.clip(nx*L[0]*.8+ny*L[1]*.8+nz*.86,0,1)**34
    v=r.random(len(P)); pa=np.arctan2(P[:,1],P[:,0]); pr=np.hypot(P[:,0],P[:,1]); stripe=.5+.5*np.sin(pa*7+pr*1.1)
    g1,g2,tq,yl=(np.array(c)/255 for c in ((22,120,58),(96,190,52),(18,158,150),(238,208,62)))
    col=mix(g1,g2,(v*.6+stripe*.4)[:,None]); col=mix(col,tq,(st(.72,.98,stripe)*.85)[:,None]); col=mix(col,yl,((v>.9)*.75)[:,None])
    im=col[I0]*(.16+.98*dif[...,None])*(.35+.65*st(0,.35,edge))[...,None]+sp[...,None]*.42*np.array([1,1,.9])
    im*=(1-.45*np.clip((d-1.3)/3.2,0,1))[...,None]
    # parpado
    lid=st(1.02,1.10,d)*(1-st(1.20,1.30,d)); tor=np.sqrt(np.clip(1-((d-1.15)/.15)**2,0,1)); ldx=-(d-1.15)/.15
    sh=np.clip(.22+.95*(np.cos(a)*L[0]+np.sin(a)*L[1])*-ldx*1.0+.50*tor,0,1); lidc=mix(np.array([.05,.22,.12]),np.array([.62,.86,.25]),sh[...,None])*(.9+.1*np.sin(a*64))[...,None]
    im=mix(im,lidc,np.clip(lid*1.4,0,1)[...,None])
    # iris
    n1=np.random.default_rng(9).random((256,2048)); n1=np.hstack([n1,n1[:,:64]]); nf=G(n1,(18,1.6),mode="wrap"); nf=(nf-nf.mean())/nf.std(); nb=G(n1,(9,7),mode="wrap"); nb=(nb-nb.mean())/nb.std()
    u=(a+np.pi)/6.28319*2047; w=np.clip(d,0,1.05)/1.05*255; f1=map_coordinates(nf,[w,u],order=1); f2=map_coordinates(nb,[w,u],order=1)
    e=np.hypot(dx/.155,dy/.80); pd=(e-1)*.155*(1+.9*np.abs(np.sin(a))**6); t=st(.0,.62,np.minimum(d,np.abs(pd)+.35*d)+.07*f2)
    ir=mix(np.array([1.,.90,.25]),np.array([1.,.50,.03]),t[...,None]); ir=mix(ir,np.array([.62,.12,.02]),(st(.62,1.0,d+.05*f1))[...,None]); ir=ir*(1+.20*f1+.05*f2)[...,None]; ir*=(1-.8*st(.86,1.03,d))[...,None]; ir*=(.62+.5*(1-st(-.9,.35,-dy)*.7))[...,None]
    ir*=(1+.25*(1-st(0,.1,pd)))[...,None]; ir*=st(-.012,.03,pd)[...,None]
    hl=np.exp(-(((dx+.34)/.20)**4+((dy+.42)/.145)**4)); ir=mix(ir,np.array([1,1,1]),(hl*.95)[...,None]); hl2=np.exp(-(((dx-.36)/.09)**2+((dy-.46)/.07)**2)); ir=ir+hl2[...,None]*.38
    im=mix(ir,im,st(1.01,1.05,d)[...,None]); im*=(1-.5*np.exp(-((d-1.03)/.035)**2))[...,None]
    return np.clip(im,0,1)
img=lambda f:Image.fromarray((np.clip(f,0,1)**.88*255).astype(np.uint8))
def visor(im,x0,y0,x1,y1,l,g,c=(255,214,40)):
    """esquinas de enfoque de camara"""
    s=Image.new("RGBA",im.size);
    for dd,cc,o in ((ImageDraw.Draw(s),(0,0,0,150),g//2),):
        for X,Y,a,b in ((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)): dd.line([(X+o,Y+b*l+o),(X+o,Y+o),(X+a*l+o,Y+o)],fill=cc,width=g,joint="curve")
    s=s.filter(ImageFilter.GaussianBlur(g*.5)); im=Image.alpha_composite(im.convert("RGBA"),s); d=ImageDraw.Draw(im)
    for X,Y,a,b in ((x0,y0,1,1),(x1,y0,-1,1),(x0,y1,1,-1),(x1,y1,-1,-1)):
        d.line([(X,Y+b*l),(X,Y),(X+a*l,Y)],fill=c,width=g,joint="curve")
        for p in ((X,Y+b*l),(X+a*l,Y)): d.ellipse([p[0]-g//2,p[1]-g//2,p[0]+g//2,p[1]+g//2],fill=c)
    return im
def perfil():
    N=1600; im=visor(img(ojo(N,N,N/2,N/2,N*.25)),N*.165,N*.165,N*.835,N*.835,int(N*.095),int(N*.026)); im.convert("RGB").resize((1080,1080),Image.LANCZOS).save("marca/perfil.png")
def portada():
    W,H=1640,624; cx,cy,R=1235,312,205; f=ojo(W,H,cx,cy,R,7); X=np.arange(W)[None,:,None]; k=1-st(300,1060,X); f=f*(1-.93*k)+np.array([.015,.07,.04])*.9*k; im=visor(img(f),cx-285,cy-262,cx+285,cy+262,62,15); d=ImageDraw.Draw(im)
    for t,y,c,s in (("ZOOM",225,"white",172),("SALVAJE",362,(255,214,40),132)):
        ft=ImageFont.truetype(F,s); d.text((268,y+6),t,font=ft,fill=(0,0,0,170),anchor="lm"); d.text((268,y),t,font=ft,fill=c,anchor="lm")
    d.text((272,462),"LA NATURALEZA, MUY DE CERCA",font=ImageFont.truetype(F,34),fill="white",anchor="lm"); im.convert("RGB").save("marca/portada_facebook.jpg",quality=92)
perfil();portada()
p=Image.open("marca/perfil.png"); c=Image.new("RGB",(1640,1080),(36,37,38)); c.paste(Image.open("marca/portada_facebook.jpg"),(0,0))
def red(n):
    m=Image.new("L",(n*3,n*3));ImageDraw.Draw(m).ellipse([0,0,n*3-1,n*3-1],fill=255);return p.resize((n,n),Image.LANCZOS),m.resize((n,n),Image.LANCZOS)
ImageDraw.Draw(c).ellipse([52,532,472,952],fill=(36,37,38)); a,m=red(400); c.paste(a,(62,542),m); d=ImageDraw.Draw(c); d.text((510,720),"Zoom Salvaje",font=ImageFont.truetype(F,72),fill="white",anchor="lm"); d.text((512,800),"Creador digital",font=ImageFont.truetype(F,32),fill=(176,179,184),anchor="lm")
a,m=red(90); c.paste(a,(1100,900),m); d.text((1210,945),"Así se ve chiquito",font=ImageFont.truetype(F,28),fill=(176,179,184),anchor="lm"); c.save("marca/vista_previa.jpg",quality=92)
