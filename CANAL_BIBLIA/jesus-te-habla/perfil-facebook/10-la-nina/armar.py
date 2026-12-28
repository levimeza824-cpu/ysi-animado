"""armar.py [segundo,…] : arma el video (24 cuadros/s): tomas con fundido corto, subtítulos, citas, franjas, botón SÍGUEME; portada en los 0,2 s primeros."""
import sys,os,json,math,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from plan import S,XF,TOTAL
sys.path.insert(0,'..'); import mejora as ME
W,H,F=1080,1920,24; FB="/usr/share/fonts/opentype/inter/Inter-Bold.otf"; ft=lambda n:ImageFont.truetype(FB,n)
Y,B,R=(255,214,0,255),(255,255,255,255),(215,25,35,255); os.makedirs("tmp",exist_ok=True)
ease=lambda x:(lambda x:x*x*(3-2*x))(min(max(x,0.),1.))
pop=lambda x:0. if x<=0 else 1. if x>=1 else 1+2.2*(x-1)**3+1.2*(x-1)**2
WD=json.load(open("voice/words.json")); PH=[];c=[]
for w in WD:
    c.append(w)
    if w[0][-1] in ".?,:!" or len(c)>=3: PH.append(c);c=[]
i=0
while i<len(PH):   # una palabra sola se une a la anterior
    if i and len(PH[i])==1 and len(PH[i-1])<=3 and PH[i-1][-1][0][-1] not in ".?,!" and len(" ".join(w[0] for w in PH[i-1]+PH[i]))<=20: PH[i-1]+=PH.pop(i)
    else: i+=1
fs=ft(74)
def subs(im,t):
    k=[i for i,p in enumerate(PH) if p[0][1]-.05<=t]
    if not k: return
    p=PH[k[-1]]
    if t>p[-1][2]+.35: return
    d=ImageDraw.Draw(im); T=[w[0].upper() for w in p]; f=fs; sp=lambda f:d.textlength(" ",font=f); tot=lambda f:sum(d.textlength(x,font=f) for x in T)+sp(f)*(len(T)-1)
    while tot(f)>930: f=ft(f.size-4)
    x=(W-tot(f))/2; cur=max([i for i,w in enumerate(p) if w[1]-.05<=t] or [0])
    for i,s in enumerate(T): d.text((x,1290),s,font=f,fill=Y if i==cur else B,stroke_width=6,stroke_fill=(0,0,0,255)); x+=d.textlength(s,font=f)+sp(f)
def pill(L,n,bg,fg,r=26,pad=(36,20)):
    f=ft(n); L=L.split("\n"); d=ImageDraw.Draw(Image.new("RGBA",(9,9))); w=int(max(d.textlength(x,font=f) for x in L))+2*pad[0]; h=int(n*1.2*len(L))+2*pad[1]
    im=Image.new("RGBA",(w+40,h+40)); s=Image.new("RGBA",im.size); ImageDraw.Draw(s).rounded_rectangle((20,26,20+w,26+h),r,fill=(0,0,0,150)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(9)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,20+w,20+h),r,fill=bg)
    for i,x in enumerate(L): d.text((20+w/2,20+pad[1]+n*1.2*(i+.5)),x,font=f,fill=fg,anchor="mm")
    return im
def put(im,o,cx,cy,s=1.,a=1.):
    if s<.03 or a<.02: return
    if s!=1: o=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.LANCZOS)
    if a<1: o=o.copy(); o.putalpha(o.getchannel("A").point(lambda v:int(v*a)))
    im.alpha_composite(o,(int(cx-o.width/2),int(cy-o.height/2)))
N=(20,20,20,255)
HK=ME.titulo([("¡MAMÁ!",190,B),("¿DÓNDE ESTÁS?",140,(255,70,60,255))]); HY=1100; SI=(14.6,17.4)
TI=[(pill("DEJEN QUE LOS NIÑOS\nVENGAN A MÍ",64,Y,N),62.95,65.0,1500),(pill("ESA NIÑA ERES TÚ",72,R,B),74.55,77.4,1480),(pill("ENVÍASELO\nPOR WHATSAPP",68,(30,170,85,255),B),88.9,91.2,1500),(pill("COMPÁRTELO\nEN TU FACEBOOK",64,(24,119,242,255),B),92.9,94.9,1500),(pill("¿QUIÉN TE ABRAZABA?\nMAMÁ, PAPÁ O ABUELA",60,Y,N),96.2,99.7,1500)]
G=[(pill("¿SABES QUIÉN ES\nESTA NIÑA?",62,R,B),8.9,12.2,1500),(pill("¿FUE SU CULPA?",62,R,B),20.7,23.65,1470),(pill("LLORAR NO ES SER DÉBIL",56,Y,N),32.2,35.05,1470),(pill("¿JESÚS TAMBIÉN LLORÓ?",58,R,B),36.85,40.15,1470),(pill("¿TÚ TAMBIÉN LLORAS\nDE NOCHE?",60,R,B),44.4,48.0,1500),(pill("¿DIOS SE CANSA DE MÍ?",58,R,B),55.5,58.0,1470)]
C=[(pill("Marcos 10:13-14",44,(0,0,0,170),B),58.4,62.7),(pill("Marcos 10:16",44,(0,0,0,170),B),65.1,67.0)]
def boton(si):
    w,h=620,140; im=Image.new("RGBA",(w+40,h+40)); s=Image.new("RGBA",im.size); ImageDraw.Draw(s).rounded_rectangle((22,28,22+w,28+h),70,fill=(0,0,0,150)); im.alpha_composite(s.filter(ImageFilter.GaussianBlur(10)))
    d=ImageDraw.Draw(im); d.rounded_rectangle((20,20,20+w,20+h),70,fill=(70,75,85,255) if si else (24,119,242,255)); f=ft(66); tx="SIGUIENDO" if si else "SÍGUEME"; x=20+92; y=20+h//2
    if si: d.line([(x-26,y+2),(x-6,y+24),(x+30,y-22)],fill=B,width=12,joint="curve")
    else: d.line([(x-28,y),(x+28,y)],fill=B,width=13); d.line([(x,y-28),(x,y+28)],fill=B,width=13)
    d.text((20+150+(w-180)/2,y),tx,font=f,fill=B,anchor="mm"); return im
B0,B1=boton(0),boton(1); TB=99.85
def capas(im,t):
    for o,a,b,y in G:
        if a<=t<=b: put(im,o,W/2,y,(1. if a==0 and t<.3 else pop((t-a)/.4) if a else 1.)*(1-ease((t-b+.3)/.3))*(1+.015*math.sin(t*5)))
    for o,a,b in C:
        if a<=t<=b: k=min(ease((t-a)/.4),1-ease((t-b+.4)/.4)); put(im,o,W/2,1450+20*(1-k),1.,k)
    for o,a,b,y in TI:
        if a<=t<=b: put(im,o,W/2,y,pop((t-a)/.35)*(1+.012*math.sin(t*6)),1-ease((t-b+.25)/.25))
    if t>=TB:
        u=t-TB; put(im,B1 if u>1.1 else B0,W/2,1470,pop(u/.45)*(1+(.08*math.sin((u-1.1)/.25*math.pi) if 0<u-1.1<.25 else 0)))
        if .35<u<1.7:
            k=ease((u-.35)/.7); x,y=W/2+300+(1-k)*170,1510+(1-k)*140; ov=Image.new("RGBA",im.size); d=ImageDraw.Draw(ov); r=36; d.ellipse((x-r,y-r,x+r,y+r),fill=(255,255,255,235),outline=(0,0,0,90),width=4)
            if u>1.1: q=36+130*(u-1.1); d.ellipse((x-q,y-q,x+q,y+q),outline=(255,255,255,int(max(0,210*(1-(u-1.1)/.6)))),width=6)
            im.alpha_composite(ov)
    subs(im,t); ME.gancho(im,HK,t,HY,put,2.5); ME.sigue(im,t,*SI,put)
yy,xx=np.mgrid[0:H,0:W]; VI=(1-.22*np.clip(np.hypot((xx-W/2)/(W*.75),(yy-H/2)/(H*.62))-.55,0,1))[...,None].astype(np.float32)
SB=(1-.34*np.exp(-((yy-1370)/170.)**2))[...,None].astype(np.float32)   # leve sombra tras los textos
def lector(n,ss=0):
    p=subprocess.Popen(["ffmpeg","-v","error","-ss",f"{ss:.4f}","-i",f"vid/{n}.mp4","-vf",f"scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4","-f","rawvideo","-pix_fmt","rgb24","-"],stdout=subprocess.PIPE); last=[None]
    def g():
        b=p.stdout.read(W*H*3)
        if len(b)==W*H*3: last[0]=np.frombuffer(b,np.uint8).reshape(H,W,3)
        else: print("SIN CUADROS",n)
        return last[0]
    return g,p
PO=Image.open("mini/mini_A.jpg").convert("RGB") if os.path.exists("mini/mini_A.jpg") else None
def tramo(i0,i1,emite):
    L={}
    for i in range(i0,i1):
        t=i/F; act=[]
        for n,a,b,_ in S:
            a0=max(0,a-XF/2); b0=b+XF/2 if b<TOTAL else b+.1
            if a0<=t+1e-6<b0-1e-6:
                if n not in L: L[n]=lector(n,max(0,round((t-a0)*F)/F))
                fr=L[n][0](); act.append((n,a0,fr))
            elif n in L and L[n]: L[n][1].kill(); L[n]=0
        x=act[0][2].astype(np.float32)
        if len(act)>1: k=ease((t-act[1][1]+.02)/XF); x=x*(1-k)+act[1][2]*k
        im=Image.fromarray(np.clip(x*VI*SB,0,255).astype(np.uint8)).convert("RGBA"); capas(im,t); emite(i,PO if PO and i<5 else im.convert("RGB"))
    for v in L.values():
        if v: v[1].kill()
if __name__=="__main__":
    a=sys.argv[1]
    if a=="t":   # tramo k de n
        k,n=int(sys.argv[2]),int(sys.argv[3]); N=round(TOTAL*F); i0,i1=N*k//n,N*(k+1)//n
        p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r",str(F),"-i","-","-c:v","libx264","-crf","20","-preset","fast","-pix_fmt","yuv420p",f"tmp/p{k}.mp4"],stdin=subprocess.PIPE)
        tramo(i0,i1,lambda i,im:p.stdin.write(im.tobytes())); p.stdin.close(); p.wait()
    else:
        for t in map(float,a.split(",")): i=round(t*F); tramo(i,i+1,lambda i,im:im.resize((432,768)).save(f"tmp/f_{t:05.1f}.jpg"))
