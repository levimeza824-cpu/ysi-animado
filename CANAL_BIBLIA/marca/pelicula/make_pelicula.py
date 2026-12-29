"""Marca "Fe de Película" (nombre nuevo de Fe Animada): perfil, portadas y marca de agua. Sin créditos: usa cuadros de Sansón y el arte de Fe Animada."""
import numpy as np,os,math
from PIL import Image,ImageDraw,ImageFilter,ImageFont,ImageEnhance,ImageOps
os.chdir(os.path.dirname(os.path.abspath(__file__)));O="salida/"
def F(px,w=900):
    f=ImageFont.truetype("arte/cinzel.ttf",int(px))
    try:f.set_variation_by_axes([w])
    except Exception:pass
    return f
def oro(im,cx,y,t,px,w=900,c=((255,244,205),(247,196,88),(176,108,28)),esp=0,sombra=True):
    """texto dorado con degradado, centrado en cx; y = arriba de las letras. Devuelve la altura"""
    f=F(px,w);xs=[];x=0
    for ch in t:xs.append(x);x+=f.getlength(ch)+esp
    x-=esp;l,a,r,b=f.getbbox(t);h=b-a;m=Image.new("L",im.size);d=ImageDraw.Draw(m)
    for ch,q in zip(t,xs):d.text((cx-x/2+q,y-a),ch,font=f,fill=255)
    if sombra:
        s=m.filter(ImageFilter.MaxFilter(2*max(1,int(px/40))+1)).filter(ImageFilter.GaussianBlur(px*.05));s=s.point(lambda v:min(255,int(v*1.5)));k=Image.new("RGBA",im.size,(8,4,10,0));k.putalpha(s);im.alpha_composite(k)
    g=np.zeros((im.height,1,3),np.float32);v=np.clip((np.arange(im.height)-y)/h,0,1)
    for i in range(3):g[:,0,i]=np.interp(v,[0,.5,1],[c[0][i],c[1][i],c[2][i]])
    k=Image.fromarray(np.repeat(g,im.width,1).astype(np.uint8)).convert("RGBA");k.putalpha(m);im.alpha_composite(k);return h
def ancho(t,px,w,esp=0):f=F(px,w);return sum(f.getlength(c) for c in t)+esp*(len(t)-1)
def luz(W,H,cx,cy,r,col,p=2):
    y,x=np.mgrid[0:H,0:W];d=np.hypot(x-cx,y-cy)/r;return (np.clip(1-d,0,1)**p)[...,None]*np.array(col,np.float32)
def emblema(n=1080,texto=True):
    """rollo de cine: aro dorado con agujeros; dentro, amanecer y una cruz de luz sobre el monte"""
    S=2;W=n*S;c=W/2;y,x=np.mgrid[0:W,0:W].astype(np.float32);v=y/W;a=np.zeros((W,W,3),np.float32)
    for i,(p,q,r) in enumerate(((10,58,255),(14,28,140),(38,58,60))):a[...,i]=np.interp(v,[0,.3,.55],[p,q,r])
    cy=.47*W;a+=luz(W,W,c,cy,.52*W,(255,170,70),1.7);a+=luz(W,W,c,cy,.2*W,(140,130,90),1.5)
    an=np.arctan2(y-cy,x-c);ra=(np.clip(np.cos(an*14)*.5+.5,0,1)**6)*np.clip(1-np.hypot(x-c,y-cy)/(.46*W),0,1)*np.clip((cy-y)/(.05*W),0,1);a+=ra[...,None]*np.array((90,64,26))
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert("RGBA");d=ImageDraw.Draw(im)
    def monte(b,al,s,col):d.polygon([(0,W)]+[(k,W*(b-al*math.exp(-((k/W-s)/.21)**2))+W*.004*math.sin(k/W*40)) for k in range(0,W+1,8)]+[(W,W)],fill=col)
    monte(.56,.05,.16,(74,34,46,255));monte(.565,.06,.88,(66,30,44,255));monte(.60,.115,.5,(20,10,22,255))
    # cruz de luz
    g=Image.new("L",(W,W));e=ImageDraw.Draw(g);t=.019*W;base=.495*W;top=.165*W;br=.262*W;e.rectangle([c-t,top,c+t,base],fill=255);e.rectangle([c-.085*W,br-t,c+.085*W,br+t],fill=255)
    for b,q in((.035,1.0),(.012,1.0)):
        k=Image.new("RGBA",(W,W),(255,196,96,0));k.putalpha(g.filter(ImageFilter.GaussianBlur(b*W)).point(lambda z:int(min(255,z*1.6))));im.alpha_composite(k)
    k=Image.new("RGBA",(W,W),(255,250,228,0));k.putalpha(g);im.alpha_composite(k)
    if texto:
        oro(im,c,.572*W,"FE",.285*W);oro(im,c,.80*W,"DE PELÍCULA",.054*W,900,esp=.003*W)
    # aro de película
    R=.5*W;r0=.435*W;q=np.hypot(x-c,y-c);m=(q>r0);im2=np.asarray(im).astype(np.float32).copy();tono=np.interp(v,[0,.5,1],[1.0,.72,.42])
    for i,k in enumerate((24,14,22)):im2[...,i]=np.where(m,k,im2[...,i])
    for r1,r2 in((r0-.004*W,r0+.006*W),(R-.012*W,R)):
        b=(q>r1)&(q<r2)
        for i,k in enumerate((255,205,110)):im2[...,i]=np.where(b,k*tono,im2[...,i])
    im=Image.fromarray(np.clip(im2,0,255).astype(np.uint8),"RGBA");N=30
    for j in range(N):
        th=2*math.pi*j/N;h=Image.new("RGBA",(int(.05*W),)*2);z=h.width;ImageDraw.Draw(h).rounded_rectangle([z*.18,z*.27,z*.82,z*.73],z*.11,fill=(250,206,120,255));h=h.rotate(-math.degrees(th)-90,Image.BICUBIC);rr=(r0+R-.006*W)/2;im.alpha_composite(h,(int(c+rr*math.cos(th)-z/2),int(c+rr*math.sin(th)-z/2)))
    return im.resize((n,n),Image.LANCZOS)
def redondo(im):
    m=Image.new("L",(im.width*2,)*2);ImageDraw.Draw(m).ellipse([2,2,im.width*2-3,im.width*2-3],fill=255);im=im.copy();im.putalpha(m.resize(im.size,Image.LANCZOS));return im
def suave(im,l,r,t,b):
    """borra los bordes: l, r, t, b = parte de cada lado que se funde"""
    H,W=im.height,im.width;s=lambda q:q*q*(3-2*q);x=np.arange(W)/W;y=np.arange(H)/H
    mx=s(np.clip(x/max(l,1e-6),0,1))*s(np.clip((1-x)/max(r,1e-6),0,1));my=s(np.clip(y/max(t,1e-6),0,1))*s(np.clip((1-y)/max(b,1e-6),0,1));im=im.convert("RGBA");im.putalpha(Image.fromarray((np.outer(my,mx)*255).astype(np.uint8)));return im
def portada(W,H,cy,franja,mitad,lado):
    """franja = alto visible en computadora; mitad = ancho de la zona del texto; lado = ancho de cada personaje"""
    bg=Image.open("arte/campo.png").convert("RGB");k=max(W/bg.width,H/bg.height);bg=bg.resize((int(bg.width*k),int(bg.height*k)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(W/900));bx=(bg.width-W)//2;by=(bg.height-H)//2;im=ImageEnhance.Color(bg.crop((bx,by,bx+W,by+H))).enhance(1.1).convert("RGBA")
    s=Image.open("arte/sanson.png").convert("RGB").crop((190,60,1090,720));q=lado*1.12/s.width;s=s.resize((int(s.width*q),int(s.height*q)),Image.LANCZOS);s=suave(ImageEnhance.Brightness(s).enhance(1.08),.10,.34,.16,.22);im.alpha_composite(s,(int(-lado*.02),max(0,int(cy-s.height*.45))))
    j=ImageOps.mirror(Image.open("../arte/panorama.png").convert("RGB").crop((0,0,470,576)));q=franja*1.36/j.height;j=j.resize((int(j.width*q),int(j.height*q)),Image.LANCZOS);j=suave(j,.42,.0,.05,.16);im.alpha_composite(j,(W-j.width,max(0,int(cy-franja*.5-j.height*.03))))
    a=np.asarray(im.convert("RGB")).astype(np.float32);y,x=np.mgrid[0:H,0:W];e=np.exp(-((x-W/2)/(mitad*.62))**4-((y-cy)/(franja*.62))**4);a*=(1-.62*e)[...,None];a+=e[...,None]*np.array((10,4,12));a*=(1-.35*np.clip(np.abs(y-cy)/(H/2)-.45,0,1))[...,None]
    im=Image.fromarray(np.clip(a,0,255).astype(np.uint8)).convert("RGBA")
    px=franja*.40
    while ancho("FE DE PELÍCULA",px,900)>mitad*.96:px*=.98
    h=oro(im,W/2,cy-franja*.27,"FE DE PELÍCULA",px)
    t="LA BIBLIA, CONTADA COMO EN EL CINE";p2=px*.36
    while ancho(t,p2,700,p2*.06)>mitad*.92:p2*=.98
    y2=cy-franja*.27+h+franja*.11;d=ImageDraw.Draw(im);z=mitad*.36;d.line([W/2-z,y2-franja*.045,W/2+z,y2-franja*.045],fill=(250,206,120,255),width=max(2,int(franja*.008)))
    oro(im,W/2,y2,t,p2,700,((255,255,255),(255,250,238),(236,222,200)),p2*.06);return im.convert("RGB")
if __name__=="__main__":
    e=emblema();e.convert("RGB").save(O+"perfil.png");redondo(e).save(O+"logo_redondo.png");emblema(1080,False);redondo(e).resize((150,150),Image.LANCZOS).save(O+"marca_agua_150.png")
    y=portada(2560,1440,720,423,1235,700);y.save(O+"portada_youtube.jpg",quality=92)
    portada(1640,624,300,440,820,480).save(O+"portada_facebook.jpg",quality=93)
    # vista previa: computadora, celular y perfil en chico
    v=Image.new("RGB",(1600,900),(245,245,245));v.paste(y.crop((0,508,2560,931)).resize((1600,264)),(0,0));v.paste(y.crop((507,508,2053,931)).resize((760,208)),(0,300));r=redondo(e)
    for n,x in((300,820),(160,1150),(88,1340),(48,1460)):k=r.resize((n,n),Image.LANCZOS);v.paste(k,(x,300),k)
    v.paste(Image.open(O+"portada_facebook.jpg").resize((788,300)),(0,560));v.save(O+"_vista.jpg",quality=90)
