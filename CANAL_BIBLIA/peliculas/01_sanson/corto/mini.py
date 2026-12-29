"""2 portadas verticales del short, con cuadros limpios de la película"""
import sys;sys.path.insert(0,"corto")
import imagen as I,cv2,numpy as np,rotulos as R
from PIL import Image
def f(k,j,cx,ls,y,n,z=132):
    I.CX[k]=(cx,cx);b=I.color(I.centra(I.M.clip(k)[j].astype(np.float32),k,0))[:,437:843];b=np.clip(cv2.resize(b,(1080,1920),interpolation=cv2.INTER_LANCZOS4),0,255);b=np.clip(b+(b-cv2.GaussianBlur(b,(0,0),2.2))*.5,0,255)
    g=np.clip((np.arange(1920)-(y-330))/300,0,1)[:,None,None]*np.clip((y+650-np.arange(1920))/200,.55,1)[:,None,None];b=b*(1.1-.72*g)
    for q,(s,c) in enumerate(ls):b=I.pon(b,R.dib([s],y+q*165,"cinzel.ttf",z,c,paso=1))
    Image.fromarray(np.clip(b,0,255).astype(np.uint8)).save(f"corto/{n}.jpg",quality=92)
O=(255,212,95);B=(255,248,232)
f("m2",int(sys.argv[1]),.58,[("¿FUE ELLA?",O),("SANSÓN Y DALILA",B)],1330,"mini_A",150)
f("x3",int(sys.argv[2]),.5 if len(sys.argv)<4 else float(sys.argv[3]),[("LO ÚLTIMO",O),("QUE VIO",O)],1330,"mini_B",165)
