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
N='#ffb066'
L=[(0,3.9,'¿QUÉ TE LLEVASTE,|2026?',58,170,A),(5.3,9.2,'HOY TOMA|SU ÚLTIMO VUELO',52,170,B),(11.2,13.2,'Hasta aquí llego yo.',42,1040,N),(15.4,17,'No te vayas.',46,1040,B),
(18.6,19.7,'No llores.',46,1040,N),(19.8,22.3,'Yo también tuve|días malos…',46,1040,N),(22.6,25.3,'…pero los traje|hasta aquí.',46,1040,N),(28.1,30.4,'¿Y si no|lo hago bien?',46,1040,A),
(34,36.1,'Cuídamelos.',50,1040,N),(43,46.4,'ADIÓS, 2026',60,150,B),(55.8,58.7,'¡FELIZ 2027!',72,190,A),(59.2,62.2,'Ahora me toca|cargarlos a mí.',46,1040,A),(62.7,67.8,'¿QUÉ PALABRA|RESUME TU 2026?',54,150,B)]
for i,(a,b,t,s,y,c) in enumerate(L):pinta(i,t,s,y,c)
json.dump([(a,b) for a,b,*_ in L],open(O+'/l.json','w'))
