"""Marca del canal de novelas: portada de YouTube 2560x1440, vista en celular y foto de perfil.
Uso: PY make_marca.py "SEGUNDA" "OPORTUNIDAD" "Historias que cambian una vida" segunda
"""
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "salida"); os.makedirs(OUT, exist_ok=True)
PF = os.path.join(HERE, "fonts", "Playfair.ttf")
PFI = os.path.join(HERE, "fonts", "PlayfairItalic.ttf")
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
GOLD = (244, 196, 98)
CREAM = (255, 246, 228)

def font(path, size, var=None):
    f = ImageFont.truetype(path, size)
    if var: f.set_variation_by_name(var)
    return f

def shadow_text(base, xy, txt, f, fill, blur=10, off=(0, 6), alpha=170, anchor="la", spacing=0):
    sh = Image.new("RGBA", base.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).text((xy[0] + off[0], xy[1] + off[1]), txt, font=f, fill=(0, 0, 0, alpha), anchor=anchor)
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(blur)))
    ImageDraw.Draw(base).text(xy, txt, font=f, fill=fill, anchor=anchor)

def cover(src, w, h):
    s = max(w / src.width, h / src.height)
    im = src.resize((int(src.width * s + 0.5), int(src.height * s + 0.5)), Image.LANCZOS)
    x, y = (im.width - w) // 2, (im.height - h) // 2
    return im.crop((x, y, x + w, y + h))

def banner(l1, l2, tag, key):
    W, H = 2560, 1440
    src = Image.open(os.path.join(HERE, "escena.png")).convert("RGB")
    sc = cover(src, W, H)
    SH = 240  # corre la escena a la derecha para dejar sitio al título
    ext = sc.crop((0, 0, SH * 2, H)).transpose(Image.FLIP_LEFT_RIGHT).filter(ImageFilter.GaussianBlur(30))
    im = Image.new("RGB", (W, H)); im.paste(ext, (0, 0)); im.paste(sc.crop((0, 0, W - SH, H)), (SH, 0))
    im = ImageEnhance.Contrast(im).enhance(1.05).convert("RGBA")
    # degradado oscuro a la izquierda para el título
    g = Image.new("L", (W, 1))
    for x in range(W):
        k = max(0.0, 1 - x / 1750)
        g.putpixel((x, 0), int(225 * k ** 1.2))
    g = g.resize((W, H))
    dark = Image.new("RGBA", (W, H), (18, 10, 24, 255)); dark.putalpha(g)
    im.alpha_composite(dark)
    # zona segura del celular: x 507–2053, y 508–931
    x0 = 560
    f1 = font(PF, 84, "SemiBold"); f2 = font(PF, 124 if len(l2) > 8 else 150, "Black")
    shadow_text(im, (x0, 535), l1, f1, CREAM)
    shadow_text(im, (x0 - 4, 620), l2, f2, GOLD)
    w2 = f2.getbbox(l2)[2]
    d = ImageDraw.Draw(im)
    d.line([x0, 795, x0 + min(w2, 760), 795], fill=GOLD + (230,), width=4)
    shadow_text(im, (x0, 812), tag, font(PFI, 44, "Medium Italic"), CREAM, blur=6, off=(0, 3))
    shadow_text(im, (x0, 990), "Nuevo capítulo cada semana", font(INTER, 40), (235, 225, 210), blur=6, off=(0, 3))
    im = im.convert("RGB")
    im.save(os.path.join(OUT, f"portada_{key}.jpg"), quality=92)
    # vista celular (solo la zona segura)
    im.crop((507, 508, 2053, 931)).save(os.path.join(OUT, f"_celular_{key}.jpg"), quality=88)
    return im

def perfil(l1, l2, key):
    S = 800
    src = Image.open(os.path.join(HERE, "escena.png")).convert("RGB")
    # recorte de la madre y el hijo
    c = src.crop((1080, 160, 2480, 1520 - 40))
    c = cover(c, S, S)
    c = ImageEnhance.Brightness(c).enhance(0.8).convert("RGBA")
    grad = Image.new("L", (1, S))
    for y in range(S): grad.putpixel((0, y), int(230 * max(0, (y - S * 0.45) / (S * 0.55)) ** 1.2))
    dark = Image.new("RGBA", (S, S), (18, 10, 24, 255)); dark.putalpha(grad.resize((S, S)))
    c.alpha_composite(dark)
    fa = font(PF, 58, "Black") if len(l2) > 9 else font(PF, 92, "Black")
    shadow_text(c, (S // 2, 600), l1, font(PF, 52, "SemiBold"), CREAM, anchor="mm")
    shadow_text(c, (S // 2, 680), l2, fa, GOLD, anchor="mm")
    m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse([0, 0, S - 1, S - 1], fill=255)
    out = Image.new("RGBA", (S, S), (0, 0, 0, 0)); out.paste(c, (0, 0), m)
    ImageDraw.Draw(out).ellipse([6, 6, S - 7, S - 7], outline=GOLD + (255,), width=12)
    out.save(os.path.join(OUT, f"perfil_{key}.png"))
    return out

if __name__ == "__main__":
    l1, l2, tag, key = sys.argv[1:5]
    banner(l1, l2, tag, key)
    perfil(l1, l2, key)
    print("ok", key)
