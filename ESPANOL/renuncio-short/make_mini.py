# Miniaturas: vertical 1080x1920 (portada de redes) y YouTube 1280x720.
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
FB = "/usr/share/fonts/opentype/inter/Inter-Black.otf"
if not os.path.exists(FB):
    FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
OUT = os.path.join(HERE, "mini"); os.makedirs(OUT, exist_ok=True)
src = Image.open(os.path.join(HERE, "img", "2.png")).convert("RGB")
src = ImageEnhance.Color(src).enhance(1.15)


def outlined(d, xy, t, f, fill, ow=10):
    d.text(xy, t, font=f, fill=fill, stroke_width=ow, stroke_fill=(20, 15, 25))


def fit(d, t, size, maxw):
    f = ImageFont.truetype(FB, size)
    while d.textlength(t, font=f) > maxw:
        size -= 4; f = ImageFont.truetype(FB, size)
    return f


def vertical():
    im = src.resize((1080, int(src.height * 1080 / src.width)), Image.LANCZOS).crop((0, 0, 1080, 1920))
    d = ImageDraw.Draw(im)
    # título arriba (bajado a zona segura)
    for t, y, col, s in [("MI BILLETERA", 250, (255, 255, 255), 120), ("¡RENUNCIÓ!", 390, (235, 35, 45), 170)]:
        f = fit(d, t, s, 940); w = d.textlength(t, font=f)
        outlined(d, ((1080 - w) / 2, y), t, f, col, 12)
    # caja amarilla abajo
    t = "S/ 4.160 AL AÑO EN DELIVERY"
    f = fit(d, t, 64, 880); w = d.textlength(t, font=f)
    d.rounded_rectangle((60, 1430, 1020, 1560), 28, fill=(255, 205, 40), outline=(20, 15, 25), width=8)
    d.text(((1080 - w) / 2, 1458), t, font=f, fill=(20, 15, 25))
    im.save(os.path.join(OUT, "mini_vertical.jpg"), quality=92)


def youtube():
    bg = src.resize((1280, int(src.height * 1280 / src.width)), Image.LANCZOS)
    bg = bg.crop((0, 520, 1280, 1240)).filter(ImageFilter.GaussianBlur(3))
    bg = ImageEnhance.Brightness(bg).enhance(0.75)
    fg = src.resize((int(src.width * 720 / src.height * 1.0), 720), Image.LANCZOS)
    bg.paste(fg, (1280 - fg.width - 20, 0))
    d = ImageDraw.Draw(bg)
    for t, y, col, s in [("MI BILLETERA", 150, (255, 255, 255), 96), ("¡RENUNCIÓ!", 270, (235, 35, 45), 128)]:
        f = fit(d, t, s, 820)
        outlined(d, (50, y), t, f, col, 10)
    t = "S/ 4.160 AL AÑO"
    f = fit(d, t, 64, 600)
    d.rounded_rectangle((50, 470, 70 + d.textlength(t, font=f) + 40, 580), 24, fill=(255, 205, 40), outline=(20, 15, 25), width=7)
    d.text((80, 488), t, font=f, fill=(20, 15, 25))
    bg.save(os.path.join(OUT, "mini_youtube.jpg"), quality=92)


vertical(); youtube(); print("ok")
