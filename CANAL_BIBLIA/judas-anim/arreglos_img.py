"""Retoques gratis (sin IA) sobre imágenes ya hechas. Salen en img_mej/ y no tocan img/.
28: tenía 27 monedas (3x9) y la voz dice treinta -> añade una fila de 3 copiadas.   20: era de día entre dos escenas de noche -> luz de noche."""
import numpy as np, os   # lee img/<n>_original.png
from PIL import Image, ImageFilter, ImageDraw
H = os.path.dirname(os.path.abspath(__file__)); os.makedirs(H+"/img_mej", exist_ok=True)
a = Image.open(H+"/img/28_original.png").convert("RGB"); W, h = a.size; k = W/900; y0 = int(h*.45)
box = lambda x0, y, x1, y1: tuple(int(v) for v in (x0*k, y0+y*k, x1*k, y0+y1*k))
for cx, sx, dx, dy in ((0, 338, -40, 104), (1, 427, -18, 106), (2, 517, 4, 107)):
    b = box(sx-6, 284, sx+86, 388); t = a.crop(b); m = Image.new("L", t.size, 0); d = ImageDraw.Draw(m)
    w_, h_ = t.size; d.ellipse([w_*.04, h_*.06, w_*.96, h_*.93], fill=255); m = m.filter(ImageFilter.GaussianBlur(2))
    a.paste(t, (b[0]+int(dx*k), b[1]+int(dy*k)), m)
a.save(H+"/img_mej/28.png")
x = np.asarray(Image.open(H+"/img/20_original.png").convert("RGB")).astype(float)/255; l = x@[.3, .59, .11]
hh, ww = l.shape; Y, X = np.mgrid[0:hh, 0:ww]; X = X/ww; Y = Y/hh
n = (l[..., None]*.4+x*.6)**1.2*np.array([.46, .56, .86])                     # noche azul
c = np.clip((l-.45)/.3, 0, 1)*np.clip((.46-Y)/.1, 0, 1)*np.clip((X-.30)/.06, 0, 1); c = np.asarray(Image.fromarray((c*255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(3)))/255
n = n*(1-c[..., None]*np.array([.80, .72, .52])*(1-.35*np.clip(Y/.3, 0, 1))[..., None])     # cielo oscuro, suave, sin recorte
g = np.exp(-(((X-.10)/.42)**2+((Y-.62)/.42)**2))[..., None]                      # luz cálida que sale de la puerta
n = n+x*np.array([1.0, .66, .34])*g*.6
Image.fromarray((np.clip(n, 0, 1)*255).astype(np.uint8)).save(H+"/img_mej/20.png")
