# Miniaturas de "Los doce elegidos".
# Uso: PY make_mini.py -> out/mini_vertical.jpg (1080x1920), out/mini_youtube.jpg (1280x720), out/mini_instagram.jpg (1080x1350)
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "ESPANOL", "_dinero"))
from kit import BLACK  # noqa
L1, L2, BOX, IMG = "Jesús ya lo sabía…", "¡UN TRAIDOR!", "La vida de Jesús · Cap. 2", "1.png"
CREAM, RED, YEL, INK = (255, 246, 228), (230, 52, 40), (255, 205, 40), (24, 16, 10)


def fit(t, size, maxw):
    f = ImageFont.truetype(BLACK, size)
    while f.getlength(t) > maxw:
        f = ImageFont.truetype(BLACK, f.size - 4)
    return f


def make(W, H, out, img=IMG, top_frac=0.30, yf=0.5):
    bg = Image.open(os.path.join(HERE, "img", img)).convert("RGB")
    s = max(W / bg.width, H / bg.height); bg = bg.resize((int(bg.width * s), int(bg.height * s)), Image.LANCZOS)
    x0, y0 = (bg.width - W) // 2, int((bg.height - H) * yf)
    bg = bg.crop((x0, y0, x0 + W, y0 + H))
    im = bg.convert("RGBA")
    # degradado oscuro arriba para el título
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    th = int(H * top_frac)
    for y in range(int(th * 1.5)):
        a = 235 if y < th * 0.75 else int(235 * (1 - (y - th * 0.75) / (th * 0.75)))
        gd.line([(0, y), (W, y)], fill=(28, 14, 8, max(a, 0)))
    im = Image.alpha_composite(im, g); d = ImageDraw.Draw(im)
    f1 = fit(L1, int(H * 0.055 if H > W else H * 0.10), W * 0.86)
    f2 = fit(L2, int(H * 0.085 if H > W else H * 0.15), W * 0.92)
    y = int(th * 0.12)
    for t, f, c in ((L1, f1, CREAM), (L2, f2, RED)):
        d.text(((W - f.getlength(t)) / 2, y), t, font=f, fill=c, stroke_width=max(4, f.size // 14), stroke_fill=INK)
        y += int(f.size * 1.12)
    # caja amarilla abajo
    fb = fit(BOX, int(min(W, H) * 0.062), W * 0.7)
    bw, bh = int(fb.getlength(BOX) + fb.size * 1.4), int(fb.size * 1.7)
    bx, by = (W - bw) // 2, int(H * (0.665 if H == 1920 else 0.80 if H > W else 0.78))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([bx + 8, by + 12, bx + bw + 8, by + bh + 12], bh // 3, fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
    d.rounded_rectangle([bx, by, bx + bw, by + bh], bh // 3, fill=YEL, outline=INK, width=4)
    d.text((bx + (bw - fb.getlength(BOX)) / 2, by + (bh - fb.size) / 2 - fb.size * 0.08), BOX, font=fb, fill=INK)
    im.convert("RGB").save(os.path.join(HERE, "out", out), quality=92)


make(1080, 1920, "mini_vertical.jpg", top_frac=0.24)
make(1080, 1350, "mini_instagram.jpg", top_frac=0.28, yf=0.1)


def yt():   # horizontal: texto a la izquierda, Jesús y el pan a la derecha
    W, H = 1280, 720
    src = Image.open(os.path.join(HERE, "img", IMG)).convert("RGB")
    bg = src.resize((W, int(src.height * W / src.width)), Image.LANCZOS).crop((0, 500, W, 1220)).filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v * .45)).convert("RGBA")
    w = 640; p = src.resize((w, int(src.height * w / src.width)), Image.LANCZOS); y = int(p.height * .19); p = p.crop((0, y, w, y + H)).convert("RGBA")
    m = Image.new("L", (w, H), 255); d = ImageDraw.Draw(m)
    for x in range(110): d.line([(x, 0), (x, H)], fill=int(255 * x / 110))
    bg.paste(p, (W - w, 0), m); d = ImageDraw.Draw(bg); y = 90
    for t, c, sz in (("ÉL YA", CREAM, 124), ("LO SABÍA…", CREAM, 110), ("¡UN", RED, 128), ("TRAIDOR!", RED, 128)):
        f = fit(t, sz, 640); d.text((40, y), t, font=f, fill=c, stroke_width=max(5, f.size // 13), stroke_fill=INK); y += int(f.size * 1.13)
    f = fit(BOX, 40, 560); d.rounded_rectangle([40, 610, 40 + f.getlength(BOX) + 48, 676], 20, fill=YEL, outline=INK, width=4); d.text((64, 618), BOX, font=f, fill=INK)
    bg.convert("RGB").save(os.path.join(HERE, "out", "mini_youtube.jpg"), quality=92)


yt()
print("ok")
