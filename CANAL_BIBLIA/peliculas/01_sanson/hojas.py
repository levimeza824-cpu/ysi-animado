import sys,os,json
from PIL import Image,ImageDraw
K=sys.argv[2:] or list(json.load(open("idx.json")))
K=[k for k in K if os.path.exists(f"img/{k}.png")];o=sys.argv[1];n=12;os.makedirs(o,exist_ok=True)
for h in range(0,len(K),n):
    S=Image.new("RGB",(1560,1200))
    for i,k in enumerate(K[h:h+n]):
        try:m=Image.open(f"img/{k}.png").convert("RGB").resize((518,291))
        except Exception as e:print("mala",k);os.remove(f"img/{k}.png");continue
        x,y=(i%3)*520,(i//3)*300;S.paste(m,(x,y));d=ImageDraw.Draw(S);d.rectangle((x,y,x+44,y+20),fill=0);d.text((x+4,y+3),k,fill="yellow",font_size=15)
    S.save(f"{o}/h{h//n:02d}.jpg",quality=85)
