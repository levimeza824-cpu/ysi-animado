# Marca del canal de tutoriales "Anima con IA" (cómo crear videos animados con IA, paso a paso).
# Uso: PY make_marca.py [NOMBRE1 NOMBRE2]  -> salida/perfil.png, portada_youtube.jpg, _guia_portada.jpg, _vista_celular.jpg
# 0 créditos: el muñeco es canal/puppets/hero con su cara de hablar (t2c).
import json, os, sys
from PIL import Image, ImageDraw, ImageFilter, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(HERE, "salida"); os.makedirs(OUT, exist_ok=True)
BLACK = os.path.join(ROOT, "ESPANOL", "centavo-short", "fonts", "ArchivoBlack-Regular.ttf")
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
N1, N2 = (sys.argv[1], sys.argv[2]) if len(sys.argv) > 2 else ("ANIMA CON", "IA")
TAG = "Creo videos animados con IA… y te enseño cómo"
SUB = "Paso a paso · Resultados reales · 1 video nuevo cada semana"
INK = (20, 12, 45, 255); CYAN = (54, 224, 255, 255); YEL = (255, 214, 64, 255); WHITE = (255, 255, 255, 255); RED = (235, 40, 50, 255)
TOP, BOT = (24, 16, 70), (78, 34, 150)

def F(p, px): return ImageFont.truetype(p, int(px))

def grad(w, h):
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    for y in range(h):
        k = y / h; d.line([(0, y), (w, y)], fill=tuple(int(TOP[i] + (BOT[i] - TOP[i]) * k) for i in range(3)) + (255,))
    return im

def dots(im, n=90, seed=3):
    import random
    r = random.Random(seed); d = ImageDraw.Draw(im)
    for _ in range(n):
        x, y, s = r.randrange(im.width), r.randrange(im.height), r.choice((2, 3, 4))
        d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 255, 255, r.randrange(40, 120)))

def sparkle(d, cx, cy, r, col):
    d.polygon([(cx, cy - r), (cx + r * .22, cy - r * .22), (cx + r, cy), (cx + r * .22, cy + r * .22), (cx, cy + r),
               (cx - r * .22, cy + r * .22), (cx - r, cy), (cx - r * .22, cy - r * .22)], fill=col)

def glow(im, xy, t, f, fill, gcol, stroke=None):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).text(xy, t, font=f, fill=gcol, stroke_width=f.size // 8, stroke_fill=gcol)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(f.size * .16)))
    ImageDraw.Draw(im).text(xy, t, font=f, fill=fill, stroke_width=stroke or max(3, f.size // 14), stroke_fill=INK)

def puppet(face="t2c", arm_up=False):
    """El muñeco armado desde sus capas, con la cara de hablar; brazo derecho arriba saludando."""
    pd = os.path.join(ROOT, "canal", "puppets", "hero"); r = json.load(open(os.path.join(pd, "rig.json")))
    W, H = r["size"]; c = Image.new("RGBA", (W + 400, H + 200), (0, 0, 0, 0)); ox, oy = 200, 150
    for n in r["order"] if "order" in r else ["legL", "legR", "armL", "armR", "body", "head"]:
        L = r["layers"][n]; img = Image.open(os.path.join(pd, L["file"])).convert("RGBA")
        if n == "head" and face in r.get("faces", {}):
            img = Image.open(os.path.join(pd, r["faces"][face]["file"])).convert("RGBA")
        x, y = L["box"][0] + ox, L["box"][1] + oy
        if n == "armR" and arm_up:   # girar el brazo en el hombro
            px, py = L["pivot"][0] - L["box"][0], L["pivot"][1] - L["box"][1]
            big = Image.new("RGBA", (img.width * 3, img.height * 3), (0, 0, 0, 0)); big.alpha_composite(img, (img.width, img.height))
            big = big.rotate(140, center=(img.width + px, img.height + py))
            c.alpha_composite(big, (x - img.width, y - img.height)); continue
        c.alpha_composite(img, (x, y))
    return c.crop(c.getbbox())

def tablet(w, h):
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im); r = int(w * .08)
    d.rounded_rectangle([0, 0, w - 1, h - 1], r, fill=INK, outline=WHITE, width=max(4, w // 60))
    m = int(w * .07); d.rounded_rectangle([m, m, w - m, h - m], r // 2, fill=(40, 30, 90, 255))
    # pantalla: botón play + barra de edición
    cx, cy, s = w / 2, h * .42, h * .16
    d.rounded_rectangle([cx - s * 1.5, cy - s, cx + s * 1.5, cy + s], int(s * .4), fill=RED)
    d.polygon([(cx - s * .45, cy - s * .55), (cx - s * .45, cy + s * .55), (cx + s * .6, cy)], fill=WHITE)
    for i, col in enumerate((CYAN, YEL, (255, 110, 170, 255))):
        y = h * .7 + i * h * .07; d.rounded_rectangle([m * 1.6, y, m * 1.6 + (w - m * 3.2) * (.9 - i * .22), y + h * .04], 6, fill=col)
    return im

def perfil():
    S = 1600; im = grad(S, S); dots(im, 60); d = ImageDraw.Draw(im)
    ring = Image.new("RGBA", (S, S), (0, 0, 0, 0)); ImageDraw.Draw(ring).ellipse([S * .08, S * .08, S * .92, S * .92], fill=(255, 255, 255, 34))
    im.alpha_composite(ring)
    p = puppet(); k = S * 1.05 / p.height; p = p.resize((int(p.width * k), int(p.height * k)), Image.LANCZOS)
    im.alpha_composite(p, (int(S * .44 - p.width * .5), int(S * .12)))
    sparkle(d, S * .2, S * .27, S * .07, YEL); sparkle(d, S * .83, S * .2, S * .05, CYAN); sparkle(d, S * .86, S * .38, S * .03, WHITE)
    # sello "IA" abajo
    f = F(BLACK, S * .16); t = N2; w = f.getlength(t)
    bx, by = S * .62, S * .68
    d.rounded_rectangle([bx, by, bx + w + S * .14, by + S * .22], S * .06, fill=CYAN, outline=INK, width=int(S * .015))
    d.text((bx + S * .07, by + S * .01), t, font=f, fill=INK)
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse([0, 0, S, S], fill=255)
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0)); out.paste(im, (0, 0), m)
    out.resize((800, 800), Image.LANCZOS).save(os.path.join(OUT, "perfil.png"))

def portada():
    W, H = 2560, 1440; im = grad(W, H); dots(im, 160); d = ImageDraw.Draw(im)
    sx0, sy0, sx1, sy1 = 507, 508, 2053, 931     # zona segura (se ve en todos los aparatos)
    p = puppet(); k = 410 / p.height; p = p.resize((int(p.width * k), int(p.height * k)), Image.LANCZOS)
    im.alpha_composite(p, (sx0 + 20, sy0 + 8))
    tb = tablet(250, 180); im.alpha_composite(tb.rotate(-8, expand=True, resample=Image.BICUBIC), (sx1 - 270, sy0 + 40))
    x = sx0 + p.width + 50
    f1 = F(BLACK, 118); f2 = F(BLACK, 118)
    glow(im, (x, sy0 + 10), N1, f1, WHITE, (120, 80, 255, 160))
    w1 = f1.getlength(N1 + " ")
    glow(im, (x + w1, sy0 + 10), N2, f2, CYAN, (54, 224, 255, 200))
    ft = F(BOLD, 46); d.text((x, sy0 + 200), TAG, font=ft, fill=YEL)
    fs = F(BOLD, 33); d.text((x, sy0 + 275), SUB, font=fs, fill=(225, 220, 255, 255))
    for (cx, cy, r, col) in [(sx0 - 140, 380, 40, YEL), (sx1 + 160, 1020, 50, CYAN), (300, 1100, 26, WHITE), (2300, 300, 30, YEL)]:
        sparkle(d, cx, cy, r, col)
    im.convert("RGB").save(os.path.join(OUT, "portada_youtube.jpg"), quality=92)
    g = im.copy(); gd = ImageDraw.Draw(g); gd.rectangle([sx0, sy0, sx1, sy1], outline=(255, 60, 60, 255), width=6)
    g.convert("RGB").resize((1280, 720)).save(os.path.join(OUT, "_guia_portada.jpg"), quality=85)
    im.crop((sx0, sy0, sx1, sy1)).convert("RGB").save(os.path.join(OUT, "_vista_celular.jpg"), quality=85)

if __name__ == "__main__":
    perfil(); portada(); print("ok:", sorted(os.listdir(OUT)))
