# Letreros y dialogos escritos (720x1280). python3 letras.py carpeta
from PIL import Image,ImageDraw,ImageFont;import sys,json
O=sys.argv[1];F='/home/user/ysi-animado/CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf'
def pinta(k,txt,size,y,col,caja=None):
    im=Image.new('RGBA',(720,1280));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,size);ls=txt.split('|');h=int(size*1.16)
    w=max(d.textlength(l,font=f) for l in ls);assert w<660,(txt,w)
    if caja:d.rounded_rectangle([360-w/2-24,y-14,360+w/2+24,y+h*len(ls)+10],22,fill=caja)
    for i,l in enumerate(ls):d.text((360,y+i*h),l,font=f,anchor='ma',fill=col,stroke_width=0 if caja else 7,stroke_fill='#11131c')
    im.save(f'{O}/L{k}.png')
B='#ffffff';A='#ffd23c'
L=[(.0,3.9,'¿QUÉ TE LLEVASTE,|2026?',58,170,A),(12.95,14.3,'No te vayas.',46,985,B),(16.1,17.15,'No llores.',46,985,A),(17.2,19.5,'Yo también tuve|días malos…',46,985,A),(19.95,22.5,'…pero los traje|hasta aquí.',46,985,A),(26.75,28.1,'Gracias.',46,985,B),(31.75,33.4,'¿Te cargamos?',46,985,B),(34.05,37.1,'No. Ahora me toca|cargarlos a mí.',46,1010,A),(38.0,43.5,'¿QUÉ PALABRA|RESUME TU 2026?',54,150,B)]
for i,(a,b,t,s,y,c) in enumerate(L):pinta(i,t,s,y,c)
json.dump([(a,b) for a,b,*_ in L],open(O+'/l.json','w'))
