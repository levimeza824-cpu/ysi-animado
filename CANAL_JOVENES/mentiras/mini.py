# 2 miniaturas. python3 mini.py carpeta_cuadros
import sys,glob
from PIL import Image,ImageDraw,ImageFont
F='/home/user/ysi-animado/CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf';d=sys.argv[1]
def txt(im,s,xy,tam,c,ang=0,anc='mm',b=None):
    f=ImageFont.truetype(F,tam);c0=Image.new('RGBA',im.size,(0,0,0,0));D=ImageDraw.Draw(c0)
    D.text((xy[0]+7,xy[1]+10),s,font=f,fill='#14182c',stroke_width=b or tam//8,stroke_fill='#14182c',anchor=anc);D.text(xy,s,font=f,fill=c,stroke_width=b or tam//8,stroke_fill='#14182c',anchor=anc)
    im.paste(c0.rotate(ang,Image.BICUBIC,center=xy),(0,0),c0.rotate(ang,Image.BICUBIC,center=xy))
def corta(p,x,y,w):return Image.open(glob.glob(p)[0]).convert('RGB').crop((x,y,x+w,y+w*9//16)).resize((1280,720),Image.LANCZOS)
a=corta(d+'/p1_*.jpg',300,190,1500)
txt(a,'EVERY LIE',(300,95),92,'#ffffff',4);txt(a,'+1 KG',(1010,110),150,'#ff3b30',-4)
a.save('miniatura_1.jpg',quality=92)
b=corta(d+'/p4_*.jpg',330,300,1360)
txt(b,'+1 KG PER LIE',(640,88),112,'#ffffff',-2)
b.save('miniatura_2.jpg',quality=92)
