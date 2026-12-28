"""prueba.py: arma la prueba de 8 s (2 tomas nuevas, gancho, subtítulos, intriga) -> tmp/prueba.mp4"""
import sys,json,math,subprocess,numpy as np
from PIL import Image,ImageDraw,ImageFont
sys.path.insert(0,".."); import mejora as ME
W,H,F,T=1080,1920,24,8.1; ft=lambda n:ImageFont.truetype(ME.FB,n); ease=ME.suave
def put(im,o,cx,cy,s=1.,a=1.):
    if s<.03 or a<.02: return
    if s!=1: o=o.resize((max(1,int(o.width*s)),max(1,int(o.height*s))),Image.LANCZOS)
    if a<1: o=o.copy(); o.putalpha(o.getchannel("A").point(lambda v:int(v*a)))
    im.alpha_composite(o,(int(cx-o.width/2),int(cy-o.height/2)))
B=(255,)*4; R=(255,70,60,255); Y=(255,214,0,255)
H1=ME.titulo([("ESPERA…",190,R),("ESTO ES PARA TI",112,B)]); H2=ME.titulo([("¿QUIÉN ES EL N.º 2",96,B),("DE TU WHATSAPP?",112,Y)])
WD=json.load(open("tmp/words_prueba.json")); PH=[];c=[]
for w in WD:
    c.append(w)
    if w[0][-1] in ".?," or len(c)>=3: PH.append(c); c=[]
def subs(im,t):
    k=[p for p in PH if p[0][1]-.05<=t]
    if not k or t>k[-1][-1][2]+.3: return
    p=k[-1]; d=ImageDraw.Draw(im); X=[w[0].upper() for w in p]; n=74; tot=lambda f:sum(d.textlength(x,font=f) for x in X)+d.textlength(" ",font=f)*(len(X)-1)
    while tot(ft(n))>930: n-=4
    f=ft(n); x=(W-tot(f))/2; cur=max([i for i,w in enumerate(p) if w[1]-.05<=t] or [0])
    for i,s in enumerate(X): d.text((x,1330),s,font=f,fill=Y if i==cur else B,stroke_width=6,stroke_fill=(0,0,0,255)); x+=d.textlength(s+" ",font=f)
def lee(n):
    b=subprocess.check_output(["ffmpeg","-v","error","-i",f"vid/{n}.mp4","-vf",f"scale={W}:{H}:flags=lanczos,unsharp=5:5:0.4","-f","rawvideo","-pix_fmt","rgb24","-"]); return np.frombuffer(b,np.uint8).reshape(-1,H,W,3)
C=3.52; X=.3; v1=lee(1); v2=lee(2)
p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s",f"{W}x{H}","-r","24","-i","-","-i","tmp/mix.wav","-c:v","libx264","-crf","19","-preset","fast","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-movflags","+faststart","-t",str(T),"tmp/prueba.mp4"],stdin=subprocess.PIPE)
for i in range(round(T*F)):
    t=i/F; k=ease((t-(C-X/2))/X); a=v1[min(i,len(v1)-1)]; j=i-round((C-X/2)*F)
    x=a if k<=0 else v2[min(j,len(v2)-1)] if k>=1 else (a*(1-k)+v2[max(j,0)]*k).astype(np.uint8)
    im=Image.fromarray(x).convert("RGBA")
    if t<2.5: put(im,H1,W/2,1120,1+.08*(1-min(t/.28,1))**2,1-ease((t-2.25)/.25))
    if 4.6<=t<=8.0: u=(t-4.6)/.35; put(im,H2,W/2,1110,min(1,1+2.2*(min(u,1)-1)**3+1.2*(min(u,1)-1)**2)*(1+.012*math.sin(t*6)),1-ease((t-7.75)/.25))
    subs(im,t); p.stdin.write(im.convert("RGB").tobytes())
p.stdin.close(); p.wait()
