# Marca del canal "Fe Animada" (historias de Jesús en 2D animado).
# Uso: PY make_marca.py -> salida/perfil_fe_animada.png (+ perfil_alternativo), portada_youtube.jpg (+ guía y vista celular),
#      portada_facebook.jpg, marca_agua_youtube.png, _vista_perfil.png
import os
from PIL import Image, ImageDraw, ImageFilter, ImageFont, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
ART, OUT = os.path.join(HERE, "arte"), os.path.join(HERE, "salida")
os.makedirs(OUT, exist_ok=True)
BLACK = os.path.join(HERE, "..", "..", "ESPANOL", "centavo-short", "fonts", "ArchivoBlack-Regular.ttf")
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
NAME1, NAME2 = "FE", "ANIMADA"
TAG = "Historias de Jesús animadas"
INK = (35, 18, 70, 255)
GOLD = (255, 200, 70, 255)
WHITE = (255, 255, 255, 255)
RED = (225, 30, 40, 255)


def F(path, px):
    return ImageFont.truetype(path, int(px))


def bb(font, t):
    l, tp, r, b = font.getbbox(t)
    return l, tp, r - l, b - tp


def glow_text(im, x, y, t, font, fill, glow=(255, 190, 80, 200), stroke=None):
    l, tp, w, h = bb(font, t)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).text((x - l, y - tp), t, font=font, fill=glow, stroke_width=stroke or font.size // 10, stroke_fill=glow)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(font.size * .18)))
    ImageDraw.Draw(im).text((x - l, y - tp), t, font=font, fill=fill, stroke_width=stroke or max(3, font.size // 14), stroke_fill=INK)


def boton(im, x, cy, px):
    """botón rojo SUSCRÍBETE con ícono de play; x = borde izquierdo. Devuelve el ancho."""
    f = F(BLACK, px); t = "SUSCRÍBETE"; l, tp, tw, th = bb(f, t)
    h = px * 1.9; icon = px * 1.35; w = icon + px * 1.2 + tw + px * 0.9
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([x + 6, cy - h / 2 + 10, x + w + 6, cy + h / 2 + 10], h / 2, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(px * .25)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([x, cy - h / 2, x + w, cy + h / 2], h / 2, fill=RED, outline=WHITE, width=max(3, int(px * .09)))
    ix = x + px * 0.75; iw, ih = icon, icon * 0.72
    d.rounded_rectangle([ix, cy - ih / 2, ix + iw, cy + ih / 2], ih * .28, fill=WHITE)
    d.polygon([(ix + iw * .38, cy - ih * .26), (ix + iw * .38, cy + ih * .26), (ix + iw * .68, cy)], fill=RED)
    d.text((ix + iw + px * 0.45 - l, cy - th / 2 - tp), t, font=f, fill=WHITE)
    return w


def fondo(W, H, ancho=True):
    """panorama escalado al ancho y cielo/suelo extendidos arriba y abajo."""
    p = Image.open(os.path.join(ART, "panorama.png")).convert("RGB")
    s = W / p.width
    p = p.resize((W, int(p.height * s)), Image.LANCZOS)
    p = p.filter(ImageFilter.UnsharpMask(2, 60, 2))
    im = Image.new("RGB", (W, H))
    oy = (H - p.height) // 2 if p.height < H else -(p.height - H) // 2
    if p.height < H:   # relleno: el mismo paisaje ampliado y desenfocado (solo se ve en TV)
        src = Image.open(os.path.join(ART, "panorama.png")).convert("RGB")
        k = H / src.height
        big = src.resize((int(src.width * k), H), Image.LANCZOS).filter(ImageFilter.GaussianBlur(28))
        big = ImageEnhance.Brightness(big).enhance(0.8)
        im.paste(big.crop(((big.width - W) // 2, 0, (big.width - W) // 2 + W, H)), (0, 0))
    im.paste(p, (0, oy))
    return im.convert("RGBA"), oy, p.height


def bloque_titulo(im, cx, y0, w, h, gap_frac=0.12):
    """título FE ANIMADA (FE en dorado) + fila con botón SUSCRÍBETE y lema, centrados en una caja w x h."""
    # oscurecer suave detrás del texto para que se lea
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([cx - w * .55, y0 - h * .05, cx + w * .55, y0 + h * 1.05], h * .3, fill=(40, 10, 50, 95))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(h * .18)))
    h1 = h * 0.56; h2 = h * (1 - 0.56 - gap_frac)
    f1 = F(BLACK, h1 * 1.25)
    sp = " "
    while bb(f1, NAME1 + sp + NAME2)[2] > w or bb(f1, NAME1 + sp + NAME2)[3] > h1:
        f1 = F(BLACK, f1.size - 2)
    wa = bb(f1, NAME1 + sp)[2] + f1.getlength(" ") * 0.2; wt = bb(f1, NAME1 + sp + NAME2)[2]
    x = cx - wt / 2; th = bb(f1, NAME1 + sp + NAME2)[3]
    glow_text(im, x, y0 + (h1 - th) / 2, NAME1, f1, GOLD)
    glow_text(im, x + wa, y0 + (h1 - th) / 2, NAME2, f1, WHITE)
    # fila 2: botón + lema
    px = h2 / 1.9
    f2 = F(BOLD, px * 0.92)
    def row(px, f2):
        fb = F(BLACK, px); bw = px * 1.35 + px * 1.2 + bb(fb, "SUSCRÍBETE")[2] + px * 0.9
        return bw + px * 0.8 + bb(f2, TAG)[2]
    while row(px, f2) > w:
        px -= 1; f2 = F(BOLD, px * 0.92)
    rw = row(px, f2); rx = cx - rw / 2; cy = y0 + h1 + h * gap_frac + h2 / 2
    bw = boton(im, rx, cy, px)
    l, tp, tw, tth = bb(f2, TAG)
    ImageDraw.Draw(im).text((rx + bw + px * 0.8 - l, cy - tth / 2 - tp), TAG, font=f2, fill=WHITE, stroke_width=max(2, int(px * .1)), stroke_fill=INK)


# ---------- YouTube: 2560x1440, zona segura (todas las pantallas) 1235x338 en el centro
SAFE = (662, 551, 1898, 889)


def portada_youtube():
    W, H = 2560, 1440
    im, oy, ph = fondo(W, H)
    x0, y0, x1, y1 = SAFE
    pad = 18
    bloque_titulo(im, W / 2, y0 + pad, x1 - x0 - 2 * pad, y1 - y0 - 2 * pad)
    im.convert("RGB").save(os.path.join(OUT, "portada_youtube.jpg"), quality=93)
    g = im.copy(); d = ImageDraw.Draw(g)
    d.rectangle(SAFE, outline=(0, 255, 120, 255), width=5)
    d.rectangle((0, 508, W, 931), outline=(255, 255, 0, 255), width=4)
    g.convert("RGB").resize((1280, 720)).save(os.path.join(OUT, "_guia_portada_youtube.jpg"), quality=85)
    im.crop(SAFE).convert("RGB").save(os.path.join(OUT, "_vista_celular_youtube.jpg"), quality=90)
    im.crop((0, 508, W, 931)).convert("RGB").save(os.path.join(OUT, "_vista_pc_youtube.jpg"), quality=90)


# ---------- Facebook: 1640x624 (en el celular se recortan los lados: el texto va en el centro)
def portada_facebook():
    W, H = 1640, 624
    im, oy, ph = fondo(W, H)
    bw, bh = 800, 225
    bloque_titulo(im, W / 2, (H - bh) / 2 - 10, bw, bh)
    im.convert("RGB").save(os.path.join(OUT, "portada_facebook.jpg"), quality=93)


# ---------- Facebook v2: en pantallas anchas (tableta horizontal, PC) Facebook recorta arriba y abajo;
# el bloque de texto va chico y en la franja central (y 235-390), que se ve en todas las vistas
def portada_facebook_v2():
    W, H = 1640, 624
    im, oy, ph = fondo(W, H)
    bw, bh = 620, 150
    bloque_titulo(im, W / 2, (H - bh) / 2 + 4, bw, bh)
    im.convert("RGB").save(os.path.join(OUT, "portada_facebook_v2.jpg"), quality=93)
    g = im.copy(); d = ImageDraw.Draw(g)
    d.rectangle((0, 180, W, 444), outline=(255, 255, 0, 255), width=4)      # franja de pantallas anchas
    d.rectangle((262, 0, W - 262, H), outline=(0, 255, 120, 255), width=4)   # recorte del celular
    g.convert("RGB").save(os.path.join(OUT, "_guia_portada_facebook.jpg"), quality=85)


# ---------- foto de perfil (1080x1080; se ve en círculo) con aro dorado
def perfil(src, out):
    p = Image.open(os.path.join(ART, src)).convert("RGBA").resize((1080, 1080), Image.LANCZOS)
    p = ImageEnhance.Color(p).enhance(1.08)
    d = ImageDraw.Draw(p)
    m = 14
    d.ellipse([m, m, 1080 - m, 1080 - m], outline=(255, 205, 90, 255), width=22)
    p.convert("RGB").save(os.path.join(OUT, out), quality=95)
    return p


def vista_perfiles(ims):
    S = Image.new("RGB", (1400, 460), (245, 245, 245))
    d = ImageDraw.Draw(S)
    for k, im in enumerate(ims):
        for j, sz in enumerate((300, 110, 48)):
            c = im.resize((sz, sz), Image.LANCZOS)
            mk = Image.new("L", (sz, sz), 0); ImageDraw.Draw(mk).ellipse([0, 0, sz - 1, sz - 1], fill=255)
            x = 40 + k * 700 + [0, 340, 480][j]; y = 60 + (300 - sz) // 2
            S.paste(c.convert("RGB"), (x, y), mk)
        d.text((40 + k * 700, 390), ["Opción 1 (recomendada)", "Opción 2"][k], font=F(BOLD, 34), fill=(40, 40, 40))
    S.save(os.path.join(OUT, "_vista_perfiles.png"))


# ---------- marca de agua de YouTube (150x150 mínimo; se sube en Personalización > Marca de agua)
def marca_agua():
    S = 600
    im = Image.new("RGBA", (S, S), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([10, 10, S - 10, S - 10], fill=RED, outline=WHITE, width=24)
    iw, ih = 230, 160; cx, cy = S / 2, S * 0.38
    d.rounded_rectangle([cx - iw / 2, cy - ih / 2, cx + iw / 2, cy + ih / 2], 44, fill=WHITE)
    d.polygon([(cx - 34, cy - 46), (cx - 34, cy + 46), (cx + 50, cy)], fill=RED)
    f = F(BLACK, 92)
    for t, yy in (("SUSCRÍ-", 0.62), ("BETE", 0.79)):
        l, tp, tw, th = bb(f, t)
        d.text((cx - tw / 2 - l, S * yy - th / 2 - tp), t, font=f, fill=WHITE)
    im.save(os.path.join(OUT, "marca_agua_youtube.png"))


if __name__ == "__main__":
    portada_youtube()
    portada_facebook()
    portada_facebook_v2()
    a = perfil("perfil_b.png", "perfil_fe_animada.png")
    b = perfil("perfil_a.png", "perfil_alternativo.png")
    vista_perfiles([a, b])
    marca_agua()
    print("ok")
