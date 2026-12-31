# Letreros y dialogos escritos (1080x1920, ingles). python3 letras.py carpeta
from PIL import Image,ImageDraw,ImageFont;import sys,json
O=sys.argv[1];F='/home/user/ysi-animado/CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf'
def pinta(k,txt,size,y,col,cx=540,caja=None):
    E=1.5;size=int(size*E);y=int(y*E);im=Image.new('RGBA',(1080,1920));d=ImageDraw.Draw(im);f=ImageFont.truetype(F,size);ls=txt.split('|');h=int(size*1.16)
    w=max(d.textlength(l,font=f) for l in ls);assert w<990,(txt,w)
    if caja:d.rounded_rectangle([cx-w/2-24,y-14,cx+w/2+24,y+h*len(ls)+10],22,fill=caja)
    for i,l in enumerate(ls):d.text((cx,y+i*h),l,font=f,anchor='ma',fill=col,stroke_width=0 if caja else 11,stroke_fill='#11131c')
    im.save(f'{O}/L{k}.png')
B='#ffffff';A='#ffd23c'
N='#ffffff'
L=[(0,3.9,'WHAT DID YOU|TAKE, 2026?',62,170,A),(5.3,9.2,'TODAY HE TAKES|HIS LAST FLIGHT',52,170,B),(11.2,13.2,'This is where|I say goodbye.',46,474,N,740),(15.4,17,'Don’t go.',50,500,B,560),
(18.6,19.7,'Don’t cry.',50,325,N,730),(19.8,22.3,'I had bad|days too…',46,265,N,720),(22.6,25.3,'…but I got you|this far.',46,265,N,720),(28.1,30.4,'What if I’m not|good enough?',46,400,A,730),
(34,36.1,'Take care of them.',48,372,N,440),(43,46.4,'GOODBYE, 2026',60,150,B),(55.8,58.7,'HAPPY 2027!',72,190,A),(59.2,62.2,'Now it’s my turn|to carry you.',46,330,A,540),(62.7,67.8,'YOUR 2026|IN ONE WORD?',58,150,B)]
if '--voz' in sys.argv:L=[L[i] for i in (0,1,10,12)] # con voces: solo los titulos que nadie dice
for i,(a,b,t,s,y,c,*x) in enumerate(L):pinta(i,t,s,y,c,*x)
json.dump([(a,b) for a,b,*_ in L],open(O+'/l.json','w'))
