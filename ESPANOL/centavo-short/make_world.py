"""Mundo propio del short "¿Un millón o un centavo?" (todo con PIL, gratis).
Crea:  canal/textures/piso_concurso.jpg   piso brillante de concurso de TV
       canal/centavo/cards/*.png          set de TV, maletín, moneda con cara, pilas de monedas, calendarios,
                                          reloj 3, curva del interés compuesto, puerta, tiendita
       <carpeta>/stickers/*.png           moneda + número (salen cuando la voz dice el día)"""
import math, os, random, subprocess, sys
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
CANAL = os.path.join(ROOT, "canal")
CARDS = os.path.join(CANAL, "centavo", "cards")
STK = os.path.join(HERE, "stickers")
CARITAS = os.path.join(ROOT, "_kit", "herramientas", "caritas.py")
for p in (CARDS, STK):
    os.makedirs(p, exist_ok=True)
LINE = (39, 25, 37, 255)
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
BLACK = os.path.join(HERE, "fonts", "ArchivoBlack-Regular.ttf")
S = 2
LW = 7 * S
rnd = random.Random(5)
GOLD, GOLD_D, GOLD_L = (247, 196, 52, 255), (196, 140, 30, 255), (255, 232, 140, 255)
MONEY, MONEY_D = (120, 196, 110, 255), (70, 140, 70, 255)


def new(w, h):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def B(b):
    return [v * S for v in b]


def save_card(im, name, w, h):
    im.resize((w, h), Image.LANCZOS).save(os.path.join(CARDS, name))


def face(src, dst, expr, cx, cy, tam):
    subprocess.run([sys.executable, CARITAS, os.path.join(CARDS, src), os.path.join(CARDS, dst), expr,
                    str(cx), str(cy), str(tam)], check=True, capture_output=True)


def font(px, f=FONT):
    return ImageFont.truetype(f, px * S)


# ------------------------------------------------------------------ piso de concurso (cuadros morados brillantes)
T = 512
tex = Image.new("RGB", (T, T))
d = ImageDraw.Draw(tex)
for i in range(4):
    for j in range(4):
        c = (92, 52, 150) if (i + j) % 2 else (122, 72, 190)
        d.rectangle([i * 128, j * 128, i * 128 + 127, j * 128 + 127], fill=c)
        d.line([(i * 128 + 18, j * 128 + 20), (i * 128 + 60, j * 128 + 20)], fill=(190, 160, 240), width=5)   # brillo
d.rectangle([0, 0, T - 1, T - 1], outline=(60, 30, 100), width=4)
tex.save(os.path.join(CANAL, "textures", "piso_concurso.jpg"), quality=92)


# ------------------------------------------------------------------ fondo del set de TV (pared con focos y rayos)
def set_wall():
    w, h = 1600, 600
    im, d = new(w, h)
    d.rectangle(B([0, 0, w, h]), fill=(40, 26, 92, 255))
    cx, cy = w / 2, h + 60
    for k in range(16):                                         # rayos de luz
        a0 = math.pi + k * math.pi / 16
        a1 = a0 + math.pi / 32
        col = (255, 120, 190, 255) if k % 2 else (90, 70, 200, 255)
        d.polygon(B([cx, cy, cx + 2000 * math.cos(a0), cy + 2000 * math.sin(a0), cx + 2000 * math.cos(a1), cy + 2000 * math.sin(a1)]), fill=col)
    for k in range(18):                                         # focos arriba
        x = 50 + k * 88
        d.ellipse(B([x, 24, x + 40, 64]), fill=(255, 240, 160, 255), outline=LINE, width=4 * S)
    d.rounded_rectangle(B([0, h - 70, w, h]), 0, fill=(30, 18, 70, 255))
    save_card(im, "set_wall.png", w, h)


def pedestal(name, col):
    w, h = 360, 420
    im, d = new(w, h)
    d.polygon(B([40, 60, 320, 60, 290, 410, 70, 410]), fill=col, outline=LINE)
    d.line(B([40, 60, 320, 60, 290, 410, 70, 410, 40, 60]), fill=LINE, width=LW, joint="curve")
    d.rounded_rectangle(B([20, 20, 340, 76]), 14 * S, fill=(255, 214, 64, 255), outline=LINE, width=LW)
    for k in range(5):
        y = 120 + k * 56
        d.ellipse(B([168, y, 192, y + 24]), fill=(255, 240, 160, 255), outline=LINE, width=3 * S)
    save_card(im, name, w, h)


def maletin():
    w, h = 620, 470
    im, d = new(w, h)
    d.rounded_rectangle(B([40, 20, 580, 220]), 22 * S, fill=(70, 48, 36, 255), outline=LINE, width=LW)   # tapa abierta
    d.rounded_rectangle(B([70, 48, 550, 200]), 12 * S, fill=(150, 30, 40, 255), outline=LINE, width=4 * S)
    d.rounded_rectangle(B([20, 200, 600, 450]), 26 * S, fill=(90, 62, 46, 255), outline=LINE, width=LW)
    for row in range(3):                                          # fajos de billetes
        for k in range(6):
            x = 50 + k * 88
            y = 190 - row * 34
            d.rounded_rectangle(B([x, y, x + 80, y + 46]), 6 * S, fill=MONEY, outline=LINE, width=4 * S)
            d.rectangle(B([x + 32, y, x + 48, y + 46]), fill=(250, 250, 240, 255))
            d.ellipse(B([x + 8, y + 12, x + 28, y + 34]), fill=MONEY_D)
    d.rounded_rectangle(B([260, 300, 360, 340]), 10 * S, fill=GOLD, outline=LINE, width=4 * S)          # cerradura
    save_card(im, "maletin.png", w, h)
    face("maletin.png", "maletin_feliz.png", "sobrado", 0.5, 0.78, 0.42)
    face("maletin.png", "maletin_susto.png", "susto", 0.5, 0.78, 0.42)


def coin(d, x, y, r, tilt=1.0):
    """moneda de oro vista un poco de lado"""
    rr = r * tilt
    d.ellipse(B([x - r, y - rr + 6, x + r, y + rr + 6]), fill=GOLD_D, outline=LINE, width=4 * S)
    d.ellipse(B([x - r, y - rr, x + r, y + rr]), fill=GOLD, outline=LINE, width=4 * S)
    d.ellipse(B([x - r * 0.68, y - rr * 0.68, x + r * 0.68, y + rr * 0.68]), outline=GOLD_D, width=3 * S)


def moneda():
    w, h = 300, 300
    im, d = new(w, h)
    coin(d, 150, 146, 128)
    d.arc(B([60, 50, 170, 150]), 200, 280, fill=GOLD_L, width=10 * S)
    save_card(im, "moneda.png", w, h)
    for e in ("feliz", "susto", "sobrado", "dormido"):
        face("moneda.png", f"moneda_{e}.png", e, 0.5, 0.5, 0.6)


def pila(name, n, w, h, seed):
    """montón de monedas en forma de cerro: filas que se achican hacia arriba"""
    r = random.Random(seed)
    im, d = new(w, h)
    b = max(1, int(round((math.sqrt(8 * n + 1) - 1) / 2)))
    rad = min(46, (w - 20) / (b * 1.2 + 1), (h - 20) / (b * 0.8 + 1.2)) if b > 1 else 46
    for row in range(b):
        cnt = b - row
        y = h - rad * 0.7 - 8 - row * rad * 0.8
        x0 = w / 2 - (cnt - 1) * rad * 0.6
        for k in range(cnt):
            coin(d, x0 + k * rad * 1.2 + r.uniform(-4, 4), y + r.uniform(-3, 3), rad, 0.42)
    save_card(im, name, w, h)


def calendario(dia, name, rojo=False):
    w, h = 420, 460
    im, d = new(w, h)
    d.rounded_rectangle(B([20, 40, 400, 440]), 26 * S, fill=(255, 255, 255, 255), outline=LINE, width=LW)
    d.rounded_rectangle(B([20, 40, 400, 150]), 26 * S, fill=(230, 60, 70, 255) if not rojo else (40, 170, 90, 255), outline=LINE, width=LW)
    for x in (110, 310):
        d.rounded_rectangle(B([x - 14, 10, x + 14, 80]), 10 * S, fill=(180, 180, 190, 255), outline=LINE, width=4 * S)
    f = font(50)
    t = "DÍA"
    d.text(B([210 - f.getlength(t) / S / 2, 70]), t, font=f, fill=(255, 255, 255, 255))
    fb = font(170 if dia < 10 else 150, BLACK)
    t = str(dia)
    d.text(B([210 - fb.getlength(t) / S / 2, 170]), t, font=fb, fill=LINE)
    save_card(im, name, w, h)


def reloj():
    w, h = 420, 420
    im, d = new(w, h)
    d.ellipse(B([20, 20, 400, 400]), fill=(255, 214, 64, 255), outline=LINE, width=LW)
    d.ellipse(B([60, 60, 360, 360]), fill=(255, 255, 255, 255), outline=LINE, width=5 * S)
    fb = font(190, BLACK)
    d.text(B([210 - fb.getlength("3") / S / 2, 60]), "3", font=fb, fill=(230, 60, 70, 255))
    save_card(im, "reloj.png", w, h)


def curva():
    w, h = 640, 900
    im, d = new(w, h)
    d.rounded_rectangle(B([10, 10, 630, 890]), 30 * S, fill=(255, 255, 255, 255), outline=LINE, width=LW)
    d.text(B([60, 40]), "INTERÉS", font=font(60, BLACK), fill=(40, 170, 90, 255))
    d.text(B([60, 120]), "COMPUESTO", font=font(52, BLACK), fill=(40, 170, 90, 255))
    d.line(B([70, 800, 590, 800]), fill=LINE, width=6 * S)
    d.line(B([70, 800, 70, 230]), fill=LINE, width=6 * S)
    pts = [(70 + k * 17, 800 - 560 * 2 ** (k - 30)) for k in range(31)]
    d.line(B([v for p in pts for v in p]), fill=(40, 170, 90, 255), width=14 * S, joint="curve")
    coin(d, pts[-1][0], pts[-1][1] - 6, 36, 1.0)
    d.text(B([80, 820]), "DÍA 1", font=font(40), fill=LINE)
    d.text(B([440, 820]), "DÍA 30", font=font(40), fill=LINE)
    save_card(im, "curva.png", w, h)


def puerta():
    w, h = 420, 760
    im, d = new(w, h)
    d.rectangle(B([20, 20, 400, 750]), fill=(30, 18, 50, 255), outline=LINE, width=LW)
    d.polygon(B([60, 60, 300, 100, 300, 720, 60, 740]), fill=(200, 120, 70, 255), outline=LINE)
    d.line(B([60, 60, 300, 100, 300, 720, 60, 740, 60, 60]), fill=LINE, width=LW)
    d.ellipse(B([250, 390, 280, 420]), fill=GOLD, outline=LINE, width=3 * S)
    fx = font(44)
    d.rounded_rectangle(B([110, 140, 260, 200]), 10 * S, fill=(40, 170, 90, 255), outline=LINE, width=4 * S)
    d.text(B([126, 146]), "SALIDA", font=font(30), fill=(255, 255, 255, 255))
    save_card(im, "puerta.png", w, h)


def tiendita():
    w, h = 900, 700
    im, d = new(w, h)
    d.rectangle(B([40, 260, 860, 690]), fill=(250, 220, 170, 255), outline=LINE, width=LW)
    for k in range(9):                                               # toldo de rayas
        x = 20 + k * 96
        d.polygon(B([x, 120, x + 96, 120, x + 96, 230, x, 230]), fill=(230, 60, 70, 255) if k % 2 == 0 else (255, 255, 255, 255))
    d.line(B([20, 120, 884, 120, 884, 230, 20, 230, 20, 120]), fill=LINE, width=LW)
    d.text(B([300, 30]), "TIENDITA", font=font(70, BLACK), fill=(255, 214, 64, 255), stroke_width=6 * S, stroke_fill=LINE)
    d.rectangle(B([80, 480, 820, 690]), fill=(150, 95, 60, 255), outline=LINE, width=LW)      # mostrador
    for k in range(6):                                                # chicles
        x = 120 + k * 110
        d.rounded_rectangle(B([x, 410, x + 80, 480]), 14 * S, fill=[(255, 120, 190, 255), (90, 200, 230, 255), (140, 220, 120, 255)][k % 3], outline=LINE, width=4 * S)
    fp = font(40, BLACK)
    d.rounded_rectangle(B([620, 290, 820, 370]), 12 * S, fill=(255, 255, 255, 255), outline=LINE, width=4 * S)
    d.text(B([636, 304]), "$10", font=fp, fill=(230, 60, 70, 255))
    save_card(im, "tiendita.png", w, h)


# ------------------------------------------------------------------ stickers: moneda + número
def sticker(name, text, col=(255, 255, 255, 255), icon="moneda"):
    fb = font(64, BLACK)
    tw = fb.getlength(text) / S
    w, h = int(tw + 200), 150
    im, d = new(w, h)
    d.rounded_rectangle(B([6, 6, w - 6, h - 6]), 40 * S, fill=(39, 25, 37, 235), outline=(255, 255, 255, 255), width=5 * S)
    if icon == "moneda":
        coin(d, 80, 72, 44, 1.0)
    else:
        d.line(B([46, 40, 114, 108]), fill=(240, 70, 70, 255), width=16 * S)
        d.line(B([114, 40, 46, 108]), fill=(240, 70, 70, 255), width=16 * S)
    d.text(B([146, 26]), text, font=fb, fill=col)
    im.resize((w, h), Image.LANCZOS).save(os.path.join(STK, name + ".png"))


set_wall()
pedestal("pedestal_azul.png", (70, 150, 230, 255))
pedestal("pedestal_rosa.png", (240, 110, 170, 255))
maletin()
moneda()
pila("pila_1.png", 1, 160, 120, 1)
pila("pila_10.png", 12, 300, 160, 2)
pila("pila_15.png", 40, 520, 300, 3)
pila("pila_20.png", 90, 760, 420, 4)
pila("pila_25.png", 260, 1100, 700, 5)
pila("montana.png", 700, 1800, 1300, 6)
for dia in (1, 10, 15, 20, 25, 28):
    calendario(dia, f"cal_{dia}.png")
calendario(30, "cal_30.png", rojo=True)
reloj()
curva()
puerta()
tiendita()
for name, text, col in [("d10", "$5,12", None), ("d15", "$163", None), ("d20", "$5.242", None), ("d25", "$167.772", None),
                        ("d28", "$1.342.177", (255, 214, 64, 255)), ("d30", "$5.368.709", (255, 214, 64, 255))]:
    sticker(name, text, col or (255, 255, 255, 255))
sticker("perdio", "−$4.368.709", (255, 120, 120, 255), icon="x")
print("listo:", len(os.listdir(CARDS)), "cartas,", len(os.listdir(STK)), "stickers")
