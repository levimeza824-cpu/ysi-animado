import sys
from PIL import Image, ImageDraw, ImageFont
from nodos import I
ks=sorted(map(int,I))
for h in range(4):
    q=ks[h*12:(h+1)*12]; W=Image.new('RGB',(6*320,2*569))
    for i,k in enumerate(q):
        m=Image.open(f'img/{k}.png').convert('RGB').resize((320,569)); d=ImageDraw.Draw(m); d.rectangle((0,0,44,28),fill='black'); d.text((5,3),str(k),fill='yellow',font=ImageFont.load_default(22)); W.paste(m,(i%6*320,i//6*569))
    W.save(sys.argv[1]+'/d%d.jpg'%h,quality=88)
