# Miniaturas de "Jesús te habla #1": vertical 1080x1920 (Instagram/TikTok/Facebook/portada) y YouTube 1280x720.
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
FB = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
V2 = os.environ.get("V2") == "1"   # V2=1: versión 2 (rostro con lágrimas que señala)
OUT = os.path.join(HERE, "v2" if V2 else "", "mini"); os.makedirs(OUT, exist_ok=True)
FACE = Image.open(os.path.join(HERE, "v2/img/intro.png" if V2 else "img/opcion_8.png")).convert("RGB")
RED, YEL, WHITE = (225, 30, 40), (255, 214, 0), (255, 255, 255)


def cover(im, w, h, cy=0.4):
    s = max(w / im.width, h / im.height); im = im.resize((int(im.width * s) + 1, int(im.height * s) + 1), Image.LANCZOS)
    x = (im.width - w) // 2; y = int((im.height - h) * cy)
    return im.crop((x, y, x + w, y + h))


def text_line(d, cx, y, parts, font, stroke=8):
    total = sum(d.textlength(t, font=font) for t, _ in parts)
    x = cx - total / 2
    for t, col in parts:
        d.text((x, y), t, font=font, fill=col, stroke_width=stroke, stroke_fill=(0, 0, 0))
        x += d.textlength(t, font=font)


def box(d, cx, y, text, font, fill, fg, pad=(36, 18)):
    w = d.textlength(text, font=font) + pad[0] * 2; h = font.size + pad[1] * 2 + 6
    d.rounded_rectangle((cx - w / 2, y, cx + w / 2, y + h), 22, fill=fill)
    d.text((cx - w / 2 + pad[0], y + pad[1]), text, font=font, fill=fg)


def vertical():
    im = cover(FACE, 1080, 1920, 0.2)
    g = Image.new("L", (1, 1920)); [g.putpixel((0, y), int(max(0, (y - 1000) / 920) * 230)) for y in range(1920)]
    im.paste((0, 0, 0), (0, 0, 1080, 1920), g.resize((1080, 1920)))
    d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(FB, 96); f2 = ImageFont.truetype(FB, 74)
    text_line(d, 540, 1230, [("SI ESTE VIDEO", WHITE)], f1)
    text_line(d, 540, 1345, [("LLEGÓ A TI ", WHITE), ("HOY…", RED)], f1)
    box(d, 540, 1500, "NO ES CASUALIDAD", f2, YEL, (20, 20, 20))
    text_line(d, 540, 1680, [("JESÚS TE HABLA", WHITE)], ImageFont.truetype(FB, 56), 6)
    im.save(os.path.join(OUT, "mini_vertical.jpg"), quality=92)


def youtube():
    im = Image.new("RGB", (1280, 720), (18, 12, 8))
    face = cover(FACE, 620, 720, 0.18)
    im.paste(face, (660, 0))
    g = Image.new("L", (200, 720)); [g.putpixel((x, y), int(255 * (1 - x / 199))) for x in range(200) for y in range(0, 720, 1)]
    im.paste((18, 12, 8), (660, 0, 860, 720), g)
    d = ImageDraw.Draw(im)
    f1 = ImageFont.truetype(FB, 80); f2 = ImageFont.truetype(FB, 60)
    d.text((50, 150), "SI ESTE VIDEO", font=f1, fill=WHITE, stroke_width=6, stroke_fill=(0, 0, 0))
    d.text((50, 250), "LLEGÓ A TI", font=f1, fill=WHITE, stroke_width=6, stroke_fill=(0, 0, 0))
    d.text((50, 350), "HOY…", font=f1, fill=RED, stroke_width=6, stroke_fill=(0, 0, 0))
    w = d.textlength("NO ES CASUALIDAD", font=f2) + 60
    d.rounded_rectangle((50, 490, 50 + w, 490 + 96), 20, fill=YEL)
    d.text((80, 504), "NO ES CASUALIDAD", font=f2, fill=(20, 20, 20))
    im.save(os.path.join(OUT, "mini_youtube.jpg"), quality=92)


vertical(); youtube(); print("ok", OUT)
