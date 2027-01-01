"""arma.py <facebook|youtube> [t0 t1 salida | foto t1,t2,..]: planos + labios a la voz + subtítulos + letreros. Solo imagen."""
import sys,json,glob,re,subprocess,math,functools,numpy as np,cv2
from PIL import Image,ImageDraw,ImageFont,ImageFilter
sys.path.insert(0,"../../../CANAL_HISTORIA/caso_premio_escondido"); import boton
cv2.setNumThreads(1); W,H,FPS=1080,1920,24; RED=sys.argv[1]; FB="../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf"
LT={l:(a,b) for l,a,b in json.load(open("voice/lineas.json"))}; LW=json.load(open("voice/linea_words.json")); M=json.load(open("mapa.json"))
TOTAL=LT["J5"][1]+1.0
# inicio de cada plano en el video
P=[(0,1),(3.05,2),(7.0,3),(9.75,4),(12.2,5),(14.0,6),(17.5,7),(22.9,21),(27.9,8),(30.6,9),(34.5,11),(38.15,12),(40.0,13),(43.35,14),(45.25,15),(48.3,16),(51.05,17),(53.6,18),(56.15,22),(62.15,19),(68.6,20)]
# palabras ancladas a mano (voz de la línea -> segundo del clip) donde la comparación automática no es segura
A={1:[(.02,.13),(.62,.65),(1.0,.98),(1.25,1.87),(1.49,2.12),(1.69,2.4),(1.97,2.75),(2.05,2.92),(2.29,3.1),(2.37,3.18),(2.82,3.5)],
   4:[(.177,.5),(.465,.75),(.505,.85),(.785,1.1),(.825,1.15),(1.33,1.5)],
   8:[(.29,1.05),(.57,1.4),(.65,1.45),(1.25,2.25),(1.29,2.3),(1.89,3.0)],
   12:[(.05,1.85),(.29,2.1),(.41,2.2),(.69,2.42),(.77,2.5),(1.01,2.75),(1.05,2.8),(1.5,3.35)],
   21:[(.04,.58),(.2,.74),(.6,1.02),(.68,1.06),(1.08,1.36),(1.2,1.46),(1.4,1.6),(1.8,1.85),(2.3,2.02),(2.9,2.4),(3.22,2.72),(3.56,3.04),(3.9,3.38),(4.82,4.32)],
   22:[(.12,.2),(.5,.55),(1.0,.99),(1.72,1.85),(2.31,2.65),(2.8,3.04),(3.35,3.47),(3.65,3.66),(4.1,3.99),(4.64,4.42)],
   18:[(.135,.6),(.295,.7),(.535,1.0),(.615,1.05),(1.095,1.68)]}
SALTO={4:(1.335,[(1.345,2.4),(1.545,2.75),(1.625,2.83),(2.185,3.3)],1.28,.5,.34),18:(1.15,[(1.175,2.32),(1.255,2.5),(1.335,2.6),(1.415,2.75),(1.495,2.9),(1.575,3.0),(2.24,3.5)],1.0,.5,.4)}   # cambio a plano más cercano en medio de la frase
ACC={3:(0,1),5:(.35,1),14:(.1,1),16:(.9,1),17:(.3,1),20:(0,.985)}
clip=lambda i: sorted(glob.glob(f"vid/e/{i}_*.mp4"))[-1]
def an(p,x):
    X,Y=zip(*p); return Y[0]+x-X[0] if x<X[0] else Y[-1]+x-X[-1] if x>X[-1] else float(np.interp(x,X,Y))
def donde(i,t,ini):
    """segundo del clip y acercamiento (zoom, cx, cy) para el tiempo t del video"""
    if i in ACC: a,v=ACC[i]; return a+(t-ini)*v,(1,.5,.5)
    x=t-LT[M[str(i)]["linea"]][0]
    if i in SALTO and x>=SALTO[i][0]: s=SALTO[i]; return an(s[1],x),(s[2],s[3],s[4])
    if i in A: return an(A[i],x),(1,.5,.5)
    o=M[str(i)]["off"]; c=x+float(np.interp(x/.05,np.arange(len(o)),o))
    if i==15 and x>.9: c+=(x-.9)*.35
    return c,(1,.5,.5)
@functools.lru_cache(2)
def cuadros(i):
    return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",clip(i),"-vf","fps=24","-pix_fmt","rgb24","-f","rawvideo","-"]),np.uint8).reshape(-1,1280,720,3)
DIS=cv2.DISOpticalFlow_create(1); Yg,Xg=np.mgrid[0:1280,0:720].astype(np.float32)
@functools.lru_cache(4)
def flujo(i,k):
    F=cuadros(i); a,b=(cv2.resize(cv2.cvtColor(F[q],cv2.COLOR_RGB2GRAY),(360,640),interpolation=cv2.INTER_AREA) for q in (k,k+1))
    return [cv2.resize(DIS.calc(p,q,None),(720,1280))*2 for p,q in ((a,b),(b,a))]
def cuadro(i,c):
    F=cuadros(i); p=min(max(c*24,0),len(F)-1.001); k=int(p); f=p-k
    if f<.06: return F[k]
    if f>.94: return F[k+1]
    u,v=flujo(i,k); R=lambda im,g,s: cv2.remap(im,Xg+g[...,0]*s,Yg+g[...,1]*s,cv2.INTER_LINEAR,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
    return np.clip(R(F[k],u,-f)*(1-f)+R(F[k+1],v,-(1-f))*f,0,255).astype(np.uint8)
def grande(im,z,cx,cy):
    w,h=720/z,1280/z; x=min(max(cx*720-w/2,0),720-w); y=min(max(cy*1280-h/2,0),1280-h)
    g=cv2.warpAffine(im,np.float32([[1080/w,0,-x*1080/w],[0,1920/h,-y*1920/h]]),(W,H),flags=cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE)
    return cv2.addWeighted(g,1.35,cv2.GaussianBlur(g,(0,0),1.6),-.35,0)
def lluvia(im,t,f):
    r=np.random.default_rng(5); n=230; ov=np.zeros((H//2,W//2),np.uint8); x=r.random(n);y=r.random(n);v=r.uniform(2.2,3.6,n);l=r.uniform(40,110,n)
    for a,b,c,d in zip(x,y,v,l):
        q=(b+c*t)%1.15-.1; X,Y=int((a*1.2-.1-.06*q)*W/2),int(q*H/2); cv2.line(ov,(X,Y),(int(X-d*.07),int(Y+d)),int(110+60*a),1,cv2.LINE_AA)
    ov=cv2.resize(cv2.GaussianBlur(ov,(0,0),.7),(W,H)).astype(np.float32)[...,None]/255*f
    return (im*(1-ov)+np.float32([205,220,240])*ov).astype(np.uint8)
# ---- letras
def letra(txt,size,fill="white",borde=9,w=940,esp=1.06):
    f=ImageFont.truetype(FB,size); L=txt.split("|")
    while max(f.getlength(x) for x in L)>w: size-=2; f=ImageFont.truetype(FB,size)
    h=int(size*esp*len(L)+70); im=Image.new("RGBA",(W,h)); s=Image.new("RGBA",(W,h)); d,ds=ImageDraw.Draw(im),ImageDraw.Draw(s)
    for k,x in enumerate(L):
        y=35+size*esp*(k+.5); col=fill
        if x[0]=="*": x=x[1:]; col=(255,214,40)
        ds.text((W/2,y+7),x,font=f,anchor="mm",fill=(0,0,0,190),stroke_width=borde,stroke_fill=(0,0,0,190)); d.text((W/2,y),x,font=f,anchor="mm",fill=col,stroke_width=borde,stroke_fill=(18,12,10))
    return Image.alpha_composite(s.filter(ImageFilter.GaussianBlur(6)),im)
letra=functools.lru_cache(64)(letra)
def pega(im,l,y,z=1,a=1):
    if z!=1: l=l.resize((max(2,int(l.width*z)),max(2,int(l.height*z))),Image.BILINEAR)
    if a<1: l=l.copy(); l.putalpha(l.getchannel("A").point(lambda v:int(v*a)))
    im.alpha_composite(l,(int((W-l.width)/2) if l.width<=W else 0,int(y-l.height/2)),(int((l.width-W)/2) if l.width>W else 0,0))
def frases():
    o=[]
    for l,(a,_) in LT.items():
        ws=[[w,a+s,a+e] for w,s,e in LW[l]]
        if RED=="youtube" and l=="J5": ws=[["Suscríbete" if w=="Sígueme" else w,s,e] for w,s,e in ws]
        c=[]
        for k,w in enumerate(ws):
            c.append(w); n=len(" ".join(q[0] for q in c)); fin=lambda q: re.search(r"[.?!]$",q[0]); sig=ws[k+1] if k+1<len(ws) else None
            cabe=sig and n+1+len(sig[0])<=22
            if sig is None or (fin(w) and w[0]!="no!") or not cabe or (len(c)>=3 and not fin(sig)): o.append((" ".join(q[0] for q in c),c[0][1],c[-1][2],l)); c=[]
    corte=lambda s,e: min([a for a,_ in P if s<a<e and a>e-.56]+[e])   # el subtítulo no pasa a la escena siguiente
    o2=[(t,s-.04,min(e+.35,o[k+1][1]-.04) if k+1<len(o) else e+.5,l) for k,(t,s,e,l) in enumerate(o)]
    return [(t,s,corte(s,e),l) for t,s,e,l in o2]
FR=frases(); AM={"¿A quién estás","esperando tú?","Escríbeme","Escríbeme su","nombre.","su nombre."}
IF=[i for _,i in P]; INI=dict((i,a) for a,i in P)
S0=LT["J5"][0]+LW["J5"][-3][1]-1.55   # el botón final se toca cuando la voz dice "Sígueme"
def pinta(t):
    j=max(k for k,(a,_) in enumerate(P) if a<=t+1e-6); a,i=P[j]; c,(z,cx,cy)=donde(i,t,a); fr=cuadro(i,c)
    if i==4 and z==1: z,cy=1.0+.03*(t-a),.4
    g=grande(fr,z,cx,cy)
    if i==3: g=lluvia(g,t,min(1,.35+(t-a)*1.2))
    if i==4: g=lluvia(g,t,.55)
    for q,k in ((7.02,.75),(7.2,.45),(12.22,.5)):   # relámpagos
        if 0<=t-q<.16: g=np.clip(g.astype(np.float32)*(1+k*(1-(t-q)/.16))+70*k*(1-(t-q)/.16),0,255).astype(np.uint8)
    for b,i2 in P[j+1:j+2]:   # fundidos suaves: abrazo, recuerdo y vuelta
        if i2 in (16,17,18,19,20,22) and b-t<.3: c2,_=donde(i2,t,b); k=1-(b-t)/.3; g2=grande(cuadro(i2,max(c2,0)),1,.5,.5); g=cv2.addWeighted(g,1-k,g2,k,0)
    im=Image.fromarray(g).convert("RGBA")
    if t<3.0: k=boton.rebote((t+.25)/.4) if t<.15 else 1; pega(im,letra("¿POR QUÉ JESÚS|*LE HIZO ESTO?",104),215,max(.6,k),min(1,(3.0-t)/.2))
    for x,s,e,l in FR:
        if s<=t<e:
            b=.86+.14*min(1,(t-s)/.1); pega(im,letra(("*" if x in AM else "")+x,92 if x in AM else 84),1500,b)
    if 31.1<t<34.3:   # aviso discreto a mitad de la historia, arriba
        x=min(1,(t-31.1)/.25,(34.3-t)/.25); bt=boton.capa(1.0 if t<32.6 else 2.9,RED).crop((150,200,930,460)).resize((430,143),Image.LANCZOS); im.alpha_composite(bt,(325,int(-150+215*x)))
    if t>=S0:
        y=boton.capa(min(t-S0,boton.DUR-.45),RED); im.alpha_composite(y.crop((0,0,W,900)),(0,0))
    return im.convert("RGB")
if __name__=="__main__":
    if sys.argv[2]=="foto":
        for t in map(float,sys.argv[4:]): pinta(t).save(f"{sys.argv[3]}_{t:05.2f}.jpg",quality=90)
    else:
        a,b=int(float(sys.argv[2])*FPS),min(int(round(float(sys.argv[3])*FPS)),int(round(TOTAL*FPS)))
        p=subprocess.Popen(["ffmpeg","-v","error","-y","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(FPS),"-i","-","-c:v","libx264","-crf","21","-preset","fast","-pix_fmt","yuv420p",sys.argv[4]],stdin=subprocess.PIPE)
        for n in range(a,b): p.stdin.write(pinta(n/FPS).tobytes())
        p.stdin.close();p.wait()
