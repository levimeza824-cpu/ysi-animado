"""Marca 'Bibliaventuras': paisaje de cuento al atardecer (arcoíris, arca con carita, paloma con olivo, colinas, palmeras).
Muy distinta a 'Dinero en 1 Minuto' (rayos de color + muñeco). Salidas en salida_bibliaventuras/:
perfil.png 800x800 · portada_youtube.jpg 2560x1440 · portada_facebook.jpg 1640x624 · marca_agua_suscribete.png 300x300.
Uso: PY make_marca_bibliaventuras.py"""
import os, sys, math, random
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "_kit", "herramientas"))
from caritas import face
FD = os.path.join(HERE, "fonts")
TITLE = lambda px: ImageFont.truetype(os.path.join(FD, "EricaOne-Regular.ttf"), px)
SERIF = lambda px: ImageFont.truetype(os.path.join(FD, "Lora-BoldItalic.ttf"), px)
SERIFB = lambda px: ImageFont.truetype(os.path.join(FD, "Lora-Bold.ttf"), px)
OUT = os.path.join(HERE, "salida_bibliaventuras"); os.makedirs(OUT, exist_ok=True)
INK = (62, 30, 20, 255); CREAM = (255, 248, 230, 255); RED = (214, 40, 40, 255); GOLD = (255, 200, 70, 255)

def lerp(a, b, t): return tuple(int(a[i] + (b[i] - a[i]) * t) for i in range(len(a)))

def sky(w, h, horizon):
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    stops = [(0, (36, 70, 140)), (.45, (120, 110, 190)), (.75, (250, 150, 120)), (1, (255, 210, 130))]
    for y in range(h):
        t = min(1, y / horizon)
        for i in range(len(stops) - 1):
            if stops[i][0] <= t <= stops[i + 1][0]:
                c = lerp(stops[i][1], stops[i + 1][1], (t - stops[i][0]) / (stops[i + 1][0] - stops[i][0])); break
        d.line([(0, y), (w, y)], fill=c + (255,))
    return im

def sun(im, cx, cy, r):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for k in range(10, 0, -1):
        rr = r * (1 + k * .18); d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(255, 230, 150, 18))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * .2)))
    ImageDraw.Draw(im).ellipse([cx - r, cy - r, cx + r, cy + r], fill=(255, 236, 170, 255))

def rainbow(im, cx, cy, r, band):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    cols = [(235, 70, 70), (250, 150, 60), (250, 220, 80), (90, 190, 110), (70, 150, 230), (140, 100, 200)]
    for i, c in enumerate(cols):
        rr = r - i * band; d.arc([cx - rr, cy - rr, cx + rr, cy + rr], 180, 360, fill=c + (200,), width=int(band) + 1)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(band * .15)))

def stars(im, n, box, seed=1):
    R = random.Random(seed); d = ImageDraw.Draw(im); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y, s = R.uniform(x0, x1), R.uniform(y0, y1), R.uniform(2, 5) * im.width / 1600
        d.ellipse([x - s, y - s, x + s, y + s], fill=(255, 250, 220, 200))

def cloud(im, cx, cy, s):
    d = ImageDraw.Draw(im)
    for dx, dy, r in [(-.9, .1, .45), (-.35, -.2, .6), (.3, -.1, .55), (.85, .15, .4)]:
        d.ellipse([cx + (dx - r) * s, cy + (dy - r) * s, cx + (dx + r) * s, cy + (dy + r) * s], fill=(255, 235, 235, 235))
    d.rounded_rectangle([cx - 1.25 * s, cy, cx + 1.2 * s, cy + .55 * s], .27 * s, fill=(255, 235, 235, 235))

def hills(im, base, layers, seed=2):
    R = random.Random(seed); d = ImageDraw.Draw(im); w, h = im.size
    for k, (col, amp, off) in enumerate(layers):
        ph = R.uniform(0, 6); pts = [(0, h)]
        for x in range(0, w + 20, 20):
            y = base + off + amp * math.sin(x / w * 2 * math.pi * (1.2 + k * .4) + ph) * .5 + amp * .5 * math.sin(x / w * 9 + ph * 2) * .3
            pts.append((x, y))
        pts.append((w, h)); d.polygon(pts, fill=col)

def sea(im, y0, x0, x1):
    d = ImageDraw.Draw(im); h = im.height
    d.rectangle([x0, y0, x1, h], fill=(60, 130, 200, 255))
    s = im.width / 1600
    for j in range(6):
        y = y0 + 18 * s + j * 26 * s
        for x in range(int(x0), int(x1), int(70 * s)):
            d.arc([x, y, x + 50 * s, y + 20 * s], 200, 340, fill=(200, 235, 255, 255), width=max(2, int(4 * s)))

def palm(im, x, by, s):
    d = ImageDraw.Draw(im); lw = max(3, int(9 * s))
    pts = [(x + math.sin(t / 10) * 30 * s, by - t * 22 * s) for t in range(11)]
    d.line(pts, fill=(120, 75, 40, 255), width=int(26 * s))
    tx, ty = pts[-1]
    for a in (-160, -125, -90, -55, -20, 200, 240):
        r = math.radians(a); ex, ey = tx + math.cos(r) * 150 * s, ty + math.sin(r) * 70 * s + 60 * s
        d.line([(tx, ty), ((tx + ex) / 2, ty + math.sin(r) * 60 * s - 10 * s), (ex, ey)], fill=(40, 130, 70, 255), width=lw * 2, joint="curve")
    d.ellipse([tx - 14 * s, ty - 4 * s, tx + 14 * s, ty + 24 * s], fill=(110, 70, 35, 255))

def flores(im, box, n, seed=7):
    R = random.Random(seed); d = ImageDraw.Draw(im); x0, y0, x1, y1 = box; k = im.width / 2560
    for _ in range(n):
        x, y = R.uniform(x0, x1), R.uniform(y0, y1); r = R.uniform(7, 13) * k * (0.6 + (y - y0) / (y1 - y0))
        c = R.choice([(255, 240, 120), (255, 160, 190), (255, 255, 255), (200, 170, 255)])
        for a in range(5):
            t = a * 2 * math.pi / 5; d.ellipse([x + math.cos(t) * r - r * .6, y + math.sin(t) * r - r * .6, x + math.cos(t) * r + r * .6, y + math.sin(t) * r + r * .6], fill=c + (255,))
        d.ellipse([x - r * .45, y - r * .45, x + r * .45, y + r * .45], fill=(250, 180, 50, 255))

def ark(w, expr="feliz"):
    """Arca de Noé con carita (la mascota). Devuelve RGBA w x 0.62w."""
    S = 3; W, H = w * S, int(w * .62) * S; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    lw = max(3, int(W * .012))
    # casita
    d.rectangle([W * .28, H * .18, W * .72, H * .52], fill=(240, 190, 110, 255), outline=INK, width=lw)
    d.polygon([(W * .24, H * .2), (W * .5, H * .0 + lw), (W * .76, H * .2)], fill=(200, 70, 50, 255), outline=INK, width=lw)
    d.rectangle([W * .62, H * .26, W * .69, H * .36], fill=(90, 160, 220, 255), outline=INK, width=lw // 2)
    # casco
    d.polygon([(W * .02, H * .45), (W * .98, H * .45), (W * .86, H * .97), (W * .14, H * .97)], fill=(150, 85, 45, 255), outline=INK, width=lw)
    for j in range(1, 4):
        y = H * (.45 + j * .13); d.line([(W * (.02 + j * .04), y), (W * (.98 - j * .04), y)], fill=(110, 60, 30, 255), width=lw // 2)
    im = im.resize((w, int(w * .62)), Image.LANCZOS)
    im = face(im, expr, .5, .66, .34)
    # jirafa asomada (cuello + cabeza) en la casita
    d = ImageDraw.Draw(im); lw2 = max(2, w // 220)
    d.rounded_rectangle([w * .34, im.height * .02, w * .39, im.height * .3], w * .02, fill=(250, 200, 80, 255), outline=INK, width=lw2)
    d.ellipse([w * .31, -w * .005, w * .41, im.height * .09], fill=(250, 200, 80, 255), outline=INK, width=lw2)
    for sx, sy in [(.355, .12), (.37, .2), (.355, .26)]:
        d.ellipse([w * sx - w * .008, im.height * sy - w * .008, w * sx + w * .008, im.height * sy + w * .008], fill=(190, 110, 40, 255))
    d.ellipse([w * .34, im.height * .02, w * .355, im.height * .045], fill=INK)
    return im

def dove(w):
    S = 3; W = w * S; H = int(w * .7) * S; im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lw = max(3, W // 70)
    d.ellipse([W * .2, H * .38, W * .75, H * .72], fill=CREAM, outline=INK, width=lw)            # cuerpo
    d.ellipse([W * .62, H * .3, W * .88, H * .56], fill=CREAM, outline=INK, width=lw)            # cabeza
    d.polygon([(W * .86, H * .4), (W * 1.0, H * .45), (W * .86, H * .5)], fill=(250, 170, 60, 255), outline=INK, width=lw // 2)
    d.ellipse([W * .76, H * .37, W * .8, H * .42], fill=INK)
    d.polygon([(W * .22, H * .5), (W * .0, H * .38), (W * .05, H * .62)], fill=CREAM, outline=INK, width=lw)   # cola
    d.polygon([(W * .35, H * .48), (W * .5, H * .0), (W * .62, H * .48)], fill=(255, 255, 255, 255), outline=INK, width=lw)  # ala
    d.line([(W * .95, H * .47), (W * .9, H * .85)], fill=(70, 120, 50, 255), width=lw)        # ramita de olivo
    for k in range(3):
        y = H * (.58 + k * .1); d.ellipse([W * .82, y, W * .9, y + H * .07], fill=(110, 170, 70, 255), outline=INK, width=lw // 2)
        d.ellipse([W * .93, y + H * .03, W * 1.0, y + H * .1], fill=(110, 170, 70, 255), outline=INK, width=lw // 2)
    return im.resize((w, int(w * .7)), Image.LANCZOS)

def shadow_paste(bg, im, x, y, a=.3):
    sh = Image.new("RGBA", bg.size, (0, 0, 0, 0)); al = im.split()[3].point(lambda v: v * a)
    blk = Image.new("RGBA", im.size, (40, 20, 40, 255)); blk.putalpha(al); sh.alpha_composite(blk, (int(x + im.width * .02), int(y + im.width * .03)))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(max(2, im.width // 60)))); bg.alpha_composite(im, (int(x), int(y)))

def title(d, cx, cy, px):
    d.text((cx + px * .06, cy + px * .08), "Bibliaventuras", font=TITLE(px), fill=(80, 30, 60, 180), anchor="mm")
    d.text((cx, cy), "Bibliaventuras", font=TITLE(px), fill=CREAM, stroke_width=max(3, px // 14), stroke_fill=INK, anchor="mm")

def subscribe(bg, cx, cy, px):
    d = ImageDraw.Draw(bg); f = SERIFB(px); s = "Suscríbete"; tw = f.getlength(s); bell = px * 1.2
    w, h = tw + px * 1.8 + bell, px * 1.9
    d.rounded_rectangle([cx - w / 2 + 6, cy - h / 2 + 8, cx + w / 2 + 6, cy + h / 2 + 8], h / 2, fill=(60, 20, 30, 140))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], h / 2, fill=RED, outline=CREAM, width=max(3, px // 9))
    d.text((cx - bell / 2, cy - px * .05), s, font=f, fill=CREAM, anchor="mm")
    bx, by, r = cx + w / 2 - px * 1.15, cy, px * .45
    d.pieslice([bx - r, by - r * 1.2, bx + r, by + r * .8], 180, 360, fill=GOLD, outline=INK, width=2)
    d.polygon([(bx - r, by - r * .2), (bx + r, by - r * .2), (bx + r * 1.2, by + r * .5), (bx - r * 1.2, by + r * .5)], fill=GOLD, outline=INK, width=2)
    d.ellipse([bx - r * .25, by + r * .45, bx + r * .25, by + r * .85], fill=GOLD, outline=INK, width=2)

def escena(w, h, horizon, ark_w, ark_cx, dove_w, dove_xy, rainbow_r, palm_xs, cloud_list, sea_x=None):
    bg = sky(w, h, horizon); stars(bg, int(w / 18), (0, 0, w, horizon * .35))
    sun(bg, w * .5, horizon - h * .01, h * .09)
    rainbow(bg, w * .5, horizon + h * .05, rainbow_r, rainbow_r * .045)
    for c in cloud_list: cloud(bg, *c)
    hills(bg, horizon, [((120, 170, 110, 255), h * .06, 0), ((80, 150, 90, 255), h * .07, h * .06), ((60, 125, 75, 255), h * .08, h * .14)])
    if sea_x: sea(bg, horizon + h * .14, *sea_x)
    for x, s in palm_xs: palm(bg, x, horizon + h * .2, s)
    a = ark(ark_w); shadow_paste(bg, a, ark_cx - a.width / 2, horizon + h * .12 - a.height * .78)
    dv = dove(dove_w); shadow_paste(bg, dv, *dove_xy)
    return bg

# ---------- PORTADA YOUTUBE 2560x1440 (zona segura 1546x423 al centro: 507..2053 x 508..931)
BW, BH = 2560, 1440
p = sky(BW, BH, 900); stars(p, 140, (0, 0, BW, 320)); sun(p, BW * .5, 880, 130); rainbow(p, BW * .5, 960, 980, 44)
for c in [(620, 300, 80), (1960, 250, 95), (1280, 150, 55), (2350, 420, 60)]: cloud(p, *c)
hills(p, 870, [((120, 170, 110, 255), 90, 0), ((80, 150, 90, 255), 100, 90), ((60, 125, 75, 255), 110, 200)])
flores(p, (0, 1000, BW, BH), 260)
palm(p, 380, 1150, 1.4); palm(p, 2220, 1150, 1.5)
a = ark(330); shadow_paste(p, a, 2053 - a.width + 40, 945 - a.height)
dv = dove(170); shadow_paste(p, dv, 560, 520)
d = ImageDraw.Draw(p)
title(d, BW / 2, 640, 128)
d.text((BW / 2, 755), "Historias de la Biblia con aventura · ¿Qué pasaría si…?", font=SERIF(40), fill=CREAM, stroke_width=5, stroke_fill=INK, anchor="mm")
subscribe(p, BW / 2, 865, 48)
p.convert("RGB").save(os.path.join(OUT, "portada_youtube.jpg"), quality=92)
g = p.copy(); ImageDraw.Draw(g).rectangle([507, 508, 2053, 931], outline=(0, 255, 120, 255), width=6)
g.convert("RGB").save(os.path.join(OUT, "_guia_portada_youtube.jpg"), quality=85)

# ---------- PORTADA FACEBOOK 1640x624
FW, FH = 1640, 624
f = sky(FW, FH, 430); stars(f, 70, (0, 0, FW, 130)); sun(f, FW * .5, 420, 70); rainbow(f, FW * .5, 470, 560, 26)
for c in [(300, 120, 45), (1350, 100, 55)]: cloud(f, *c)
hills(f, 400, [((120, 170, 110, 255), 50, 0), ((80, 150, 90, 255), 55, 50), ((60, 125, 75, 255), 60, 110)])
sea(f, 520, 1250, FW)
palm(f, 150, 600, .85)
a = ark(300); shadow_paste(f, a, 1310, 560 - a.height)
dv = dove(130); shadow_paste(f, dv, 170, 200)
d = ImageDraw.Draw(f)
title(d, FW / 2, 230, 118)
d.text((FW / 2, 330), "Historias de la Biblia con aventura · ¿Qué pasaría si…?", font=SERIF(34), fill=CREAM, stroke_width=4, stroke_fill=INK, anchor="mm")
subscribe(f, FW / 2, 420, 36)
f.convert("RGB").save(os.path.join(OUT, "portada_facebook.jpg"), quality=92)

# ---------- PERFIL 800x800 (todo dentro del círculo)
S = 800
q = sky(S, S, 520); stars(q, 40, (0, 0, S, 200)); sun(q, 400, 500, 90); rainbow(q, 400, 560, 360, 26)
cloud(q, 170, 190, 45); cloud(q, 640, 150, 40)
hills(q, 520, [((120, 170, 110, 255), 40, 0), ((80, 150, 90, 255), 40, 60)])
sea(q, 610, 0, S)
a = ark(520); shadow_paste(q, a, 400 - a.width / 2, 655 - a.height)
dv = dove(150); shadow_paste(q, dv, 560, 200)
q.convert("RGB").save(os.path.join(OUT, "perfil.png"))
m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse([0, 0, S - 1, S - 1], fill=255)
pv = Image.new("RGB", (S, S), (245, 245, 245)); pv.paste(q.convert("RGB"), (0, 0), m); pv.save(os.path.join(OUT, "_vista_perfil.png"))

# ---------- MARCA DE AGUA 300x300
wm = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); dw = ImageDraw.Draw(wm)
dw.ellipse([6, 6, 294, 294], fill=RED, outline=CREAM, width=10)
a = ark(200); wm.alpha_composite(a, (50, 60))
dw.text((150, 236), "Suscríbete", font=SERIFB(40), fill=CREAM, stroke_width=3, stroke_fill=INK, anchor="mm")
wm.save(os.path.join(OUT, "marca_agua_suscribete.png"))
print("ok")
