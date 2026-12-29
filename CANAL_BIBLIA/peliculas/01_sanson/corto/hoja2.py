import sys;sys.path.insert(0,"corto")
import cine as C
from PIL import Image,ImageDraw
from multiprocessing import Pool
def f(t):
    n=int(t*24);im=Image.fromarray(C.cuadro(n)).resize((320,180));ImageDraw.Draw(im).text((4,4),f"{t:.1f} {C.plano(n)}",fill="yellow",stroke_width=2,stroke_fill="black");return im
if __name__=="__main__":
    T=[float(x) for x in sys.argv[2:]] if len(sys.argv)>2 else [.5,3,5,7,9,11,13,15,17,19,27.5,33,35,37,456,527,529.5,531,533,535,537,539,541,543,544.5,558,560,562,675,677,679,681,683,685,687,690,693,696,699,702]
    with Pool(4) as p:r=p.map(f,T,2)
    S=Image.new("RGB",(1600,180*((len(r)+4)//5)))
    for i,im in enumerate(r):S.paste(im,(i%5*320,i//5*180))
    S.save(sys.argv[1] if len(sys.argv)>1 else "corto/hojas/fin.jpg",quality=85)
