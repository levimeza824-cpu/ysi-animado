# python3 opciones.py <carpeta con azul/ amarillo/ ...>: logo_<color>.png y hoja numerada
import sys,re
from PIL import Image,ImageDraw,ImageFont
src=open('make_marca.py').read();i=src.index('def cine');j=src.index("a=cine(Image")
import os,random,numpy as np
from PIL import ImageFilter,ImageChops
exec(src[i:j]);L=sys.argv[2:] or ['azul','amarillo','rojo','morado','naranja'];h=Image.new('RGB',(1500,1060),'#1b1d28');d=ImageDraw.Draw(h);F=ImageFont.truetype('../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf',44)
for k,n in enumerate(L):
    a=cine(Image.open(f'{sys.argv[1]}/{n}/p11_000.jpg').convert('RGB'),.6,.55,45).resize((1024,1024),Image.LANCZOS);a.save(f'opciones/logo_{n}.png')
    m=Image.new('L',(440,440),0);ImageDraw.Draw(m).ellipse((0,0,439,439),fill=255);x=(30+k*490) if k<3 else 275+(k-3)*490;y=20 if k<3 else 540;h.paste(a.resize((440,440)),(x,y),m);d.text((x+220,y+474),f'{k+1}. {n.upper()}',font=F,fill='white',anchor='mm')
h.save('opciones/hoja.jpg',quality=92)
