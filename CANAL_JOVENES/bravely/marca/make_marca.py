# python3 make_marca.py <carpeta con p9_000.jpg y p10_000.jpg>
import sys,os
from PIL import Image,ImageDraw,ImageFont,ImageFilter
H=os.path.dirname(os.path.abspath(__file__));F=os.path.join(H,'../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf');f=lambda n:ImageFont.truetype(F,n);S=sys.argv[1]
a=Image.open(S+'/p9_000.jpg').convert('RGB');a.resize((1024,1024),Image.LANCZOS).save(H+'/logo_perfil.png')
def txt(im,xy,t,n,c,an='la',st=9):
    s=Image.new('RGBA',im.size,(0,0,0,0));ImageDraw.Draw(s).text((xy[0]+5,xy[1]+9),t,font=f(n),fill=(0,0,0,200),anchor=an,stroke_width=st);s=s.filter(ImageFilter.GaussianBlur(9));im.paste(s,(0,0),s)
    ImageDraw.Draw(im).text(xy,t,font=f(n),fill=c,anchor=an,stroke_width=st,stroke_fill='#0c1024')
b=Image.open(S+'/p10_000.jpg').convert('RGB')
txt(b,(530,560),'BRAVELY',178,'#ffffff');txt(b,(533,728),'ANIMATED',150,'#ffc93c');txt(b,(538,885),'One small light. One big story.',38,'#dfe5ff',st=4)
b.save(H+'/portada_youtube.jpg',quality=92)
b.crop((0,300,2560,300+974)).resize((1640,624),Image.LANCZOS).save(H+'/portada_facebook.jpg',quality=92)
# marca de agua: circulo transparente + boton
n=600;q=a.crop((330,130,1290,1090)).resize((n,n),Image.LANCZOS);m=Image.new('L',(n,n),0);ImageDraw.Draw(m).ellipse((40,0,560,520),fill=255)
w=Image.new('RGBA',(n,n),(0,0,0,0));w.paste(q.resize((520,520)),(40,0),m.crop((40,0,560,520)));d=ImageDraw.Draw(w);d.ellipse((40,0,560,520),outline='#ffc93c',width=16)
d.rounded_rectangle((8,440,592,590),40,fill='#e8202a',outline='white',width=8);d.text((300,515),'SUBSCRIBE',font=f(82),fill='white',anchor='mm');w.resize((150,150),Image.LANCZOS).save(H+'/marca_de_agua.png');w.save(H+'/marca_de_agua_grande.png')
c=Image.new('RGB',(1600,1330),'#222');c.paste(b.resize((1600,900)),(0,0));ImageDraw.Draw(c).rectangle((317,317,1283,582),outline='red');c.paste(a.resize((420,420)),(0,905));c.paste(w.resize((420,420)),(440,905),w.resize((420,420)));c.paste(Image.open(H+'/portada_facebook.jpg').resize((720,274)),(875,905));c.save(S+'/m.png')
