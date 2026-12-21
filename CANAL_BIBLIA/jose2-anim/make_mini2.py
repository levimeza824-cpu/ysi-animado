# Miniatura más impactante de "José, parte 2": Herodes furioso a la izquierda, José huyendo con el bebé a la derecha.
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "ESPANOL", "_dinero"))
from kit import BLACK  # noqa
W, H = 1280, 720
CREAM, RED, YEL, INK = (255, 246, 228), (235, 40, 35), (255, 205, 40), (20, 10, 6)
F = lambda s: ImageFont.truetype(BLACK, s)

ri = Image.open(os.path.join(HERE, "img", "3.png")).convert("RGB")
s = 1.12; ri = ri.resize((int(1344 * s * H / 752), int(H * s)), Image.LANCZOS)
can = Image.new("RGB", (W, H))
can.paste(ri, (W - ri.width + 150, -40))
he = Image.open(os.path.join(HERE, "img", "25.png")).convert("RGB")
he = he.crop((330, 0, 1090, 752)).resize((int(760 * H / 752 * 1.05), int(H * 1.05)), Image.LANCZOS)
r, g, b = he.split(); he = Image.merge("RGB", (r, g.point(lambda v: v * 0.55), b.point(lambda v: v * 0.45)))
he = ImageEnhance.Brightness(he).enhance(0.85)
mask = Image.new("L", he.size, 255); md = ImageDraw.Draw(mask)
for x in range(he.width):
    k = (x - he.width * 0.79) / (he.width * 0.14)
    md.line([(x, 0), (x, he.height)], fill=int(255 * max(0, min(1, 1 - k))))
can.paste(he, (-120, -20), mask)
im = can.convert("RGBA")
gr = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(gr)
for y in range(H):
    k = (y - H * 0.55) / (H * 0.25)
    gd.line([(0, y), (W, y)], fill=(15, 5, 3, int(235 * max(0, min(1, k)))))
im = Image.alpha_composite(im, gr); d = ImageDraw.Draw(im)
# flecha roja de Herodes hacia el bebé
ar = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ad = ImageDraw.Draw(ar)
pts = [(430, 300), (640, 250)]
ad.line(pts, fill=RED, width=22)
ad.polygon([(690, 238), (622, 212), (636, 292)], fill=RED)
sh = ar.copy(); sh.putalpha(ar.getchannel("A").point(lambda v: v // 2))
im = Image.alpha_composite(im, Image.new("RGBA", (W, H), (0, 0, 0, 0)))
im.alpha_composite(ImageDraw.Image.new("RGBA", (W, H), (0, 0, 0, 0)))
im = Image.alpha_composite(im, ar); d = ImageDraw.Draw(im)
# textos
t1, t2 = "EL REY BUSCABA AL BEBÉ…", "¡HUYE ESTA NOCHE!"
f1, f2 = F(64), F(118)
while f2.getlength(t2) > W * 0.94: f2 = F(f2.size - 4)
while f1.getlength(t1) > W * 0.88: f1 = F(f1.size - 4)
y = H - 36 - f2.size - int(f1.size * 1.15)
d.text(((W - f1.getlength(t1)) / 2, y), t1, font=f1, fill=CREAM, stroke_width=5, stroke_fill=INK); y += int(f1.size * 1.15)
d.text(((W - f2.getlength(t2)) / 2, y), t2, font=f2, fill=YEL, stroke_width=8, stroke_fill=INK)
fb = F(42); bx = "José, parte 2"; bw = int(fb.getlength(bx) + 50)
d.rounded_rectangle([W - bw - 28, 26, W - 28, 96], 22, fill=RED, outline=CREAM, width=4)
d.text((W - bw - 28 + 25, 36), bx, font=fb, fill=CREAM)
im.convert("RGB").save(os.path.join(HERE, "salida", "mini_youtube2.jpg"), quality=93)
print("ok")
