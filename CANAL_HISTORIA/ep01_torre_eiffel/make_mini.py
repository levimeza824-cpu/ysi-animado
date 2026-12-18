# Miniaturas ep01: vertical 1080x1920 (TikTok/Facebook, primer cuadro) y YouTube 1280x720
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
H = os.path.dirname(os.path.abspath(__file__)); FB = os.path.join(H, "..", "_fuentes", "Montserrat-Black.ttf")
GOLD, GOLD2 = (255, 214, 90), (214, 150, 40)
def gold(im, xy, t, size, anchor="mm", stroke=12):
    f = ImageFont.truetype(FB, size); w, h = im.size
    sh = Image.new("RGBA", (w, h), (0,0,0,0)); ImageDraw.Draw(sh).text((xy[0]+6, xy[1]+10), t, font=f, anchor=anchor, fill=(0,0,0,220), stroke_width=stroke, stroke_fill=(0,0,0,220))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(4)))
    ImageDraw.Draw(im).text(xy, t, font=f, anchor=anchor, fill=(20,14,8,255), stroke_width=stroke, stroke_fill=(20,14,8,255))
    m = Image.new("L", (w, h), 0); ImageDraw.Draw(m).text(xy, t, font=f, anchor=anchor, fill=255)
    g = Image.new("RGBA", (w, h)); gd = ImageDraw.Draw(g); bb = m.getbbox() or (0,0,w,h)
    for y in range(h):
        k = min(1, max(0, (y-bb[1])/max(1, bb[3]-bb[1]))); gd.line((0,y,w,y), fill=tuple(int(GOLD[i]*(1-k)+GOLD2[i]*k) for i in range(3))+(255,))
    im.paste(g, (0,0), m)
def redbox(im, cx, cy, t, size):
    f = ImageFont.truetype(FB, size); d = ImageDraw.Draw(im)
    b = d.textbbox((cx, cy), t, font=f, anchor="mm"); p = 22
    d.rounded_rectangle((b[0]-p, b[1]-p, b[2]+p, b[3]+p), 18, fill=(214,20,30,255), outline=(255,255,255,255), width=5)
    d.text((cx, cy), t, font=f, anchor="mm", fill="white")
src = Image.open(os.path.join(H, "img", "e12.png")).convert("RGBA")
# vertical
v = src.resize((1080, 1930), Image.LANCZOS).crop((0, 0, 1080, 1920))
top = Image.new("RGBA", v.size, (0,0,0,0)); td = ImageDraw.Draw(top)
for y in range(760): td.line((0,y,1080,y), fill=(0,0,0,int(190*(1-y/760))))
v.alpha_composite(top)
gold(v, (540, 330), "VENDIÓ LA", 120); gold(v, (540, 470), "TORRE EIFFEL", 130)
redbox(v, 540, 640, "¡DOS VECES! 🗼".replace(" 🗼", ""), 80)
os.makedirs(os.path.join(H, "mini"), exist_ok=True)
v.convert("RGB").save(os.path.join(H, "mini", "ep01_vertical.jpg"), quality=92)
# youtube 1280x720
bg = Image.open(os.path.join(H, "img", "e01.png")).convert("RGBA").resize((1280, 2288)).crop((0, 300, 1280, 1020))
bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(6))).enhance(0.55)
fg = src.resize((480, 858), Image.LANCZOS).crop((0, 300, 480, 858))  # Lustig + torre
y = Image.new("RGBA", (1280, 720)); y.alpha_composite(bg)
ImageDraw.Draw(y).rounded_rectangle((770, 60, 1250, 700), 20, outline=GOLD+(255,), width=8)
y.alpha_composite(fg.resize((480, 558)).crop((0,0,480,558)).resize((464, 632)), (778, 64))
gold(y, (390, 200), "VENDIÓ LA", 100, stroke=10); gold(y, (390, 330), "TORRE", 120, stroke=10); gold(y, (390, 460), "EIFFEL", 120, stroke=10)
redbox(y, 390, 600, "¡DOS VECES!", 64)
y.convert("RGB").save(os.path.join(H, "mini", "ep01_youtube.jpg"), quality=90)
print("ok")
