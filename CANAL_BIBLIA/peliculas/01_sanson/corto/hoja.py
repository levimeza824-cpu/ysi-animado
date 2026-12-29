import sys;sys.path.insert(0,"corto")
import cine as C;from tramos import SEG
from PIL import Image,ImageDraw
from multiprocessing import Pool
def f(s):
    o=[]
    a,b=s;t=a+.1
    while t<b:
        n=int(t*24);im=Image.fromarray(C.cuadro(n)).resize((320,180));d=ImageDraw.Draw(im);d.text((4,4),f"{t:.1f} {C.plano(n)}",fill="yellow",stroke_width=2,stroke_fill="black")
        for x in(1,2,3):d.line((x*80,170,x*80,180),fill="red")
        o.append(im);t+=1.0
    return o
if __name__=="__main__":
    with Pool(4) as p:r=[i for s in p.map(f,SEG,1) for i in s]
    for h in range(0,len(r),40):
        q=r[h:h+40];S=Image.new("RGB",(1600,180*8))
        for i,im in enumerate(q):S.paste(im,(i%5*320,i//5*180))
        S.save(f"corto/hojas/h{h//40}.jpg",quality=85)
    print(len(r),sum(b-a for a,b in SEG))
