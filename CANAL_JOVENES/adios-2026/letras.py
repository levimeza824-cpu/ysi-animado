# Letreros y dialogos escritos (720x1280). python3 letras.py carpeta
from PIL import Image,ImageDraw,ImageFont;import sys,json
O=sys.argv[1];F='/home/user/ysi-animado/CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf'
def pinta(k,txt,size,y,col,caja=None):
    im=Image.new('RGBA',(720,1280));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,size);ls=txt.split('|');h=int(size*1.16)
    w=max(d.textlength(l,font=f) for l in ls);assert w<660,(txt,w)
    if caja:d.rounded_rectangle([360-w/2-24,y-14,360+w/2+24,y+h*len(ls)+10],22,fill=caja)
    for i,l in enumerate(ls):d.text((360,y+i*h),l,font=f,anchor='ma',fill=col,stroke_width=0 if caja else 7,stroke_fill='#11131c')
    im=im.resize((1080,1920),Image.LANCZOS);im.save(f'{O}/L{k}.png')
B='#ffffff';A='#ffd23c'
L=[(.0,3.9,'GOODBYE,|2026',74,150,A),(35.9,37.7,'WELCOME,|2027!',84,150,A),(45.5,48.875,'WHO WILL YOU|HUG TONIGHT?',58,120,B)]
for i,(a,b,t,s,y,c) in enumerate(L):pinta(i,t,s,y,c)
json.dump([(a,b) for a,b,*_ in L],open(O+'/l.json','w'))
