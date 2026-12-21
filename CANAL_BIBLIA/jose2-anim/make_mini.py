# Miniaturas de "José, parte 2" -> salida/mini_youtube.jpg (1280x720), mini_vertical.jpg, mini_instagram.jpg
import os, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "ESPANOL", "_dinero"))
from kit import BLACK  # noqa
L1, L2, BOX, IMG = "Despertó a medianoche…", "¡Y TUVO QUE HUIR!", "José, parte 2", "1.png"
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
    bx, by = (W - bw) // 2, int(H * (0.80 if H > W else 0.78))
    sh = Image.new("RGBA", (W, H), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([bx + 8, by + 12, bx + bw + 8, by + bh + 12], bh // 3, fill=(0, 0, 0, 150))
    im = Image.alpha_composite(im, sh.filter(ImageFilter.GaussianBlur(6))); d = ImageDraw.Draw(im)
    d.rounded_rectangle([bx, by, bx + bw, by + bh], bh // 3, fill=YEL, outline=INK, width=4)
    d.text((bx + (bw - fb.getlength(BOX)) / 2, by + (bh - fb.size) / 2 - fb.size * 0.08), BOX, font=fb, fill=INK)
    im.convert("RGB").save(os.path.join(HERE, "salida", out), quality=92)


make(1080, 1920, "mini_vertical.jpg", top_frac=0.24)
make(1080, 1350, "mini_instagram.jpg", top_frac=0.28, yf=0.1)
make(1280, 720, "mini_youtube.jpg", top_frac=0.40, yf=0.5)
print("ok")


def make_yt(out="mini_youtube.jpg", img="3.png"):
    W, H = 1280, 720
    bg = Image.open(os.path.join(HERE, "img", img)).convert("RGB").resize((1286, 720), Image.LANCZOS).crop((3, 0, 1283, 720))
    im = bg.convert("RGBA")
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for y in range(H):
        k = (y - H * 0.50) / (H * 0.22)
        gd.line([(0, y), (W, y)], fill=(28, 14, 8, int(240 * max(0, min(1, k)))))
    im = Image.alpha_composite(im, g); d = ImageDraw.Draw(im)
    f1, f2 = fit(L1, 66, W * 0.86), fit(L2, 112, W * 0.94)
    y = H - 40 - f2.size - f1.size * 1.15
    for t, f, c in ((L1, f1, CREAM), (L2, f2, RED)):
        d.text(((W - f.getlength(t)) / 2, y), t, font=f, fill=c, stroke_width=max(4, f.size // 14), stroke_fill=INK)
        y += int(f.size * 1.12)
    fb = fit(BOX, 44, 500); bw, bh = int(fb.getlength(BOX) + 50), 70
    d.rounded_rectangle([28, 26, 28 + bw, 26 + bh], 22, fill=YEL, outline=INK, width=4)
    d.text((28 + 25, 26 + (bh - fb.size) / 2 - 4), BOX, font=fb, fill=INK)
    im.convert("RGB").save(os.path.join(HERE, "salida", out), quality=92)


make_yt()
make(1080, 1920, "mini_vertical.jpg", img="3.png", top_frac=0.24)
print("ok2")
