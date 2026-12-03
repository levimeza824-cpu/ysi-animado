"""Mundo propio del short "¿Qué pasaría si la Tierra dejara de girar?" (todo con PIL/numpy, gratis).
Crea:  canal/bg/ecuador_mar.jpg          fondo: mar tropical con islas (se repite sin costuras)
       canal/textures/arena_ecuador.jpg   suelo de arena clara
       canal/tierra/cards/*.png           utileria (palmera, sombrilla, ola, avion, nube, reloj, calendario,
                                          globos, estrellas, luna, duna, barco varado, cactus)
       <carpeta>/stickers/*.png           iconos que salen cuando la voz los nombra"""
import math, os, random
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CANAL = os.path.join(ROOT, "canal")
CARDS = os.path.join(CANAL, "tierra", "cards")
STK = os.path.join(HERE, "stickers")
for p in (CARDS, STK):
    os.makedirs(p, exist_ok=True)
LINE = (39, 25, 37, 255)
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
S = 2
rnd = random.Random(11)


def new(w, h):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def P(pts):
    return [(x * S, y * S) for x, y in pts]


def B(b):
    return [v * S for v in b]


def save_card(im, name, w, h):
    im.resize((w, h), Image.LANCZOS).save(os.path.join(CARDS, name))


LW = 7 * S  # line width

# ------------------------------------------------------------------ backdrop: tropical sea + islands
W, H = 2048, 868
img = np.zeros((H, W, 3), np.float32)
top, hor = np.array([60, 160, 230]), np.array([200, 235, 255])
for y in range(H):
    k = min(1, y / (H * 0.66))
    img[y] = top * (1 - k) + hor * k
sea_y = 640
for y in range(sea_y, H):
    k = (y - sea_y) / (H - sea_y)
    img[y] = np.array([40, 170, 200]) * (1 - k) + np.array([25, 120, 170]) * k
bg = Image.fromarray(img.astype(np.uint8)).convert("RGBA")
d = ImageDraw.Draw(bg)
for cx in (300, 900, 1500):  # islands (each repeated so the panorama wraps)
    for off in (0, W):
        x0 = cx + off - W if cx + off > W else cx + off
        d.ellipse([x0 - 170, sea_y - 55, x0 + 170, sea_y + 25], fill=(70, 150, 90, 255), outline=(40, 70, 60, 255), width=3)
        d.line([(x0 + 20, sea_y - 50), (x0 + 30, sea_y - 110)], fill=(70, 60, 40, 255), width=6)
        for a in range(0, 360, 60):
            r = math.radians(a)
            d.line([(x0 + 30, sea_y - 110), (x0 + 30 + 40 * math.cos(r), sea_y - 110 + 18 * math.sin(r) + 8)], fill=(50, 120, 60, 255), width=7)
for i in range(18):  # clouds
    cx, cy = rnd.uniform(0, W), rnd.uniform(90, 380)
    for k in range(4):
        rx = rnd.uniform(40, 80)
        d.ellipse([cx - rx + k * 45 - 80, cy - rx * 0.6, cx + rx + k * 45 - 80, cy + rx * 0.6], fill=(255, 255, 255, 235))
for i in range(60):  # sparkles on the sea
    x, y = rnd.uniform(0, W), rnd.uniform(sea_y + 10, H - 10)
    d.line([(x - 14, y), (x + 14, y)], fill=(220, 250, 255, 255), width=3)
bg.convert("RGB").save(os.path.join(CANAL, "bg", "ecuador_mar.jpg"), quality=92)

# ------------------------------------------------------------------ ground: light sand with shells
T = 512
base = np.array([238, 214, 160], np.float32)
noise = np.random.default_rng(3).normal(0, 7, (T, T, 1))
tex = Image.fromarray(np.clip(base + noise, 0, 255).astype(np.uint8)).convert("RGBA")
d = ImageDraw.Draw(tex)
for i in range(70):
    x, y, r = rnd.uniform(0, T), rnd.uniform(0, T), rnd.uniform(2, 5)
    for dx in (-T, 0, T):
        for dy in (-T, 0, T):
            d.ellipse([x + dx - r, y + dy - r, x + dx + r, y + dy + r], fill=rnd.choice([(250, 240, 225, 255), (220, 180, 150, 255), (200, 160, 120, 255)]))
tex.convert("RGB").save(os.path.join(CANAL, "textures", "arena_ecuador.jpg"), quality=92)


# ------------------------------------------------------------------ cards
def palm():
    w, h = 520, 760
    im, d = new(w, h)
    trunk = [(250, 750), (245, 560), (255, 380), (275, 230)]
    d.line(P(trunk), fill=LINE, width=40 * S, joint="curve")
    d.line(P(trunk), fill=(150, 105, 60, 255), width=26 * S, joint="curve")
    for k in range(6):
        y = 700 - k * 85
        d.arc(B([228, y - 10, 282, y + 20]), 20, 160, fill=LINE, width=4 * S)
    cx, cy = 275, 220
    for a in (-170, -135, -95, -55, -15, 25, 160, 200):
        r = math.radians(a)
        L = 230
        ex, ey = cx + L * math.cos(r), cy + L * 0.55 * math.sin(r) + 90 * abs(math.cos(r))
        mx, my = cx + L * 0.5 * math.cos(r), cy + L * 0.5 * 0.55 * math.sin(r) - 25
        nx, ny = -math.sin(r) * 34, math.cos(r) * 20
        d.polygon(P([(cx, cy), (mx + nx, my + ny), (ex, ey), (mx - nx, my - ny)]), fill=(70, 170, 80, 255), outline=LINE, width=LW)
    for k in range(3):
        d.ellipse(B([245 + k * 22, 220, 277 + k * 22, 252]), fill=(140, 90, 40, 255), outline=LINE, width=4 * S)
    save_card(im, "palm.png", w, h)


def umbrella():
    w, h = 420, 520
    im, d = new(w, h)
    d.line(P([(210, 150), (210, 510)]), fill=LINE, width=14 * S)
    d.pieslice(B([20, 40, 400, 300]), 180, 360, fill=(240, 80, 80, 255), outline=LINE, width=LW)
    for k in range(1, 4):
        a = 180 + k * 45
        d.pieslice(B([20, 40, 400, 300]), a, a + 22, fill=(255, 255, 255, 255))
    d.arc(B([20, 40, 400, 300]), 180, 360, fill=LINE, width=LW)
    d.line(P([(20, 170), (400, 170)]), fill=LINE, width=LW)
    save_card(im, "umbrella.png", w, h)


def wave():
    w, h = 900, 760
    im, d = new(w, h)
    pts = [(0, 760), (0, 300)]
    for i in range(0, 901, 20):
        pts.append((i, 300 - 260 * math.sin(math.pi * min(1, i / 700)) ** 1.3))
    pts += [(900, 760)]
    d.polygon(P(pts), fill=(40, 150, 210, 255), outline=LINE, width=LW)
    d.chord(B([520, 20, 900, 360]), 180, 360, fill=(40, 150, 210, 255))
    d.arc(B([520, 20, 900, 360]), 180, 330, fill=LINE, width=LW)
    for i in range(0, 900, 60):  # foam
        y = 300 - 260 * math.sin(math.pi * min(1, i / 700)) ** 1.3
        d.ellipse(B([i - 30, y - 30, i + 30, y + 20]), fill=(255, 255, 255, 255), outline=LINE, width=4 * S)
    for k in range(5):
        y = 420 + k * 65
        d.arc(B([60 + k * 40, y, 360 + k * 40, y + 60]), 200, 340, fill=(180, 230, 255, 255), width=6 * S)
    save_card(im, "wave.png", w, h)


def plane():
    w, h = 700, 300
    im, d = new(w, h)
    d.rounded_rectangle(B([60, 110, 620, 190]), 40 * S, fill=(245, 245, 250, 255), outline=LINE, width=LW)
    d.polygon(P([(280, 150), (380, 150), (300, 280), (240, 280)]), fill=(200, 210, 230, 255), outline=LINE, width=LW)
    d.polygon(P([(70, 120), (130, 120), (90, 30), (50, 30)]), fill=(240, 90, 80, 255), outline=LINE, width=LW)
    for k in range(6):
        d.ellipse(B([380 + k * 34, 130, 402 + k * 34, 152]), fill=(120, 190, 240, 255), outline=LINE, width=3 * S)
    d.chord(B([560, 110, 640, 190]), 270, 90, fill=(120, 190, 240, 255), outline=LINE, width=LW)
    save_card(im, "plane.png", w, h)


def cloud():
    w, h = 520, 280
    im, d = new(w, h)
    for bx in ([40, 110, 220, 250], [140, 40, 330, 230], [280, 80, 480, 250]):
        d.ellipse(B(bx), fill=(255, 255, 255, 255), outline=LINE, width=LW)
    for bx in ([40, 110, 220, 250], [140, 40, 330, 230], [280, 80, 480, 250]):
        d.ellipse(B([bx[0] + 8, bx[1] + 8, bx[2] - 8, bx[3] - 8]), fill=(255, 255, 255, 255))
    for k in range(3):  # speed lines (wind)
        d.line(P([(10, 120 + k * 50), (90, 120 + k * 50)]), fill=LINE, width=5 * S)
    save_card(im, "cloud.png", w, h)


def clock():
    w = h = 600
    im, d = new(w, h)
    d.ellipse(B([20, 20, 580, 580]), fill=(255, 250, 235, 255), outline=LINE, width=12 * S)
    for k in range(24):
        a = math.radians(k * 15 - 90)
        r0 = 230 if k % 6 else 205
        d.line(P([(300 + r0 * math.cos(a), 300 + r0 * math.sin(a)), (300 + 255 * math.cos(a), 300 + 255 * math.sin(a))]), fill=LINE, width=(8 if k % 6 == 0 else 4) * S)
    f = ImageFont.truetype(FONT, 72 * S)
    d.text((300 * S, 430 * S), "24", font=f, fill=(240, 80, 80, 255), anchor="mm", stroke_width=4 * S, stroke_fill=LINE)
    d.line(P([(300, 300), (300, 120)]), fill=LINE, width=12 * S)
    d.line(P([(300, 300), (440, 250)]), fill=LINE, width=12 * S)
    d.ellipse(B([284, 284, 316, 316]), fill=LINE)
    save_card(im, "clock.png", w, h)


def calendar():
    w, h = 560, 640
    im, d = new(w, h)
    for k in range(5, 0, -1):  # stack of pages
        d.rounded_rectangle(B([30 + k * 6, 60 + k * 8, 530 + k * 6, 620 + k * 4]), 30 * S, fill=(235, 235, 235, 255), outline=LINE, width=5 * S)
    d.rounded_rectangle(B([30, 60, 530, 620]), 30 * S, fill=(255, 255, 255, 255), outline=LINE, width=LW)
    d.rounded_rectangle(B([30, 60, 530, 200]), 30 * S, fill=(240, 80, 80, 255), outline=LINE, width=LW)
    d.rectangle(B([34, 160, 526, 200]), fill=(240, 80, 80, 255))
    d.line(P([(30, 200), (530, 200)]), fill=LINE, width=LW)
    for x in (150, 410):
        d.rounded_rectangle(B([x - 18, 20, x + 18, 110]), 12 * S, fill=(200, 200, 210, 255), outline=LINE, width=5 * S)
    f = ImageFont.truetype(FONT, 210 * S)
    d.text((280 * S, 415 * S), "365", font=f, fill=LINE, anchor="mm")
    save_card(im, "calendar.png", w, h)


def globe(name, mega=False):
    w = h = 700
    im, d = new(w, h)
    d.ellipse(B([20, 20, 680, 680]), fill=(70, 170, 80, 255) if mega else (60, 140, 230, 255), outline=LINE, width=12 * S)
    if mega:  # oceans pile up at the poles, one big land band at the equator
        d.chord(B([20, 20, 680, 680]), 200, 340, fill=(60, 140, 230, 255))
        d.chord(B([20, 20, 680, 680]), 20, 160, fill=(60, 140, 230, 255))
        for y in (250, 450):
            d.line(P([(60, y), (640, y)]), fill=LINE, width=5 * S)
        for k in range(7):
            x = 120 + k * 75
            d.polygon(P([(x, 340), (x + 30, 300), (x + 60, 340)]), fill=(150, 120, 80, 255), outline=LINE, width=4 * S)
    else:
        for poly in ([(160, 170), (300, 120), (330, 260), (220, 330), (150, 270)], [(380, 300), (520, 260), (580, 420), (470, 560), (400, 470)],
                     [(140, 420), (250, 400), (280, 520), (180, 580)]):
            d.polygon(P(poly), fill=(70, 170, 80, 255), outline=LINE, width=5 * S)
    d.ellipse(B([110, 90, 200, 150]), fill=(255, 255, 255, 120))
    d.ellipse(B([20, 20, 680, 680]), outline=LINE, width=12 * S)
    save_card(im, name, w, h)


def stars():
    w, h = 1600, 900
    im = Image.new("RGBA", (w, h), (52, 62, 140, 255))
    d = ImageDraw.Draw(im)
    for i in range(160):
        x, y, r = rnd.uniform(0, w), rnd.uniform(0, h), rnd.choice([2, 3, 4, 6])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220, 255))
    im.convert("RGB").save(os.path.join(CARDS, "stars.png"))


def moon():
    w = h = 400
    im, d = new(w, h)
    d.ellipse(B([30, 30, 370, 370]), fill=(250, 240, 190, 255), outline=LINE, width=LW)
    for b in ([110, 100, 170, 160], [220, 210, 300, 290], [240, 90, 280, 130]):
        d.ellipse(B(b), fill=(225, 210, 160, 255), outline=LINE, width=4 * S)
    save_card(im, "moon.png", w, h)


def dune():
    w, h = 900, 300
    im, d = new(w, h)
    pts = [(0, 300)] + [(i, 300 - 230 * math.sin(math.pi * i / 900) ** 1.5) for i in range(0, 901, 20)] + [(900, 300)]
    d.polygon(P(pts), fill=(225, 160, 90, 255), outline=LINE, width=LW)
    d.line(P([(450, 72), (520, 160), (560, 300)]), fill=(190, 120, 60, 255), width=6 * S)
    save_card(im, "dune.png", w, h)


def cactus():
    w, h = 300, 520
    im, d = new(w, h)
    for b in ([110, 60, 190, 515], [30, 200, 90, 330], [210, 150, 270, 300]):
        d.rounded_rectangle(B(b), 30 * S, fill=(90, 160, 90, 255), outline=LINE, width=LW)
    d.rectangle(B([60, 300, 120, 330]), fill=(90, 160, 90, 255))
    d.rectangle(B([180, 270, 240, 300]), fill=(90, 160, 90, 255))
    save_card(im, "cactus.png", w, h)


def boat():
    w, h = 600, 420
    im, d = new(w, h)
    d.polygon(P([(40, 260), (560, 260), (480, 380), (110, 380)]), fill=(200, 110, 60, 255), outline=LINE, width=LW)
    d.line(P([(300, 260), (300, 40)]), fill=LINE, width=10 * S)
    d.polygon(P([(310, 50), (310, 240), (460, 240)]), fill=(255, 255, 255, 255), outline=LINE, width=LW)
    d.line(P([(0, 400), (600, 400)]), fill=(180, 140, 90, 255), width=8 * S)
    save_card(im, "boat.png", w, h)


def snowtree():
    w, h = 400, 600
    im, d = new(w, h)
    d.rectangle(B([180, 480, 220, 590]), fill=(110, 80, 50, 255), outline=LINE, width=5 * S)
    for k, (y, r) in enumerate(((120, 90), (260, 140), (400, 180))):
        d.polygon(P([(200, y - 100), (200 - r, y + 80), (200 + r, y + 80)]), fill=(40, 100, 80, 255), outline=LINE, width=LW)
        d.polygon(P([(200, y - 100), (200 - r * 0.45, y - 10), (200 + r * 0.45, y - 10)]), fill=(250, 252, 255, 255))
    save_card(im, "snowtree.png", w, h)


palm(); umbrella(); wave(); plane(); cloud(); clock(); calendar()
globe("globe.png"); globe("globe_mega.png", mega=True); stars(); moon(); dune(); cactus(); boat(); snowtree()


def horizon(name, top, bot, ground, hills, extra=None):
    w, h = 2400, 900
    a = np.zeros((h, w, 4), np.float32)
    for y in range(h):
        k = y / (h * 0.72)
        a[y, :, :3] = np.array(top) * (1 - min(1, k)) + np.array(bot) * min(1, k)
        a[y, :, 3] = 255
    im = Image.fromarray(a.astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    if extra:
        extra(d, w, h)
    gy = int(h * 0.72)
    xs = np.arange(0, w + 1, 8)
    yv = gy - hills * (0.5 + 0.5 * np.sin(xs / 170.0)) * (0.6 + 0.4 * np.sin(xs / 61.0 + 1))
    d.polygon([(0, h)] + [(int(x), float(y)) for x, y in zip(xs, yv)] + [(w, h)], fill=ground, outline=(60, 50, 60, 255))
    im.convert("RGB").save(os.path.join(CARDS, name))


def star_dots(d, w, h):
    for i in range(140):
        x, y, r = rnd.uniform(0, w), rnd.uniform(0, h * 0.6), rnd.choice([2, 3, 4])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220, 255))


horizon("hz_desierto.png", (255, 150, 60), (255, 220, 150), (225, 160, 90, 255), 70)
horizon("hz_noche.png", (15, 20, 60), (60, 70, 140), (235, 242, 250, 255), 60, star_dots)
horizon("hz_seca.png", (80, 170, 235), (210, 238, 255), (232, 205, 150, 255), 30)


# ------------------------------------------------------------------ stickers (top of the 1080 px frame)
def badge(name, icon_png, txt=None, h=300):
    ico = Image.open(os.path.join(CARDS, icon_png)).convert("RGBA")
    ico.thumbnail(((h - 70) * S, (h - 70) * S))
    font = ImageFont.truetype(FONT, 110 * S)
    tw = font.getlength(txt) / S if txt else 0
    w = int(h + tw + 40) if txt else h
    im, d = new(w, h)
    d.rounded_rectangle(B([12, 12, w - 12, h - 12]), 46 * S, fill=(255, 255, 255, 255), outline=LINE, width=12 * S)
    im.alpha_composite(ico, (int((h * S - ico.width) / 2), int((h * S - ico.height) / 2)))
    if txt:
        l, t, r, b = font.getbbox(txt)
        d.text(((h - 10) * S, (h * S - (b - t)) / 2 - t), txt, font=font, fill=(255, 214, 64, 255), stroke_width=9 * S, stroke_fill=LINE)
    im.resize((w, h), Image.LANCZOS).save(os.path.join(STK, name + ".png"))


badge("viento", "cloud.png", "1.670 km/h")
badge("avion", "plane.png", "900 km/h")
badge("anio", "calendar.png", "1 día = 1 año")
badge("sol6", "../../puppets/o_solgrande/preview.png", "6 meses")
badge("noche6", "moon.png", "6 meses")
badge("polos", "globe_mega.png")
badge("giro", "globe.png", "1.670 km/h")
print("mundo ok:", sorted(os.listdir(CARDS)), sorted(os.listdir(STK)))
