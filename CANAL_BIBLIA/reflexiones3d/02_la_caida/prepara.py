# Arreglos gratis sobre las imagenes originales (img/orig) -> img/<n>.jpg
import cv2, numpy as np
from PIL import Image, ImageOps
O="img/orig/"
def ab(n):
    for e in("webp","png"):
        try: return Image.open(O+f"{n}.{e}").convert("RGB")
        except FileNotFoundError: pass
def rec(im,x,y,h):            # recorte 9:16 en unidades de 520x924
    k=im.width/520; w=h*520/924
    return im.crop([int(v*k) for v in(x,y,x+w,y+h)]).resize((1536,2720),Image.LANCZOS)
for n in range(1,20):
    im=ab("11b" if n==11 else n)
    if n==8: im=ImageOps.mirror(im)          # curita del mismo lado
    if n==10: im=rec(im,20,0,800)            # sin los chimpunes repetidos en los pies
    if n==12: im=rec(im,0,0,762)
    if n==13: im=rec(im,50,0,715)
    if n==11:                                # quita la segunda curita
        a=np.array(im);k=im.width/520;m=np.zeros(a.shape[:2],np.uint8)
        cv2.fillPoly(m,[np.int32(np.array([[250,244],[275,227],[303,222],[304,238],[276,250],[252,256]])*k)],255)
        im=Image.fromarray(cv2.inpaint(a,m,7,cv2.INPAINT_TELEA))
    im.save(f"img/{n}.jpg",quality=92)
rec(ab("20b"),48,548,374).save("img/20a.jpg",quality=92)   # detalle: amarra el chimpun en el pie de Mateo
rec(ab(20),0,5,690).save("img/20b.jpg",quality=92)         # Jesus mira a la camara
