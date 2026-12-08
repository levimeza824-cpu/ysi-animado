"""Marca 'Leyendas de Medianoche' (terror + paranormal + misterio): noche de luna llena, casa embrujada en la colina,
fantasmita con carita, murciélagos, niebla y ojos en la oscuridad. Miedo "de cuento", sin sangre (apto para anuncios).
Salidas en salida/: perfil.png 800x800 · portada_youtube.jpg 2560x1440 · portada_facebook.jpg 1640x624 ·
marca_agua_suscribete.png 300x300 · _guia_portada_youtube.jpg (zona segura marcada).
Uso: PY make_marca_misterio.py"""
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "_kit", "herramientas"))
from caritas import face
FD = os.path.join(HERE, "fonts")
SPOOK = lambda px: ImageFont.truetype(os.path.join(FD, "Creepster-Regular.ttf"), px)
SERIF = lambda px: ImageFont.truetype(os.path.join(FD, "Lora-Bold.ttf"), px)
BLACKF = lambda px: ImageFont.truetype(os.path.join(FD, "ArchivoBlack-Regular.ttf"), px)
OUT = os.path.join(HERE, "salida"); os.makedirs(OUT, exist_ok=True)
INK = (20, 12, 30, 255); GREEN = (150, 255, 120, 255); PURPLE = (120, 60, 200, 255); WIN = (255, 210, 90, 255)


def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))


def sky(w, h):
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    top, mid, bot = (10, 12, 40), (40, 26, 90), (90, 50, 130)
    for y in range(h):
        t = y / h
        c = lerp(top, mid, t / .6) if t < .6 else lerp(mid, bot, (t - .6) / .4)
        d.line([(0, y), (w, y)], fill=c + (255,))
    rnd = random.Random(7)
    for _ in range(int(w * h / 9000)):
        x, y, r = rnd.uniform(0, w), rnd.uniform(0, h * .7), rnd.choice((1, 1, 2, 2, 3))
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 255, 230, rnd.randint(120, 255)))
    return im


def moon(im, cx, cy, r):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for k in range(12, 0, -1):
        rr = r * (1 + k * .16); d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(230, 255, 200, 14))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * .25)))
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 250, 215, 255))
    for dx, dy, cr in ((-.35, -.2, .18), (.25, .3, .13), (.3, -.35, .09), (-.1, .45, .08)):
        d.ellipse([cx + dx * r - cr * r, cy + dy * r - cr * r, cx + dx * r + cr * r, cy + dy * r + cr * r], fill=(220, 228, 190, 255))


def bat(d, x, y, s):
    pts = [(x, y), (x - s * .5, y - s * .35), (x - s, y - s * .1), (x - s * .8, y + s * .05), (x - s * .55, y - s * .02),
           (x - s * .35, y + s * .15), (x, y + s * .05), (x + s * .35, y + s * .15), (x + s * .55, y - s * .02),
           (x + s * .8, y + s * .05), (x + s, y - s * .1), (x + s * .5, y - s * .35)]
    d.polygon(pts, fill=INK)
    d.ellipse([x - s * .13, y - s * .12, x + s * .13, y + s * .14], fill=INK)


def hill(im, w, h, base, peak_x, peak_h, col):
    d = ImageDraw.Draw(im)
    pts = [(0, h)]
    for x in range(0, w + 20, 20):
        y = base - peak_h * math.exp(-((x - peak_x) / (w * .22)) ** 2) - 18 * math.sin(x / 90)
        pts.append((x, y))
    pts.append((w, h)); d.polygon(pts, fill=col)


def house(im, cx, by, s):
    """casa embrujada: cuerpo, torre, techos chuecos, ventanas encendidas"""
    d = ImageDraw.Draw(im)
    lw = max(2, int(s * .012))
    d.rectangle([cx - s * .45, by - s * .55, cx + s * .35, by], fill=(40, 26, 60, 255), outline=INK, width=lw)
    d.polygon([(cx - s * .55, by - s * .52), (cx - s * .02, by - s * .95), (cx + s * .45, by - s * .5)], fill=(25, 15, 40, 255))
    d.rectangle([cx + s * .2, by - s * .95, cx + s * .48, by], fill=(48, 30, 70, 255), outline=INK, width=lw)
    d.polygon([(cx + s * .14, by - s * .93), (cx + s * .36, by - s * 1.35), (cx + s * .54, by - s * .9)], fill=(25, 15, 40, 255))
    d.line([(cx + s * .36, by - s * 1.35), (cx + s * .4, by - s * 1.48)], fill=INK, width=lw)
    for wx, wy, ww, wh in ((-.33, -.38, .14, .16), (-.08, -.38, .14, .16), (.27, -.75, .13, .17), (.27, -.42, .13, .16), (-.3, -.62, .1, .1)):
        x0, y0 = cx + wx * s, by + wy * s
        d.rectangle([x0, y0, x0 + ww * s, y0 + wh * s], fill=WIN, outline=INK, width=lw)
        d.line([(x0 + ww * s / 2, y0), (x0 + ww * s / 2, y0 + wh * s)], fill=INK, width=lw)
        d.line([(x0, y0 + wh * s / 2), (x0 + ww * s, y0 + wh * s / 2)], fill=INK, width=lw)
    d.rectangle([cx - s * .25, by - s * .2, cx - s * .1, by], fill=(20, 10, 25, 255))


def tree(im, x, by, s):
    d = ImageDraw.Draw(im); lw = int(s * .06)
    d.line([(x, by), (x + s * .05, by - s * .6)], fill=INK, width=lw)
    for ex, ey, w in ((-.35, -.95, .6), (.4, -1.0, .6), (-.2, -.7, .5), (.3, -.75, .45), (.05, -1.1, .5)):
        d.line([(x + s * .05, by - s * .55), (x + ex * s, by + ey * s)], fill=INK, width=int(lw * w))


def fog(im, y, h, alpha=70, seed=3):
    w = im.size[0]
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g); rnd = random.Random(seed)
    for _ in range(int(w / 60)):
        x = rnd.uniform(-100, w); rw = rnd.uniform(160, 420); yy = y + rnd.uniform(-h * .3, h * .3)
        d.ellipse([x, yy - h * .25, x + rw, yy + h * .25], fill=(220, 220, 255, alpha))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(h * .25)))


def eyes(im, pts, r):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for x, y in pts:
        for ex in (x - r * 1.4, x + r * 1.4):
            d.ellipse([ex - r * 2, y - r * 2, ex + r * 2, y + r * 2], fill=(255, 230, 80, 60))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r)))
    d = ImageDraw.Draw(im)
    for x, y in pts:
        for ex in (x - r * 1.4, x + r * 1.4):
            d.ellipse([ex - r, y - r * .6, ex + r, y + r * .6], fill=(255, 235, 90, 255))
            d.ellipse([ex - r * .2, y - r * .55, ex + r * .2, y + r * .55], fill=INK)


def ghost(size, expr="susto"):
    w, h = size, int(size * 1.25)
    m = Image.new("L", (w, h), 0); md = ImageDraw.Draw(m)
    md.ellipse([w * .12, h * .06, w * .88, h * .06 + w * .76], fill=255)
    md.rectangle([w * .12, h * .06 + w * .38, w * .88, h * .8], fill=255)
    for k in range(4):
        x0 = w * .12 + k * w * .19
        md.ellipse([x0, h * .72, x0 + w * .19, h * .9], fill=255)
    md.ellipse([w * .02, h * .48, w * .22, h * .6], fill=255)
    md.ellipse([w * .78, h * .44, w * .98, h * .56], fill=255)
    lw = max(3, int(w * .03)) | 1
    ol = m.filter(ImageFilter.MaxFilter(lw * 2 + 1))
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    im.paste(Image.new("RGBA", (w, h), INK), (0, 0), ol)
    im.paste(Image.new("RGBA", (w, h), (250, 250, 255, 255)), (0, 0), m)
    d = ImageDraw.Draw(im)
    for x in (.3, .7):
        d.ellipse([w * x - w * .07, h * .5, w * x + w * .07, h * .55], fill=(255, 170, 190, 200))
    im = face(im, expr, .5, .38, .5)
    glow = Image.new("RGBA", (int(w * 1.4), int(h * 1.3)), (0, 0, 0, 0))
    a = im.split()[3].point(lambda v: 90 if v else 0)
    gl = Image.new("RGBA", im.size, (200, 255, 200, 0)); gl.putalpha(a)
    glow.paste(gl, (int(w * .2), int(h * .15)), gl)
    glow = glow.filter(ImageFilter.GaussianBlur(w * .06))
    glow.alpha_composite(im, (int(w * .2), int(h * .15)))
    return glow


def title(im, text, cx, cy, px, sub=None, subpx=None):
    f = SPOOK(px); d = ImageDraw.Draw(im)
    lines = text.split("\n"); lh = px * 1.0
    y0 = cy - lh * len(lines) / 2
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for i, ln in enumerate(lines):
        tw = f.getlength(ln); gd.text((cx - tw / 2, y0 + i * lh), ln, font=f, fill=(120, 255, 110, 200))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(px * .12)))
    for i, ln in enumerate(lines):
        tw = f.getlength(ln)
        d.text((cx - tw / 2, y0 + i * lh), ln, font=f, fill=GREEN, stroke_width=max(4, px // 14), stroke_fill=INK)
    if sub:
        fs = SERIF(subpx); tw = fs.getlength(sub)
        y = y0 + lh * len(lines) + subpx * .35
        d.rounded_rectangle([cx - tw / 2 - subpx * .7, y - subpx * .2, cx + tw / 2 + subpx * .7, y + subpx * 1.3], subpx * .7, fill=(20, 12, 30, 210), outline=(150, 255, 120, 255), width=max(2, subpx // 12))
        d.text((cx - tw / 2, y), sub, font=fs, fill=(255, 255, 255, 255))


def scene(w, h, moon_xy, moon_r, house_xy, house_s, ghost_xy, ghost_s, seed=1, bats=True):
    im = sky(w, h)
    moon(im, *moon_xy, moon_r)
    hill(im, w, h, h * .86, house_xy[0], h * .14, (30, 18, 50, 255))
    house(im, house_xy[0], house_xy[1], house_s)
    tree(im, house_xy[0] - house_s * 1.0, house_xy[1] + house_s * .05, house_s * .8)
    fog(im, h * .8, h * .18, 60, seed)
    hill(im, w, h, h * .97, w * .15, h * .06, (15, 8, 25, 255))
    eyes(im, [(w * .07, h * .9), (w * .9, h * .93)], max(5, h * .009))
    if bats:
        d = ImageDraw.Draw(im); rnd = random.Random(seed)
        for k in range(5):
            bat(d, moon_xy[0] + rnd.uniform(-moon_r * 1.6, moon_r * 1.6), moon_xy[1] + rnd.uniform(-moon_r * 1.1, moon_r * .9), moon_r * rnd.uniform(.16, .26))
    g = ghost(ghost_s)
    im.alpha_composite(g, (int(ghost_xy[0] - g.width / 2), int(ghost_xy[1] - g.height / 2)))
    fog(im, h * .95, h * .1, 50, seed + 5)
    return im


def perfil():
    W = 800
    im = sky(W, W)
    moon(im, 400, 330, 250)
    hill(im, W, W, 760, 400, 60, (30, 18, 50, 255))
    house(im, 560, 700, 170)
    fog(im, 720, 120, 60)
    g = ghost(380)
    im.alpha_composite(g, (int(330 - g.width / 2), int(420 - g.height / 2)))
    d = ImageDraw.Draw(im)
    bat(d, 620, 170, 50); bat(d, 690, 250, 36)
    im.convert("RGB").save(os.path.join(OUT, "perfil.png"))
    m = Image.new("L", (W, W), 0); ImageDraw.Draw(m).ellipse([0, 0, W, W], fill=255)
    v = Image.new("RGBA", (W, W), (255, 255, 255, 255)); v.paste(im, (0, 0), m)
    v.convert("RGB").save(os.path.join(OUT, "_vista_perfil.png"))


def portada_youtube():
    W, H = 2560, 1440
    im = scene(W, H, (2180, 560), 190, (760, 1160), 300, (370, 700), 230, seed=2)
    title(im, "LEYENDAS DE MEDIANOCHE", W / 2, 640, 150, "Terror · Paranormal · Misterio  —  ¿Qué pasaría si…?", 46)
    im.convert("RGB").save(os.path.join(OUT, "portada_youtube.jpg"), quality=92)
    gd = im.copy(); d = ImageDraw.Draw(gd)
    d.rectangle([507, 508, 2053, 931], outline=(255, 0, 0, 255), width=6)
    gd.convert("RGB").resize((1280, 720)).save(os.path.join(OUT, "_guia_portada_youtube.jpg"), quality=85)


def portada_facebook():
    W, H = 1640, 624
    im = scene(W, H, (1440, 170), 110, (1260, 540), 150, (300, 300), 150, seed=4)
    title(im, "LEYENDAS DE\nMEDIANOCHE", W * .55, 250, 120, "Terror · Paranormal · Misterio", 34)
    im.convert("RGB").save(os.path.join(OUT, "portada_facebook.jpg"), quality=92)


def marca_agua():
    W = 300
    im = Image.new("RGBA", (W, W), (0, 0, 0, 0))
    g = ghost(150, "feliz")
    im.alpha_composite(g, (int(W / 2 - g.width / 2), -10))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([14, 200, 286, 270], 35, fill=(220, 40, 60, 255), outline=(255, 255, 255, 255), width=5)
    f = BLACKF(27); t = "SUSCRÍBETE"
    d.text((W / 2 - f.getlength(t) / 2 + 22, 216), t, font=f, fill=(255, 255, 255, 255))
    bx, by = 42, 234
    d.pieslice([bx - 14, by - 16, bx + 14, by + 16], 180, 360, fill=(255, 255, 255, 255))
    d.rectangle([bx - 14, by, bx + 14, by + 8], fill=(255, 255, 255, 255))
    d.ellipse([bx - 4, by + 8, bx + 4, by + 16], fill=(255, 255, 255, 255))
    im.save(os.path.join(OUT, "marca_agua_suscribete.png"))


if __name__ == "__main__":
    perfil(); portada_youtube(); portada_facebook(); marca_agua()
    print("listo:", sorted(os.listdir(OUT)))
