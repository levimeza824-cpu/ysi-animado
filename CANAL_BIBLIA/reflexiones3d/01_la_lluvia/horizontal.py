"""Version 1920x1080: escena en el centro (franja 92-1552 del vertical, con titulo y subtitulos) y lados difuminados. Y 2 miniaturas 1280x720.
python3 horizontal.py carpeta (0 creditos)"""
import sys,os,subprocess as sp
from concurrent.futures import ThreadPoolExecutor as P
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
D=sys.argv[1];os.makedirs(D,exist_ok=True);F="../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf";CW=800;X=(1920-CW)//2
s=Image.new("L",(1920,1080));ImageDraw.Draw(s).rectangle((X-4,0,X+CW+4,1080),fill=235);s=s.filter(ImageFilter.GaussianBlur(38))
o=Image.new("RGBA",(1920,1080),(6,3,8,255));o.putalpha(s.point(lambda v:v*3//4));o.save(D+"/sombra.png")
def video(v):
    sp.run(["ffmpeg","-v","error","-y","-i",f"entrega/{v}.mp4","-i",D+"/sombra.png","-filter_complex",
    f"[0:v]split[a][b];[a]crop=1080:608:0:420,scale=240:136,gblur=7,eq=brightness=-.10:saturation=1.05,scale=1920:1080:flags=bicubic[f];[b]crop=1080:1460:0:92,scale={CW}:1080:flags=lanczos,unsharp=5:5:.4[c];[f][1:v]overlay[g];[g][c]overlay={X}:0[v]",
    "-map","[v]","-map","0:a","-c:v","libx264","-crf","19","-preset","veryfast","-threads","2","-pix_fmt","yuv420p","-c:a","copy","-movflags","+faststart",f"{D}/{v}_h.mp4"],check=True)
def mini(n,img,cy,L,tam):
    a=Image.open(img).convert("RGB");w,h=a.size
    f=a.crop((0,int(h*.1),w,int(h*.1)+w*9//16)).resize((1280,720)).filter(ImageFilter.GaussianBlur(26));f=ImageEnhance.Brightness(f).enhance(.45)
    k=a.resize((700,h*700//w),Image.LANCZOS);y=int(k.height*cy);k=k.crop((0,y,700,y+720));k=ImageEnhance.Color(ImageEnhance.Contrast(k).enhance(1.08)).enhance(1.1)
    m=Image.new("L",(700,720),255);[m.paste(int(255*x/110),(x,0,x+1,720)) for x in range(110)];f.paste(k,(580,0),m);d=ImageDraw.Draw(f)
    for i,t in enumerate(L):
        c="white"
        if t[0]=="*":t=t[1:];c="#ffd628"
        q=tam
        while ImageFont.truetype(F,q).getlength(t)>610:q-=2
        yy=360+(i-(len(L)-1)/2)*165
        d.text((38,yy+8),t,font=ImageFont.truetype(F,q),fill="black",stroke_width=12,stroke_fill="black",anchor="lm");d.text((38,yy),t,font=ImageFont.truetype(F,q),fill=c,stroke_width=12,stroke_fill="#120c0a",anchor="lm")
    f.save(f"entrega/mini_h_{n}.jpg",quality=90)
mini("A","img/1.png",.1,["¿POR QUÉ","LE HIZO","*ESTO?"],160);mini("B","img/7.png",.1,["JESÚS LE","*ARRUINÓ","*TODO"],150)
with P(2) as p:list(p.map(video,["suscribete","sigueme"]))
