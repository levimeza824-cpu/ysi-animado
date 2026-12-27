# Miniaturas de cualquier episodio: vertical 1080x1920 (TikTok/Facebook, primer cuadro) y YouTube 1280x720
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
import sys
R = os.path.dirname(os.path.abspath(__file__)); FB = os.path.join(R, "_fuentes", "Montserrat-Black.ttf")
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

def mini(ep, carpeta, img_v, img_bg, l1, l2, roja, crop_fg=300, ty=0):   # ty: baja el título de la vertical para no tapar las caras
    H = os.path.join(R, carpeta); out = os.path.join(H, "mini"); os.makedirs(out, exist_ok=True)
    src = Image.open(os.path.join(H, "img", img_v)).convert("RGBA")
    v = src.resize((1080, 1930), Image.LANCZOS).crop((0, 0, 1080, 1920))
    top = Image.new("RGBA", v.size, (0,0,0,0)); td = ImageDraw.Draw(top)
    for y in range(760): td.line((0,y,1080,y), fill=(0,0,0,int(190*(1-y/760))))
    v.alpha_composite(top)
    gold(v, (540, 330+ty), l1, 120); gold(v, (540, 470+ty), l2, 120); redbox(v, 540, 640+ty, roja, 80)
    v.convert("RGB").save(os.path.join(out, f"{ep}_vertical.jpg"), quality=92)
    bg = Image.open(os.path.join(H, "img", img_bg)).convert("RGBA").resize((1280, 2288)).crop((0, 300, 1280, 1020))
    bg = ImageEnhance.Brightness(bg.filter(ImageFilter.GaussianBlur(6))).enhance(0.55)
    fg = src.resize((480, 858), Image.LANCZOS).crop((0, crop_fg, 480, crop_fg + 558))
    y = Image.new("RGBA", (1280, 720)); y.alpha_composite(bg)
    ImageDraw.Draw(y).rounded_rectangle((770, 60, 1250, 700), 20, outline=GOLD+(255,), width=8)
    y.alpha_composite(fg.resize((464, 632)), (778, 64))
    gold(y, (390, 230), l1, 96, stroke=10); gold(y, (390, 370), l2, 96, stroke=10)
    redbox(y, 390, 560, roja, 64)
    y.convert("RGB").save(os.path.join(out, f"{ep}_youtube.jpg"), quality=90)
    print("ok", ep)
if __name__ == "__main__":
    mini("ep02", "ep02_lustig_capone", "e17.png", "e10.png", "ESTAFÓ A", "AL CAPONE", "¡Y VIVIÓ!", 250)
    mini("ep03", "ep03_yamaguchi", "e26.png", "e13.png", "2 BOMBAS", "ATÓMICAS", "¡Y SOBREVIVIÓ!", 280)
    mini("ep04", "ep04_alcatraz", "e25.png", "e04.png", "LA FUGA DE", "ALCATRAZ", "¿SIGUEN VIVOS?", 280)
    mini("ep05", "ep05_cooper", "e05.png", "e04.png", "SALTÓ CON", "$200.000", "¿Y DESAPARECIÓ?", 280)
    mini("ep06", "ep06_hermanitos_colombia", "e26.png", "e21.png", "4 NIÑOS SOLOS", "40 DÍAS", "EN LA SELVA", 280)
    mini("ep07", "ep07_cueva_tailandia", "e01.png", "e22.png", "12 NIÑOS", "EN UNA CUEVA", "¿CÓMO SALIERON?", 280)
    mini("ep08", "ep08_mineros_chile", "e01.png", "e22.png", "33 MINEROS", "A 700 METROS", "¿CÓMO SALIERON?", 280)
    mini("ep09", "ep09_avion_hudson", "e28.png", "e24.png", "SIN MOTORES", "155 A BORDO", "¿SOBREVIVIERON?", 280)
    mini("ep10", "ep10_antartida", "e03.png", "e02.png", "¿QUÉ HAY", "DETRÁS?", "DEL MURO DE HIELO", 280)
    mini("ep11", "ep11_gander", "4.png", "2.png", "7.000", "EXTRAÑOS", "¿LES ABRES?", 300)
    mini("ep12", "ep12_museo_gardner", "v1.png", "9.png", "ROBO DE", "81 MINUTOS", "¿LES ABRIRÍAS?", 60, 860)
    mini("ep13", "ep13_diamantes_amberes", "v1.png", "10.png", "S/ 340", "MILLONES", "¿LO DELATÓ ESTO?", 215, -130)
