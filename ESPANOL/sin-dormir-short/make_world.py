"""Mundo propio del short "¿Qué pasaría si te quedaras despierto 11 días?" (todo con PIL, gratis).
Crea:  canal/textures/madera_cuarto.jpg   suelo de madera
       canal/sueno/cards/*.png            utilería (cama, ventana con luna, reloj con cara, calendario, lámpara,
                                          conos, coche de juguete, señal de tránsito con cara, farol, feria,
                                          cartel del cerebro, jaula con rata, trofeo, prohibido, horizontes)
       <carpeta>/stickers/*.png           iconos que salen cuando la voz los nombra"""
import math, os, random, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CANAL = os.path.join(ROOT, "canal")
CARDS = os.path.join(CANAL, "sueno", "cards")
STK = os.path.join(HERE, "stickers")
CARITAS = os.path.join(ROOT, "_kit", "herramientas", "caritas.py")
for p in (CARDS, STK):
    os.makedirs(p, exist_ok=True)
LINE = (39, 25, 37, 255)
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
S = 2
rnd = random.Random(7)
LW = 7 * S


def new(w, h):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def P(pts):
    return [(x * S, y * S) for x, y in pts]


def B(b):
    return [v * S for v in b]


def save_card(im, name, w, h):
    im.resize((w, h), Image.LANCZOS).save(os.path.join(CARDS, name))


def face(src, dst, expr, cx, cy, tam):
    subprocess.run([sys.executable, CARITAS, os.path.join(CARDS, src), os.path.join(CARDS, dst), expr,
                    str(cx), str(cy), str(tam)], check=True, capture_output=True)


# ------------------------------------------------------------------ suelo de madera
T = 512
tex = Image.new("RGB", (T, T), (176, 122, 79))
d = ImageDraw.Draw(tex)
for k in range(8):
    y = k * 64
    c = (176 + rnd.randint(-14, 10), 122 + rnd.randint(-10, 8), 79 + rnd.randint(-8, 6))
    d.rectangle([0, y, T, y + 62], fill=c)
    d.line([(0, y + 63), (T, y + 63)], fill=(120, 78, 48), width=3)
    x = rnd.randint(40, 470)
    d.line([(x, y), (x, y + 63)], fill=(130, 86, 54), width=3)
    for j in range(5):
        xx = rnd.randint(0, T)
        d.arc([xx - 30, y + 18, xx + 30, y + 44], 200, 340, fill=(150, 100, 62), width=2)
tex.save(os.path.join(CANAL, "textures", "madera_cuarto.jpg"), quality=92)


# ------------------------------------------------------------------ utilería
def bed():
    w, h = 900, 560
    im, d = new(w, h)
    d.rounded_rectangle(B([40, 40, 860, 380]), 40 * S, fill=(150, 95, 60, 255), outline=LINE, width=LW)        # cabecera
    d.rounded_rectangle(B([20, 300, 880, 470]), 24 * S, fill=(250, 250, 255, 255), outline=LINE, width=LW)    # colchón
    d.rounded_rectangle(B([20, 330, 880, 540]), 30 * S, fill=(90, 120, 220, 255), outline=LINE, width=LW)     # manta
    for k in range(6):
        x = 70 + k * 140
        d.ellipse(B([x, 380, x + 60, 430]), fill=(250, 220, 90, 255), outline=LINE, width=4 * S)               # estrellitas
    d.rounded_rectangle(B([40, 520, 860, 548]), 10 * S, fill=(120, 75, 45, 255), outline=LINE, width=5 * S)
    save_card(im, "bed.png", w, h)
    # manta suelta (va delante del muñeco para taparlo hasta el pecho)
    w2, h2 = 900, 300
    im, d = new(w2, h2)
    d.rounded_rectangle(B([20, 20, 880, 280]), 30 * S, fill=(90, 120, 220, 255), outline=LINE, width=LW)
    d.line(P([(60, 70), (840, 70)]), fill=(250, 250, 255, 255), width=24 * S)
    for k in range(6):
        x = 70 + k * 140
        d.ellipse(B([x, 140, x + 60, 190]), fill=(250, 220, 90, 255), outline=LINE, width=4 * S)
    save_card(im, "blanket.png", w2, h2)


def window_moon():
    w, h = 600, 640
    im, d = new(w, h)
    d.rounded_rectangle(B([20, 20, 580, 620]), 20 * S, fill=(40, 50, 120, 255), outline=LINE, width=12 * S)
    for i in range(30):
        x, y, r = rnd.uniform(50, 550), rnd.uniform(50, 590), rnd.choice([3, 4, 6])
        d.ellipse(B([x - r, y - r, x + r, y + r]), fill=(255, 250, 220, 255))
    d.ellipse(B([330, 90, 500, 260]), fill=(250, 240, 190, 255), outline=LINE, width=LW)
    d.ellipse(B([290, 70, 440, 220]), fill=(40, 50, 120, 255))
    d.line(P([(300, 20), (300, 620)]), fill=LINE, width=12 * S)
    d.line(P([(20, 320), (580, 320)]), fill=LINE, width=12 * S)
    save_card(im, "window.png", w, h)


def clock(name, hh, mm):
    w = h = 600
    im, d = new(w, h)
    for x in (110, 490):  # campanas de despertador
        d.ellipse(B([x - 80, 0, x + 80, 140]), fill=(240, 90, 80, 255), outline=LINE, width=LW)
    d.ellipse(B([30, 40, 570, 580]), fill=(255, 250, 235, 255), outline=LINE, width=14 * S)
    for k in range(12):
        a = math.radians(k * 30 - 90)
        d.line(P([(300 + 215 * math.cos(a), 310 + 215 * math.sin(a)), (300 + 245 * math.cos(a), 310 + 245 * math.sin(a))]),
               fill=LINE, width=(9 if k % 3 == 0 else 5) * S)
    for ang, L, wd in ((hh * 30 + mm / 2 - 90, 120, 14), (mm * 6 - 90, 190, 9)):
        a = math.radians(ang)
        d.line(P([(300, 310), (300 + L * math.cos(a), 310 + L * math.sin(a))]), fill=LINE, width=wd * S)
    d.ellipse(B([284, 294, 316, 326]), fill=LINE)
    save_card(im, name, w, h)


def calendar11():
    w, h = 560, 640
    im, d = new(w, h)
    d.rounded_rectangle(B([30, 60, 530, 620]), 30 * S, fill=(255, 255, 255, 255), outline=LINE, width=LW)
    d.rounded_rectangle(B([30, 60, 530, 190]), 30 * S, fill=(150, 110, 220, 255), outline=LINE, width=LW)
    d.rectangle(B([34, 150, 526, 190]), fill=(150, 110, 220, 255))
    d.line(P([(30, 190), (530, 190)]), fill=LINE, width=LW)
    for x in (150, 410):
        d.rounded_rectangle(B([x - 18, 20, x + 18, 110]), 12 * S, fill=(200, 200, 210, 255), outline=LINE, width=5 * S)
    for k in range(14):  # cuadritos de días; los 11 primeros tachados
        cx, cy = 95 + (k % 4) * 115, 245 + (k // 4) * 95
        d.rounded_rectangle(B([cx - 42, cy - 36, cx + 42, cy + 36]), 10 * S, fill=(245, 240, 255, 255), outline=LINE, width=4 * S)
        if k < 11:
            d.line(P([(cx - 30, cy - 26), (cx + 30, cy + 26)]), fill=(230, 60, 60, 255), width=9 * S)
            d.line(P([(cx + 30, cy - 26), (cx - 30, cy + 26)]), fill=(230, 60, 60, 255), width=9 * S)
    save_card(im, "calendar.png", w, h)


def lamp():
    w, h = 300, 560
    im, d = new(w, h)
    d.rounded_rectangle(B([60, 500, 240, 550]), 14 * S, fill=(120, 80, 150, 255), outline=LINE, width=LW)
    d.line(P([(150, 500), (150, 230)]), fill=LINE, width=12 * S)
    d.polygon(P([(70, 240), (230, 240), (195, 60), (105, 60)]), fill=(255, 220, 120, 255), outline=LINE, width=LW)
    save_card(im, "lamp.png", w, h)


def cone():
    w, h = 260, 340
    im, d = new(w, h)
    d.polygon(P([(130, 10), (215, 300), (45, 300)]), fill=(255, 140, 40, 255), outline=LINE, width=LW)
    d.polygon(P([(105, 110), (155, 110), (172, 170), (88, 170)]), fill=(255, 255, 255, 255))
    d.rounded_rectangle(B([15, 290, 245, 330]), 10 * S, fill=(255, 140, 40, 255), outline=LINE, width=LW)
    save_card(im, "cone.png", w, h)


def toycar():
    w, h = 760, 420
    im, d = new(w, h)
    d.rounded_rectangle(B([40, 170, 720, 320]), 50 * S, fill=(80, 200, 160, 255), outline=LINE, width=LW)
    d.polygon(P([(190, 175), (260, 60), (520, 60), (600, 175)]), fill=(80, 200, 160, 255), outline=LINE, width=LW)
    d.polygon(P([(230, 170), (280, 85), (380, 85), (380, 170)]), fill=(170, 220, 250, 255), outline=LINE, width=5 * S)
    d.polygon(P([(410, 170), (410, 85), (500, 85), (560, 170)]), fill=(170, 220, 250, 255), outline=LINE, width=5 * S)
    for x in (190, 570):
        d.ellipse(B([x - 75, 250, x + 75, 400]), fill=(60, 60, 70, 255), outline=LINE, width=LW)
        d.ellipse(B([x - 30, 295, x + 30, 355]), fill=(200, 200, 210, 255), outline=LINE, width=4 * S)
    d.ellipse(B([680, 200, 720, 240]), fill=(255, 240, 150, 255), outline=LINE, width=4 * S)
    save_card(im, "car.png", w, h)


def sign():
    w, h = 420, 900
    im, d = new(w, h)
    d.rectangle(B([190, 380, 230, 890]), fill=(150, 150, 160, 255), outline=LINE, width=6 * S)
    d.polygon(P([(210, 10), (405, 205), (210, 400), (15, 205)]), fill=(255, 210, 40, 255), outline=LINE, width=12 * S)
    d.polygon(P([(210, 45), (370, 205), (210, 365), (50, 205)]), outline=LINE, width=5 * S)
    save_card(im, "sign.png", w, h)


def streetlamp():
    w, h = 300, 1000
    im, d = new(w, h)
    d.rectangle(B([135, 160, 165, 990]), fill=(70, 70, 90, 255), outline=LINE, width=5 * S)
    d.polygon(P([(70, 170), (230, 170), (200, 60), (100, 60)]), fill=(255, 235, 150, 255), outline=LINE, width=LW)
    d.rounded_rectangle(B([90, 30, 210, 70]), 10 * S, fill=(70, 70, 90, 255), outline=LINE, width=5 * S)
    save_card(im, "streetlamp.png", w, h)


def fair_table():
    w, h = 900, 700
    im, d = new(w, h)
    # cartel tríptico sin texto: luna, reloj y una cama
    d.polygon(P([(120, 60), (300, 90), (300, 380), (120, 360)]), fill=(255, 245, 200, 255), outline=LINE, width=LW)
    d.rectangle(B([300, 70, 600, 390]), fill=(255, 255, 255, 255), outline=LINE, width=LW)
    d.polygon(P([(600, 90), (780, 60), (780, 360), (600, 380)]), fill=(255, 245, 200, 255), outline=LINE, width=LW)
    d.ellipse(B([150, 140, 260, 250]), fill=(250, 230, 150, 255), outline=LINE, width=5 * S)
    d.ellipse(B([130, 125, 230, 225]), fill=(255, 245, 200, 255))
    d.ellipse(B([360, 120, 540, 300]), fill=(255, 250, 235, 255), outline=LINE, width=8 * S)
    d.line(P([(450, 210), (450, 150)]), fill=LINE, width=8 * S); d.line(P([(450, 210), (500, 235)]), fill=LINE, width=8 * S)
    for k in range(3):
        d.line(P([(330, 330 + k * 0), (570, 330)]), fill=(150, 110, 220, 255), width=10 * S)
    d.rounded_rectangle(B([630, 220, 760, 290]), 12 * S, fill=(90, 120, 220, 255), outline=LINE, width=5 * S)
    d.ellipse(B([640, 195, 690, 235]), fill=(255, 255, 255, 255), outline=LINE, width=4 * S)
    # mesa con mantel
    d.rectangle(B([40, 400, 860, 690]), fill=(230, 80, 80, 255), outline=LINE, width=LW)
    for x in range(60, 860, 80):
        d.line(P([(x, 400), (x, 690)]), fill=(250, 140, 140, 255), width=12 * S)
    d.rectangle(B([40, 400, 860, 690]), outline=LINE, width=LW)
    save_card(im, "fair.png", w, h)


def brain():
    w, h = 900, 800
    im, d = new(w, h)
    d.rounded_rectangle(B([20, 20, 880, 780]), 40 * S, fill=(190, 230, 250, 255), outline=LINE, width=12 * S)
    for b in ([170, 170, 470, 470], [380, 150, 700, 470], [210, 330, 520, 600], [430, 330, 720, 590]):
        d.ellipse(B(b), fill=(250, 160, 190, 255), outline=LINE, width=LW)
    for b in ([170, 170, 470, 470], [380, 150, 700, 470], [210, 330, 520, 600], [430, 330, 720, 590]):
        d.ellipse(B([b[0] + 10, b[1] + 10, b[2] - 10, b[3] - 10]), fill=(250, 160, 190, 255))
    for k in range(7):
        x = 230 + k * 65
        d.arc(B([x, 240 + (k % 2) * 60, x + 90, 330 + (k % 2) * 60]), 200, 340, fill=(200, 90, 130, 255), width=7 * S)
    d.line(P([(445, 160), (450, 590)]), fill=(200, 90, 130, 255), width=7 * S)
    # escoba
    d.line(P([(760, 120), (640, 560)]), fill=(160, 110, 60, 255), width=20 * S)
    d.polygon(P([(600, 540), (700, 570), (660, 720), (520, 690)]), fill=(240, 200, 90, 255), outline=LINE, width=LW)
    for k in range(10):  # burbujas
        x, y, r = rnd.uniform(90, 820), rnd.uniform(80, 740), rnd.uniform(14, 34)
        if 150 < x < 730 and 140 < y < 610:
            continue
        d.ellipse(B([x - r, y - r, x + r, y + r]), fill=(255, 255, 255, 200), outline=(80, 140, 200, 255), width=4 * S)
    save_card(im, "brain.png", w, h)


def cage():
    w, h = 800, 700
    im, d = new(w, h)
    d.rounded_rectangle(B([40, 560, 760, 680]), 20 * S, fill=(150, 200, 230, 255), outline=LINE, width=LW)
    d.rectangle(B([70, 520, 730, 570]), fill=(250, 230, 160, 255))  # viruta
    # rata (cuerpo gris, orejas rosas, cola)
    d.ellipse(B([230, 330, 560, 560]), fill=(185, 185, 195, 255), outline=LINE, width=LW)
    d.ellipse(B([420, 260, 640, 480]), fill=(195, 195, 205, 255), outline=LINE, width=LW)
    for x in (440, 570):
        d.ellipse(B([x - 50, 200, x + 30, 290]), fill=(250, 170, 190, 255), outline=LINE, width=LW)
    d.ellipse(B([618, 380, 648, 410]), fill=(250, 120, 150, 255), outline=LINE, width=4 * S)
    d.line(P([(240, 500), (150, 520), (110, 470)]), fill=(250, 170, 190, 255), width=12 * S, joint="curve")
    for x in range(60, 760, 70):  # barrotes
        d.line(P([(x, 120), (x, 560)]), fill=(120, 120, 140, 255), width=8 * S)
    d.arc(B([40, 20, 760, 240]), 180, 360, fill=(120, 120, 140, 255), width=12 * S)
    d.line(P([(40, 130), (760, 130)]), fill=(120, 120, 140, 255), width=10 * S)
    save_card(im, "cage.png", w, h)


def trophy():
    w, h = 500, 640
    im, d = new(w, h)
    d.rounded_rectangle(B([120, 540, 380, 620]), 14 * S, fill=(120, 80, 60, 255), outline=LINE, width=LW)
    d.rectangle(B([210, 420, 290, 540]), fill=(240, 190, 60, 255), outline=LINE, width=LW)
    for x0, x1 in ((40, 160), (340, 460)):
        d.arc(B([x0, 80, x1, 300]), 90, 270, fill=LINE, width=18 * S) if x0 < 100 else d.arc(B([x0, 80, x1, 300]), 270, 90, fill=LINE, width=18 * S)
    d.chord(B([90, -100, 410, 440]), 0, 180, fill=(250, 200, 60, 255), outline=LINE, width=LW)
    d.line(P([(90, 170), (410, 170)]), fill=LINE, width=LW)
    save_card(im, "trophy.png", w, h)


def prohibido():
    w = h = 500
    im, d = new(w, h)
    d.ellipse(B([30, 30, 470, 470]), fill=(255, 255, 255, 255), outline=(220, 40, 40, 255), width=40 * S)
    f = ImageFont.truetype(FONT, 120 * S)
    d.text((250 * S, 250 * S), "264h", font=f, fill=LINE, anchor="mm")
    d.line(P([(110, 110), (390, 390)]), fill=(220, 40, 40, 255), width=40 * S)
    d.ellipse(B([30, 30, 470, 470]), outline=LINE, width=6 * S)
    save_card(im, "prohibido.png", w, h)


def gym_wall():
    w, h = 2400, 900
    im = Image.new("RGBA", (w, h), (214, 168, 110, 255))
    d = ImageDraw.Draw(im)
    for x in range(0, w, 120):
        d.line([(x, 0), (x, h)], fill=(180, 130, 80, 255), width=6)
    d.rectangle([0, 0, w, 120], fill=(80, 110, 180, 255))
    for k in range(12):  # banderines de colores
        x = 100 + k * 190
        d.polygon([(x, 120), (x + 120, 120), (x + 60, 210)], fill=[(240, 90, 80, 255), (250, 210, 60, 255), (80, 190, 160, 255)][k % 3], outline=LINE)
    d.rectangle([0, 700, w, h], fill=(170, 120, 70, 255))
    im.convert("RGB").save(os.path.join(CARDS, "gym_wall.png"))


def horizon(name, top, bot, ground, extra=None):
    w, h = 2400, 900
    a = np.zeros((h, w, 4), np.float32)
    for y in range(h):
        k = min(1, y / (h * 0.72))
        a[y, :, :3] = np.array(top) * (1 - k) + np.array(bot) * k
        a[y, :, 3] = 255
    im = Image.fromarray(a.astype(np.uint8), "RGBA")
    d = ImageDraw.Draw(im)
    if extra:
        extra(d, w, h)
    gy = int(h * 0.74)
    d.rectangle([0, gy, w, h], fill=ground)
    im.convert("RGB").save(os.path.join(CARDS, name))


def night_city(d, w, h):
    for i in range(120):
        x, y, r = rnd.uniform(0, w), rnd.uniform(0, h * 0.45), rnd.choice([2, 3, 4])
        d.ellipse([x - r, y - r, x + r, y + r], fill=(255, 250, 220, 255))
    x = 0
    while x < w:
        bw, bh = rnd.randint(140, 260), rnd.randint(220, 460)
        top = int(h * 0.74) - bh
        d.rectangle([x, top, x + bw, int(h * 0.74)], fill=(50, 45, 95, 255), outline=(25, 20, 50, 255), width=4)
        for wy in range(top + 30, int(h * 0.74) - 30, 60):
            for wx in range(x + 25, x + bw - 30, 55):
                if rnd.random() < 0.45:
                    d.rectangle([wx, wy, wx + 26, wy + 30], fill=(255, 220, 120, 255))
        x += bw + rnd.randint(10, 40)


def day_town(d, w, h):
    for i in range(10):
        cx, cy = rnd.uniform(0, w), rnd.uniform(80, 300)
        for k in range(3):
            d.ellipse([cx - 70 + k * 50, cy - 40, cx + 30 + k * 50, cy + 40], fill=(255, 255, 255, 240))
    x = 0
    cols = [(63, 193, 201), (246, 201, 69), (242, 143, 176), (140, 200, 110), (200, 150, 230)]
    while x < w:
        bw, bh = rnd.randint(200, 320), rnd.randint(200, 330)
        top = int(h * 0.74) - bh
        c = rnd.choice(cols)
        d.rectangle([x, top, x + bw, int(h * 0.74)], fill=c + (255,), outline=LINE, width=5)
        d.polygon([(x - 15, top), (x + bw / 2, top - 90), (x + bw + 15, top)], fill=(200, 85, 61, 255), outline=LINE)
        for wx in range(x + 30, x + bw - 50, 90):
            d.rectangle([wx, top + 50, wx + 50, top + 110], fill=(170, 220, 250, 255), outline=LINE, width=4)
        x += bw + rnd.randint(30, 80)


bed(); window_moon(); clock("clock.png", 3, 0); calendar11(); lamp(); cone(); toycar(); sign(); streetlamp()
fair_table(); brain(); cage(); trophy(); prohibido(); gym_wall()
horizon("hz_noche.png", (15, 18, 55), (70, 60, 140), (60, 60, 80, 255), night_city)
horizon("hz_dia.png", (63, 169, 230), (255, 230, 180), (190, 190, 200, 255), day_town)
# caritas: el reloj, la señal, la rata, el trofeo y el cerebro cobran vida
face("clock.png", "clock_abiertos.png", "abiertos", 0.5, 0.47, 0.5)
face("clock.png", "clock_dormido.png", "dormido", 0.5, 0.47, 0.5)
face("clock.png", "clock_sobrado.png", "sobrado", 0.5, 0.47, 0.5)
face("sign.png", "sign_abiertos.png", "abiertos", 0.5, 0.2, 0.55)
face("sign.png", "sign_feliz.png", "feliz", 0.5, 0.2, 0.55)
face("cage.png", "cage_susto.png", "susto", 0.665, 0.53, 0.2)
face("trophy.png", "trophy_enojado.png", "enojado", 0.5, 0.2, 0.42)
face("brain.png", "brain_feliz.png", "feliz", 0.5, 0.45, 0.32)


# ------------------------------------------------------------------ stickers (arriba del cuadro)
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


badge("h16", "clock.png", "16 h")
badge("h24", "clock.png", "24 h")
badge("seg3", "../../puppets/hero/faces/dormido.png", "3 s")
badge("y1964", "calendar.png", "1964")
badge("h264", "clock_abiertos.png", "264 h")
badge("h14", "bed.png", "14 h")
badge("ratas", "cage_susto.png", "11–32 días")
print("mundo ok:", sorted(os.listdir(CARDS)), sorted(os.listdir(STK)))
