"""Kit de los shorts de dinero (formato "¿Y si…?" con muñecos): dibuja la utilería, arma la escena,
compone la música y une el video final. Cada short tiene su carpeta con config.py; se corre:

    PY ../_dinero/kit.py <carpeta> world|scene|music|final|all

config.py define: NAME, TITLE, HOOK (2 líneas), BOARDS, STATIONS, SHOTS (uno por frase), EN (inglés por frase),
STICKERS, MARKS (build, climax, cta), TEASER (texto del cierre), FRAME0.
Todo es gratis (PIL + motor de sonido); solo la voz gastó créditos."""
import importlib.util, json, math, os, random, re, subprocess, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont

KIT = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(KIT, "..", ".."))
CANAL = os.path.join(ROOT, "canal")
PY = sys.executable
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
BLACK = os.path.join(ROOT, "ESPANOL", "centavo-short", "fonts", "ArchivoBlack-Regular.ttf")
CARITAS = os.path.join(ROOT, "_kit", "herramientas", "caritas.py")
LINE = (39, 25, 37, 255)
WHITE = (255, 255, 255, 255)
GOLD, GOLD_D, GOLD_L = (247, 196, 52, 255), (196, 140, 30, 255), (255, 232, 140, 255)
GREEN, RED, BLUE, PINK = (40, 170, 90, 255), (230, 60, 70, 255), (70, 150, 230, 255), (240, 110, 170, 255)
S = 2
LW = 7 * S


def load(folder):
    spec = importlib.util.spec_from_file_location("cfg", os.path.join(folder, "config.py"))
    m = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(m)
    m.HERE = folder
    m.CARDS = os.path.join(CANAL, m.NAME, "cards")
    os.makedirs(m.CARDS, exist_ok=True)
    os.makedirs(os.path.join(folder, "stickers"), exist_ok=True)
    return m


# =============================================================== dibujo
def new(w, h):
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    return im, ImageDraw.Draw(im)


def B(b):
    return [v * S for v in b]


def font(px, f=FONT):
    return ImageFont.truetype(f, int(px * S))


def fit_font(text, maxw, px, f=BLACK):
    while px > 10 and font(px, f).getlength(text) / S > maxw:
        px -= 2
    return font(px, f)


def coin(d, x, y, r, tilt=1.0):
    rr = r * tilt
    d.ellipse(B([x - r, y - rr + 6, x + r, y + rr + 6]), fill=GOLD_D, outline=LINE, width=4 * S)
    d.ellipse(B([x - r, y - rr, x + r, y + rr]), fill=GOLD, outline=LINE, width=4 * S)
    d.ellipse(B([x - r * 0.68, y - rr * 0.68, x + r * 0.68, y + rr * 0.68]), outline=GOLD_D, width=3 * S)


def bill(d, x, y, w, h):
    d.rounded_rectangle(B([x, y, x + w, y + h]), 6 * S, fill=(120, 196, 110, 255), outline=LINE, width=4 * S)
    d.ellipse(B([x + w * 0.38, y + h * 0.2, x + w * 0.62, y + h * 0.8]), fill=(70, 140, 70, 255))


class Drawer:
    def __init__(self, cfg):
        self.c = cfg

    def save(self, im, name, w, h):
        im.resize((w, h), Image.LANCZOS).save(os.path.join(self.c.CARDS, name))

    def face(self, src, dst, expr, cx, cy, tam):
        subprocess.run([PY, CARITAS, os.path.join(self.c.CARDS, src), os.path.join(self.c.CARDS, dst), expr, str(cx), str(cy), str(tam)],
                       check=True, capture_output=True)

    def faces(self, name, cx, cy, tam, exprs=("feliz", "susto", "sobrado", "enojado", "dormido")):
        for e in exprs:
            self.face(name + ".png", f"{name}_{e}.png", e, cx, cy, tam)

    # ---- fijo del canal de dinero
    def set_wall(self):
        if hasattr(self.c, "draw_set_wall"):      # mundo propio (p. ej. canal de misterio)
            return self.c.draw_set_wall(self)
        w, h = 1600, 600
        im, d = new(w, h)
        d.rectangle(B([0, 0, w, h]), fill=(40, 26, 92, 255))
        cx, cy = w / 2, h + 60
        for k in range(16):
            a0 = math.pi + k * math.pi / 16
            a1 = a0 + math.pi / 32
            col = (255, 120, 190, 255) if k % 2 else (90, 70, 200, 255)
            d.polygon(B([cx, cy, cx + 2000 * math.cos(a0), cy + 2000 * math.sin(a0), cx + 2000 * math.cos(a1), cy + 2000 * math.sin(a1)]), fill=col)
        for k in range(18):
            x = 50 + k * 88
            d.ellipse(B([x, 24, x + 40, 64]), fill=(255, 240, 160, 255), outline=LINE, width=4 * S)
        d.rectangle(B([0, h - 70, w, h]), fill=(30, 18, 70, 255))
        self.save(im, "set_wall.png", w, h)

    def pedestal(self, name, col):
        w, h = 360, 420
        im, d = new(w, h)
        d.polygon(B([40, 60, 320, 60, 290, 410, 70, 410]), fill=col)
        d.line(B([40, 60, 320, 60, 290, 410, 70, 410, 40, 60]), fill=LINE, width=LW, joint="curve")
        d.rounded_rectangle(B([20, 20, 340, 76]), 14 * S, fill=(255, 214, 64, 255), outline=LINE, width=LW)
        for k in range(5):
            y = 120 + k * 56
            d.ellipse(B([168, y, 192, y + 24]), fill=(255, 240, 160, 255), outline=LINE, width=3 * S)
        self.save(im, name, w, h)

    def board(self, name, top, big, col=RED, big_col=LINE):
        """pizarra: etiqueta arriba (en una franja de color) y número/texto grande"""
        w, h = 560, 620
        im, d = new(w, h)
        d.rounded_rectangle(B([20, 20, 540, 600]), 34 * S, fill=WHITE, outline=LINE, width=LW)
        d.rounded_rectangle(B([20, 20, 540, 170]), 34 * S, fill=col, outline=LINE, width=LW)
        d.rectangle(B([24 + LW / S, 120, 536 - LW / S, 166]), fill=col)
        lines = top.split("\n")
        ft = fit_font(max(lines, key=len), 470, 58, FONT)
        for i, ln in enumerate(lines):
            d.text(B([280 - ft.getlength(ln) / S / 2, 52 + i * 52 - (len(lines) - 1) * 24]), ln, font=ft, fill=WHITE)
        blines = big.split("\n")
        for i, ln in enumerate(blines):
            fb = fit_font(ln, 470, 150 if len(blines) == 1 else 104)
            hb = fb.getbbox(ln)
            y = 385 - (len(blines) * 120) / 2 + i * 120 if len(blines) > 1 else 385 - (hb[3] - hb[1]) / S / 2 - hb[1] / S
            d.text(B([280 - fb.getlength(ln) / S / 2, y]), ln, font=fb, fill=big_col)
        self.save(im, name, w, h)

    def maletin(self):
        w, h = 620, 470
        im, d = new(w, h)
        d.rounded_rectangle(B([40, 20, 580, 220]), 22 * S, fill=(70, 48, 36, 255), outline=LINE, width=LW)
        d.rounded_rectangle(B([70, 48, 550, 200]), 12 * S, fill=(150, 30, 40, 255), outline=LINE, width=4 * S)
        d.rounded_rectangle(B([20, 200, 600, 450]), 26 * S, fill=(90, 62, 46, 255), outline=LINE, width=LW)
        for row in range(3):
            for k in range(6):
                bill(d, 50 + k * 88, 190 - row * 34, 80, 46)
        d.rounded_rectangle(B([260, 300, 360, 340]), 10 * S, fill=GOLD, outline=LINE, width=4 * S)
        self.save(im, "maletin.png", w, h)
        self.faces("maletin", 0.5, 0.78, 0.42, ("sobrado", "susto", "feliz"))

    def pila(self, name, n, w, h, seed=1):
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
        self.save(im, name, w, h)

    def billetes(self, name, n, w, h, seed=2):
        """montón de billetes (deuda o dinero)"""
        r = random.Random(seed)
        im, d = new(w, h)
        bw, bh = 150, 70
        rows = max(1, int(h / 46) - 1)
        k = 0
        for row in range(rows):
            cnt = max(1, int((w - bw) / 110 * (1 - row / rows)) + 1)
            for j in range(cnt):
                x = (w - (cnt - 1) * 110 - bw) / 2 + j * 110 + r.uniform(-12, 12)
                y = h - bh - 8 - row * 40 + r.uniform(-4, 4)
                bill(d, x, y, bw, bh)
                k += 1
                if k >= n:
                    break
            if k >= n:
                break
        self.save(im, name, w, h)

    # ---- iconos por tema
    def tarjeta(self):
        w, h = 640, 420
        im, d = new(w, h)
        d.rounded_rectangle(B([20, 20, 620, 400]), 40 * S, fill=(60, 90, 200, 255), outline=LINE, width=LW)
        d.rectangle(B([20, 90, 620, 140]), fill=(30, 40, 90, 255))
        d.rounded_rectangle(B([70, 190, 170, 260]), 12 * S, fill=GOLD, outline=LINE, width=4 * S)
        for k in range(4):
            d.text(B([70 + k * 130, 300]), "••••", font=font(46), fill=WHITE)
        self.save(im, "tarjeta.png", w, h)
        self.faces("tarjeta", 0.62, 0.58, 0.42, ("sobrado", "feliz", "enojado"))

    def banco(self):
        w, h = 900, 760
        im, d = new(w, h)
        d.polygon(B([450, 20, 860, 220, 40, 220]), fill=(230, 230, 240, 255))
        d.line(B([450, 20, 860, 220, 40, 220, 450, 20]), fill=LINE, width=LW, joint="curve")
        d.rectangle(B([70, 220, 830, 270]), fill=(210, 210, 225, 255), outline=LINE, width=LW)
        for k in range(5):
            x = 120 + k * 150
            d.rectangle(B([x, 270, x + 60, 640]), fill=(240, 240, 248, 255), outline=LINE, width=5 * S)
        d.rectangle(B([40, 640, 860, 740]), fill=(210, 210, 225, 255), outline=LINE, width=LW)
        d.text(B([330, 120]), "BANCO", font=font(66, BLACK), fill=LINE)
        self.save(im, "banco.png", w, h)
        self.faces("banco", 0.5, 0.62, 0.5, ("sobrado", "feliz"))

    def telefono(self, txt="PRESTA\nYA", precio="$3.000"):
        w, h = 420, 760
        im, d = new(w, h)
        d.rounded_rectangle(B([20, 20, 400, 740]), 60 * S, fill=(40, 40, 52, 255), outline=LINE, width=LW)
        d.rounded_rectangle(B([50, 90, 370, 650]), 20 * S, fill=(90, 200, 130, 255))
        d.rounded_rectangle(B([150, 46, 270, 66]), 10 * S, fill=(20, 20, 30, 255))
        ft = font(64, BLACK)
        for i, ln in enumerate(txt.split("\n")):
            d.text(B([210 - ft.getlength(ln) / S / 2, 150 + i * 80]), ln, font=ft, fill=WHITE, stroke_width=4 * S, stroke_fill=LINE)
        d.rounded_rectangle(B([90, 520, 330, 600]), 20 * S, fill=GOLD, outline=LINE, width=4 * S)
        fb = font(40, BLACK)
        d.text(B([210 - fb.getlength(precio) / S / 2, 534]), precio, font=fb, fill=LINE)
        self.save(im, "telefono.png", w, h)
        self.faces("telefono", 0.5, 0.48, 0.6, ("sobrado", "feliz"))

    def taza(self, txt="CAFÉ"):
        w, h = 520, 520
        im, d = new(w, h)
        for k in range(3):
            x = 170 + k * 70
            d.arc(B([x - 20, 20, x + 20, 140]), 100, 260, fill=(255, 255, 255, 200), width=8 * S)
        d.ellipse(B([340, 220, 480, 360]), outline=LINE, width=22 * S)
        d.ellipse(B([340, 220, 480, 360]), outline=(250, 250, 250, 255), width=12 * S)
        d.polygon(B([60, 160, 400, 160, 360, 490, 100, 490]), fill=(250, 250, 250, 255))
        d.line(B([60, 160, 400, 160, 360, 490, 100, 490, 60, 160]), fill=LINE, width=LW, joint="curve")
        d.ellipse(B([60, 130, 400, 190]), fill=(120, 72, 40, 255), outline=LINE, width=LW)
        d.rectangle(B([92, 270, 372, 330]), fill=(200, 80, 60, 255))
        fw = font(46, BLACK)
        d.text(B([232 - fw.getlength(txt) / S / 2, 274]), txt, font=fw, fill=WHITE)
        self.save(im, "taza.png", w, h)
        self.faces("taza", 0.44, 0.75, 0.42, ("sobrado", "feliz"))

    def casa(self):
        w, h = 900, 800
        im, d = new(w, h)
        d.rectangle(B([120, 340, 780, 780]), fill=(250, 210, 120, 255), outline=LINE, width=LW)
        d.polygon(B([450, 40, 860, 360, 40, 360]), fill=(200, 80, 60, 255))
        d.line(B([450, 40, 860, 360, 40, 360, 450, 40]), fill=LINE, width=LW, joint="curve")
        d.rectangle(B([380, 540, 520, 780]), fill=(140, 90, 50, 255), outline=LINE, width=LW)
        for x in (180, 600):
            d.rectangle(B([x, 430, x + 120, 530]), fill=(150, 210, 250, 255), outline=LINE, width=5 * S)
        self.save(im, "casa.png", w, h)

    def hormigas(self):
        """hileras de hormigas cargando monedas (gasto hormiga)"""
        w, h = 1200, 260
        im, d = new(w, h)
        for k in range(6):
            x = 60 + k * 190
            y = 170
            for j, rx in enumerate((0, 38, 76)):
                d.ellipse(B([x + rx, y, x + rx + 44, y + 36]), fill=(60, 30, 30, 255), outline=LINE, width=3 * S)
            for j in range(3):
                lx = x + 20 + j * 38
                d.line(B([lx, y + 30, lx - 12, y + 66]), fill=LINE, width=4 * S)
                d.line(B([lx + 10, y + 30, lx + 22, y + 66]), fill=LINE, width=4 * S)
            coin(d, x + 60, y - 50, 40, 0.9)
        self.save(im, "hormigas.png", w, h)

    def alcancia(self):
        w, h = 620, 480
        im, d = new(w, h)
        d.ellipse(B([60, 80, 540, 420]), fill=(250, 150, 190, 255), outline=LINE, width=LW)
        d.ellipse(B([480, 200, 600, 300]), fill=(250, 150, 190, 255), outline=LINE, width=LW)
        for x in (140, 400):
            d.rectangle(B([x, 380, x + 60, 460]), fill=(250, 150, 190, 255), outline=LINE, width=5 * S)
        d.rectangle(B([250, 90, 350, 110]), fill=LINE)
        d.polygon(B([150, 110, 210, 40, 240, 120]), fill=(250, 150, 190, 255), outline=LINE)
        self.save(im, "alcancia.png", w, h)
        self.faces("alcancia", 0.62, 0.45, 0.42, ("feliz", "susto"))

    def lavadora(self):
        w, h = 460, 560
        im, d = new(w, h)
        d.rounded_rectangle(B([30, 30, 430, 530]), 28 * S, fill=(245, 245, 250, 255), outline=LINE, width=LW)
        d.rectangle(B([30, 30, 430, 130]), fill=(200, 215, 235, 255), outline=LINE, width=5 * S)
        for x in (80, 140):
            d.ellipse(B([x, 62, x + 36, 98]), fill=RED if x == 80 else GREEN, outline=LINE, width=4 * S)
        d.rounded_rectangle(B([270, 66, 400, 96]), 8 * S, fill=(40, 40, 60, 255))
        d.ellipse(B([90, 180, 370, 460]), fill=(160, 160, 175, 255), outline=LINE, width=LW)
        d.ellipse(B([120, 210, 340, 430]), fill=(120, 190, 240, 255), outline=LINE, width=5 * S)
        d.chord(B([120, 210, 340, 430]), 20, 160, fill=(80, 150, 220, 255))
        for x, y in ((170, 300), (230, 330), (280, 290)):
            d.ellipse(B([x, y, x + 26, y + 26]), fill=(235, 245, 255, 255), outline=(60, 110, 170, 255), width=2 * S)
        self.save(im, "lavadora.png", w, h)
        self.faces("lavadora", 0.5, 0.58, 0.36, ("feliz", "sobrado", "susto"))

    def garrafon(self):
        w, h = 380, 560
        im, d = new(w, h)
        d.rounded_rectangle(B([150, 20, 230, 90]), 10 * S, fill=(70, 130, 220, 255), outline=LINE, width=5 * S)
        d.polygon(B([150, 90, 230, 90, 330, 170, 50, 170]), fill=(150, 205, 245, 255), outline=LINE)
        d.rounded_rectangle(B([40, 160, 340, 540]), 40 * S, fill=(150, 205, 245, 255), outline=LINE, width=LW)
        for y in (250, 450):
            d.line(B([46, y, 334, y]), fill=(100, 165, 225, 255), width=6 * S)
        d.rounded_rectangle(B([70, 300, 310, 400]), 10 * S, fill=WHITE, outline=LINE, width=4 * S)
        d.text(B([190, 350])[:2], "AGUA", font=ImageFont.truetype(BLACK, 44 * S), fill=(40, 100, 200, 255), anchor="mm")
        d.line(B([90, 190, 90, 500]), fill=(225, 245, 255, 255), width=10 * S)
        self.save(im, "garrafon.png", w, h)
        self.faces("garrafon", 0.5, 0.33, 0.3, ("feliz", "sobrado"))

    def letrero_p(self):
        w, h = 360, 640
        im, d = new(w, h)
        d.rectangle(B([160, 300, 200, 630]), fill=(150, 150, 160, 255), outline=LINE, width=5 * S)
        d.rounded_rectangle(B([30, 20, 330, 320]), 30 * S, fill=(40, 100, 210, 255), outline=LINE, width=LW)
        d.rounded_rectangle(B([52, 42, 308, 298]), 22 * S, outline=WHITE, width=5 * S)
        d.text(B([180, 175])[:2], "P", font=ImageFont.truetype(BLACK, 200 * S), fill=WHITE, anchor="mm")
        self.save(im, "letrero_p.png", w, h)
        self.faces("letrero_p", 0.5, 0.24, 0.42, ("feliz", "sobrado"))

    def barras(self, name, vals, labels, col=RED, title=""):
        w, h = 640, 900
        im, d = new(w, h)
        d.rounded_rectangle(B([10, 10, 630, 890]), 30 * S, fill=WHITE, outline=LINE, width=LW)
        if title:
            ft = fit_font(title, 560, 56)
            d.text(B([320 - ft.getlength(title) / S / 2, 40]), title, font=ft, fill=col)
        top, base = 170, 790
        n = len(vals)
        bw = 460 / n
        mx = max(vals)
        for i, v in enumerate(vals):
            x = 90 + i * bw
            y = base - (base - top) * v / mx
            d.rounded_rectangle(B([x + 6, y, x + bw - 6, base]), 8 * S, fill=col, outline=LINE, width=4 * S)
            fl = fit_font(labels[i], bw - 4, 30, FONT)
            d.text(B([x + bw / 2 - fl.getlength(labels[i]) / S / 2, base + 14]), labels[i], font=fl, fill=LINE)
        d.line(B([70, base, 590, base]), fill=LINE, width=6 * S)
        self.save(im, name, w, h)

    def curva(self, title="INTERÉS\nCOMPUESTO"):
        w, h = 640, 900
        im, d = new(w, h)
        d.rounded_rectangle(B([10, 10, 630, 890]), 30 * S, fill=WHITE, outline=LINE, width=LW)
        for i, ln in enumerate(title.split("\n")):
            ft = fit_font(ln, 520, 60)
            d.text(B([60, 40 + i * 78]), ln, font=ft, fill=GREEN)
        d.line(B([70, 800, 590, 800]), fill=LINE, width=6 * S)
        d.line(B([70, 800, 70, 230]), fill=LINE, width=6 * S)
        pts = [(70 + k * 17, 800 - 560 * (1.08 ** k - 1) / (1.08 ** 30 - 1)) for k in range(31)]
        d.line(B([v for p in pts for v in p]), fill=GREEN, width=14 * S, joint="curve")
        coin(d, pts[-1][0], pts[-1][1] - 6, 36, 1.0)
        self.save(im, "curva.png", w, h)

    def cama(self):
        w, h = 900, 560
        im, d = new(w, h)
        d.rounded_rectangle(B([40, 40, 860, 380]), 40 * S, fill=(150, 95, 60, 255), outline=LINE, width=LW)
        d.rounded_rectangle(B([20, 300, 880, 470]), 24 * S, fill=(250, 250, 255, 255), outline=LINE, width=LW)
        d.rounded_rectangle(B([20, 330, 880, 540]), 30 * S, fill=(90, 120, 220, 255), outline=LINE, width=LW)
        self.save(im, "cama.png", w, h)
        w2, h2 = 900, 300
        im, d = new(w2, h2)
        d.rounded_rectangle(B([20, 20, 880, 280]), 30 * S, fill=(90, 120, 220, 255), outline=LINE, width=LW)
        for k in range(5):
            bill(d, 90 + k * 150, 80, 110, 52)
        self.save(im, "manta.png", w2, h2)

    def reloj(self):
        w, h = 600, 640
        im, d = new(w, h)
        for x in (150, 450):
            d.ellipse(B([x - 70, 20, x + 70, 130]), fill=(230, 60, 70, 255), outline=LINE, width=LW)
        d.ellipse(B([40, 60, 560, 580]), fill=(250, 250, 250, 255), outline=LINE, width=LW)
        d.ellipse(B([80, 100, 520, 540]), outline=(230, 60, 70, 255), width=10 * S)
        for k in range(12):
            a = k * math.pi / 6
            d.line(B([300 + 190 * math.cos(a), 320 + 190 * math.sin(a), 300 + 215 * math.cos(a), 320 + 215 * math.sin(a)]), fill=LINE, width=6 * S)
        d.line(B([300, 320, 300, 170]), fill=LINE, width=10 * S)
        d.line(B([300, 320, 410, 320]), fill=LINE, width=10 * S)
        d.line(B([120, 560, 90, 630, 510, 630, 480, 560]), fill=LINE, width=8 * S)
        self.save(im, "reloj.png", w, h)
        self.faces("reloj", 0.5, 0.62, 0.42, ("susto", "feliz", "sobrado", "dormido"))

    def auto(self):
        w, h = 900, 520
        im, d = new(w, h)
        d.polygon(B([220, 90, 640, 90, 760, 250, 120, 250]), fill=(230, 60, 70, 255))
        d.line(B([220, 90, 640, 90, 760, 250, 120, 250, 220, 90]), fill=LINE, width=LW, joint="curve")
        d.polygon(B([250, 120, 420, 120, 420, 240, 170, 240]), fill=(170, 220, 250, 255), outline=LINE)
        d.polygon(B([450, 120, 620, 120, 710, 240, 450, 240]), fill=(170, 220, 250, 255), outline=LINE)
        d.rounded_rectangle(B([30, 230, 870, 400]), 50 * S, fill=(230, 60, 70, 255), outline=LINE, width=LW)
        d.ellipse(B([820, 270, 860, 310]), fill=(255, 240, 160, 255), outline=LINE, width=4 * S)
        for x in (210, 690):
            d.ellipse(B([x - 95, 320, x + 95, 510]), fill=(40, 40, 52, 255), outline=LINE, width=LW)
            d.ellipse(B([x - 45, 370, x + 45, 460]), fill=(200, 200, 210, 255), outline=LINE, width=4 * S)
        self.save(im, "auto.png", w, h)
        self.faces("auto", 0.5, 0.6, 0.3, ("susto", "feliz", "sobrado"))

    def balon(self):
        w, h = 520, 520
        im, d = new(w, h)
        cx, cy, r = 260, 260, 235
        d.ellipse(B([cx - r, cy - r, cx + r, cy + r]), fill=WHITE, outline=LINE, width=LW)
        def pent(x, y, rr, rot=-90):
            return B(sum(([x + rr * math.cos(math.radians(rot + k * 72)), y + rr * math.sin(math.radians(rot + k * 72))] for k in range(5)), []))
        d.polygon(pent(cx, cy - 150, 52), fill=(40, 40, 52, 255))
        for a in (162, 234, 306, 18):
            x, y = cx + 175 * math.cos(math.radians(a)), cy - 30 + 175 * math.sin(math.radians(a)) * 0.9
            d.polygon(pent(x, y, 46, a + 90), fill=(40, 40, 52, 255))
        d.ellipse(B([cx - r, cy - r, cx + r, cy + r]), outline=LINE, width=LW)
        self.save(im, "balon.png", w, h)
        self.faces("balon", 0.5, 0.55, 0.42, ("feliz", "susto", "sobrado"))

    def trofeo(self):
        w, h = 460, 600
        im, d = new(w, h)
        d.arc(B([20, 90, 160, 280]), 90, 270, fill=GOLD_D, width=16 * S)
        d.arc(B([300, 90, 440, 280]), 270, 90, fill=GOLD_D, width=16 * S)
        d.pieslice(B([70, -120, 390, 380]), 0, 180, fill=GOLD, outline=LINE, width=LW)
        d.rectangle(B([70, 60, 390, 130]), fill=GOLD, outline=None)
        d.line(B([70, 60, 70, 130]), fill=LINE, width=LW)
        d.line(B([390, 60, 390, 130]), fill=LINE, width=LW)
        d.line(B([66, 60, 394, 60]), fill=LINE, width=LW)
        d.rectangle(B([200, 380, 260, 470]), fill=GOLD_D, outline=LINE, width=5 * S)
        d.rounded_rectangle(B([110, 460, 350, 580]), 14 * S, fill=(120, 70, 40, 255), outline=LINE, width=LW)
        d.rounded_rectangle(B([150, 495, 310, 545]), 8 * S, fill=GOLD_L, outline=LINE, width=3 * S)
        d.line(B([120, 100, 140, 300]), fill=GOLD_L, width=12 * S)
        self.save(im, "trofeo.png", w, h)
        self.faces("trofeo", 0.5, 0.3, 0.42, ("feliz", "susto", "sobrado"))

    def piramide(self):
        w, h = 760, 520
        im, d = new(w, h)
        d.polygon(B([20, 500, 380, 30, 740, 500]), fill=(240, 200, 110, 255), outline=LINE)
        d.polygon(B([380, 30, 740, 500, 470, 500]), fill=(210, 165, 80, 255))
        for k in range(1, 7):
            y = 30 + k * 67
            x0 = 380 - (y - 30) * 360 / 470
            x1 = 380 + (y - 30) * 360 / 470
            d.line(B([x0, y, x1, y]), fill=(180, 135, 60, 255), width=3 * S)
        d.line(B([20, 500, 380, 30, 740, 500, 20, 500]), fill=LINE, width=LW, joint="curve")
        self.save(im, "piramide.png", w, h)
        self.faces("piramide", 0.45, 0.62, 0.3, ("susto", "dormido"))

    def torta(self):
        w, h = 620, 560
        im, d = new(w, h)
        d.ellipse(B([30, 470, 590, 550]), fill=(235, 235, 245, 255), outline=LINE, width=5 * S)
        d.rectangle(B([80, 250, 540, 490]), fill=(170, 105, 60, 255))
        d.rectangle(B([80, 350, 540, 380]), fill=(250, 240, 230, 255))
        d.ellipse(B([80, 450, 540, 530]), fill=(170, 105, 60, 255))
        d.line(B([80, 250, 80, 490]), fill=LINE, width=LW)
        d.line(B([540, 250, 540, 490]), fill=LINE, width=LW)
        d.arc(B([80, 450, 540, 530]), 0, 180, fill=LINE, width=LW)
        d.ellipse(B([80, 200, 540, 300]), fill=(250, 170, 200, 255), outline=LINE, width=LW)
        for k in range(7):
            x = 110 + k * 66
            d.ellipse(B([x - 22, 268, x + 22, 318]), fill=(250, 170, 200, 255))
        for x, y in ((200, 230), (310, 215), (420, 232)):
            d.ellipse(B([x - 22, y - 22, x + 22, y + 22]), fill=(220, 40, 60, 255), outline=LINE, width=4 * S)
        d.rectangle(B([300, 110, 322, 215]), fill=(120, 190, 250, 255), outline=LINE, width=4 * S)
        d.ellipse(B([296, 60, 326, 112]), fill=(255, 200, 60, 255), outline=LINE, width=3 * S)
        self.save(im, "torta.png", w, h)
        self.faces("torta", 0.5, 0.75, 0.42, ("feliz", "sobrado", "susto"))

    def boveda(self):
        w, h = 700, 700
        im, d = new(w, h)
        d.rounded_rectangle(B([20, 20, 680, 680]), 40 * S, fill=(150, 155, 170, 255), outline=LINE, width=LW)
        d.ellipse(B([110, 110, 590, 590]), fill=(190, 195, 210, 255), outline=LINE, width=LW)
        d.ellipse(B([290, 290, 410, 410]), fill=(120, 125, 140, 255), outline=LINE, width=LW)
        for k in range(4):
            a = k * math.pi / 2 + math.pi / 4
            d.line(B([350, 350, 350 + 190 * math.cos(a), 350 + 190 * math.sin(a)]), fill=LINE, width=14 * S)
        self.save(im, "boveda.png", w, h)

    def sticker(self, name, text, col=WHITE, icon="moneda"):
        fb = font(64, BLACK)
        tw = fb.getlength(text) / S
        w, h = int(tw + 200), 150
        im, d = new(w, h)
        d.rounded_rectangle(B([6, 6, w - 6, h - 6]), 40 * S, fill=(39, 25, 37, 235), outline=WHITE, width=5 * S)
        if icon == "moneda":
            coin(d, 80, 72, 44, 1.0)
        elif icon == "luna":
            d.ellipse(B([36, 28, 124, 116]), fill=(245, 245, 200, 255))
            d.ellipse(B([62, 18, 140, 100]), fill=(39, 25, 37, 255))
        elif icon == "ojos":
            for ex in (58, 102):
                d.ellipse(B([ex - 18, 56, ex + 18, 88]), fill=(255, 230, 80, 255))
                d.ellipse(B([ex - 5, 58, ex + 5, 86]), fill=(39, 25, 37, 255))
        elif icon == "x":
            d.line(B([46, 40, 114, 108]), fill=(240, 70, 70, 255), width=16 * S)
            d.line(B([114, 40, 46, 108]), fill=(240, 70, 70, 255), width=16 * S)
        else:
            d.polygon(B([40, 100, 80, 40, 120, 100]), fill=(90, 220, 120, 255), outline=WHITE)
        d.text(B([146, 26]), text, font=fb, fill=col)
        im.resize((w, h), Image.LANCZOS).save(os.path.join(self.c.HERE, "stickers", name + ".png"))


def world(cfg):
    dr = Drawer(cfg)
    dr.set_wall()
    dr.pedestal("pedestal_azul.png", BLUE)
    dr.pedestal("pedestal_rosa.png", PINK)
    for icon in cfg.ICONS:
        if isinstance(icon, tuple):
            getattr(dr, icon[0])(*icon[1:])
        else:
            getattr(dr, icon)()
    if hasattr(cfg, "draw"):                 # utilería propia del short
        cfg.draw(dr)
    for name, (top, big, *col) in cfg.BOARDS.items():
        dr.board(name + ".png", top, big, *(col or [RED]))
    for name, args in getattr(cfg, "CHARTS", {}).items():
        dr.barras(name + ".png", *args)
    for name, text, *rest in cfg.STICKERS_IMG:
        dr.sticker(name, text, *rest)
    print("mundo:", len(os.listdir(cfg.CARDS)), "cartas")


# =============================================================== tiempos
def words(cfg):
    return json.load(open(os.path.join(cfg.HERE, "voice", "words_raw.json"), encoding="utf-8"))


def phrases(cfg):
    W = words(cfg)
    ph, cur = [], []
    for i, w in enumerate(W):
        cur.append(i)
        if re.search(r"[,.:?!]$", w["w"]):
            ph.append(cur)
            cur = []
    if cur:
        ph.append(cur)
    return ph


def voice_dur(cfg):
    out = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0",
                          os.path.join(cfg.HERE, "voice", "original.mp3")], capture_output=True, text=True).stdout
    return float(out)


def end_time(cfg):
    return round(max(60.6, voice_dur(cfg) + getattr(cfg, "TAIL", 3.0)), 2)


# =============================================================== escena
LOCS = [0, 80, 160, -80, -160, 240, -240]
PED_H = 1.4


def scene(cfg):
    W = words(cfg)
    PH = phrases(cfg)
    END = end_time(cfg)
    assert len(cfg.SHOTS) == len(PH), f"{len(cfg.SHOTS)} planos para {len(PH)} frases"
    C_ = cfg.NAME + "/cards/"
    props, chars, shots = [], [], []

    def card(img, x, y, z, w, h):
        return {"type": "plane", "image": (img if "/" in img else C_ + img), "pos": [x, y, z], "size": [w, h], "rotY": 0}

    sizes = {}

    def size_of(img, h_world):
        p = os.path.join(CANAL, img) if "/" in img else os.path.join(cfg.CARDS, img)
        if img not in sizes:
            sizes[img] = Image.open(p).size
        w, h = sizes[img]
        return h_world * w / h, h_world

    # estaciones: cada una en su lugar del estudio (6 por locación, cada 7 unidades)
    st_pos = {}
    slots = [(L, dx) for L in (0, 80, 160) for dx in (-17.5, -10.5, -3.5, 3.5, 10.5, 17.5)]
    for k, (sid, st) in enumerate(cfg.STATIONS.items()):
        L, dx = slots[k]
        x = L + dx
        st_pos[sid] = x
        for p in st.get("props", []):
            img, hw, dxp, dz = p[0], p[1], p[2], p[3]
            ped = len(p) > 4 and p[4]
            if ped:
                props.append(card(f"pedestal_{ped}.png", x + dxp, 0, dz, 1.2, PED_H))
                w, h = size_of(img, hw)
                props.append(card(img, x + dxp, PED_H - 0.08, dz + 0.02, w, h))
            else:
                w, h = size_of(img, hw)
                props.append(card(img, x + dxp, st.get("y", 0) if len(p) <= 5 else p[5], dz, w, h))
        who = st.get("who", "hero")
        if who:
            c = {"id": sid, "puppet": "puppets/" + who, "pos": [x + st.get("hx", 0), st.get("hy", 0), st.get("hz", 0.2)],
                 "height": st.get("h", 1.75 if who != "hero" else 1.8), "face": st.get("face", "neutral")}
            if st.get("flip"):
                c["flip"] = True
            chars.append(c)
        for cid, pup, hx2, face2, *fl in st.get("extra", []):   # segundo personaje en la misma estación
            c2 = {"id": cid, "puppet": "puppets/" + pup, "pos": [x + hx2, 0, 0.2], "height": 1.75 if pup != "hero" else 1.8, "face": face2}
            if fl and fl[0]:
                c2["flip"] = True
            if len(fl) > 1:                                  # {"hy":…, "hz":…, "h":…} (p. ej. un ovni en el cielo)
                c2["pos"] = [c2["pos"][0], fl[1].get("hy", 0), fl[1].get("hz", 0.2)]
                c2["height"] = fl[1].get("h", c2["height"])
            chars.append(c2)
    for L in (0, 80, 160):
        props += [{"type": "box", "pos": [L, 0, -1], "size": [46, 0.04, 22], "color": getattr(cfg, "FLOOR", "#7a48be")},
                  card("set_wall.png", L - 11, 0, -4.5, 24, 9), card("set_wall.png", L + 11, 0, -4.5, 24, 9)]
    # pared de pizarras (C=-80 y -160): solo primeros planos
    wall_pos = {}
    names = list(cfg.WALL)
    for k, img in enumerate(names):
        L = -80 if k < 12 else -160
        x = L - 16.5 + (k % 12) * 3
        wall_pos[img] = x
        w, h = size_of(img, 2.3 if img.startswith("chart") or img in ("curva.png",) else 1.9)
        props.append(card(img, x, 0.9, -3.0, w, h))
    for L in (-80, -160):
        props += [{"type": "box", "pos": [L, 0, -1], "size": [46, 0.04, 22], "color": getattr(cfg, "ROOM", "#3b2a80")},
                  {"type": "wall", "pos": [L, 0, -3.2], "size": [44, 5.0, 0.3], "color": getattr(cfg, "ROOM", "#3b2a80")}]

    def at(i):
        return round(max(0.0, W[i]["s"] - 0.08), 2) if i else 0.0

    sgn = 1
    for k, (idx, sh) in enumerate(zip(PH, cfg.SHOTS)):
        sgn = -sgn
        start = at(idx[0]) if k else 0.0
        kind = sh[0]
        if kind == "=":           # sigue el plano anterior (frases muy cortas)
            continue
        o = dict(sh[2]) if len(sh) > 2 else {}
        acts = o.pop("acts", [])
        if kind == "st":          # plano de una estación (personaje + utilería)
            sid = sh[1]
            stn = cfg.STATIONS[sid]
            pdx = [p[2] for p in stn.get("props", [])]
            mid = (stn.get("hx", 0) + (sum(pdx) / len(pdx) if pdx else 0)) / 2
            x = st_pos[sid] + o.pop("dx", mid)
            dist = o.pop("dist", 6.6)
            s = {"start": start, "anchor": [x, o.pop("ay", 1.25), -0.3], "distance": dist, "yaw": o.pop("yaw", 6 * sgn),
                 "pitch": o.pop("pitch", 4), "zoom": o.pop("zoom", 9), "pan": o.pop("pan", [10 * sgn, 0]), "frameY": 0.0}
        elif kind == "face":      # primer plano del personaje
            s = {"start": start, "target": sh[1], "headWidth": o.pop("hw", 0.32), "yaw": o.pop("yaw", 10 * sgn),
                 "zoom": o.pop("zoom", 12), "pan": o.pop("pan", [-8 * sgn, 0])}
        elif kind == "prop":      # primer plano de un objeto de una estación (sobre pedestal o en el piso)
            sid = sh[1]
            s = {"start": start, "anchor": [st_pos[sid] + o.pop("dx", 0), o.pop("ay", PED_H + 0.5), o.pop("az", -0.6)],
                 "distance": o.pop("dist", 2.6), "yaw": o.pop("yaw", 6 * sgn), "zoom": o.pop("zoom", 14),
                 "pan": o.pop("pan", [-8 * sgn, 0]), "frameY": 0.0}
        elif kind == "wall":      # primer plano de una pizarra
            img = sh[1] + ".png"
            w, h = size_of(img, 2.3 if img.startswith("chart") or img == "curva.png" else 1.9)
            s = {"start": start, "anchor": [wall_pos[img], 0.9 + h / 2, -3.0], "distance": o.pop("dist", 4.3 * h / 1.9),
                 "yaw": o.pop("yaw", 4 * sgn), "zoom": o.pop("zoom", 4), "pan": o.pop("pan", [0, 6]), "frameY": 0.0}
        else:
            raise ValueError(kind)
        s.update(o)
        s["actions"] = [dict(at=a[0], who=a[1], **a[2]) for a in acts]
        for act in s["actions"]:                 # "dto": moverse relativo a su lugar
            if "dto" in act:
                c0 = next(c for c in chars if c["id"] == act["who"])["pos"]
                dv = act.pop("dto")
                act["to"] = [round(c0[i] + dv[i], 3) for i in range(3)]
        shots.append(s)

    def loc(s):
        x = next(c for c in chars if c["id"] == s["target"])["pos"][0] if "target" in s else s["anchor"][0]
        return round(x / 80)

    for a, b in zip(shots, shots[1:]):
        if "out" in a:
            continue
        a["out"] = "cut" if loc(a) == loc(b) or abs(b["start"] - a["start"]) < 1.2 else "dissolve"
        if a["out"] == "dissolve":
            a["outDur"] = 0.3
    MOODS = {"show": {"sun": {"azimuth": 30, "elevation": 55, "color": "#fff0d8", "intensity": 2.4},
                      "sky": {"top": "#2a1a6e", "horizon": "#ff8ac2"},
                      "fill": {"sky": "#b8a6ff", "ground": "#6a3b6e", "intensity": 1.5}, "exposure": 1.1}}
    MOODS = getattr(cfg, "MOODS", MOODS)
    sc = {"fps": 30, "audio": {"voice": cfg.NAME + "/audio/voice.mp3"}, "words": cfg.NAME + "/audio/words.json",
          "captions": False, "moods": MOODS, "lighting": [{"t": 0, "mood": next(iter(MOODS)), "fade": 0.2}],
          "ground": getattr(cfg, "GROUND", {"texture": "textures/piso_concurso.jpg", "repeat": [120, 120]}),
          "backdrop": getattr(cfg, "BACKDROP", {"image": "bg/town.jpg", "blur": 3}), "ink": {"set": 4},
          "characters": chars, "props": props, "shots": shots, "end": END}
    out = os.path.join(CANAL, cfg.NAME + ".json")
    json.dump(sc, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    # audio del stage
    v = os.path.join(cfg.HERE, "voice")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(v, "original.mp3"), "-ac", "1", "-ar", "48000", os.path.join(v, "voice.wav")], check=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(v, "voice.wav"), "-b:a", "192k", os.path.join(v, "voice.mp3")], check=True)
    subprocess.run([PY, os.path.join(ROOT, "_kit", "herramientas", "palabras_stage.py"), os.path.join(v, "words_raw.json"),
                    os.path.join(v, "voice.wav"), os.path.join(CANAL, cfg.NAME, "audio")], check=True, capture_output=True)
    print(len(shots), "planos,", END, "s ->", out)


# =============================================================== música
def music(cfg):
    if getattr(cfg, "MUSIC", "") == "misterio":
        return music_misterio(cfg)
    if getattr(cfg, "MUSIC", "") == "terror":
        return music_terror(cfg)
    sys.path.insert(0, os.path.join(ROOT, "_kit", "motor_sonido"))
    from dsp import SR, rng, place, write_wav, lp, norm_to, integrated, dbg, read_wav
    from instruments import m2f, pluck, glock, pad, snare, snare_roll, cymbal, brass, timpani, triangle
    import sfx_gen as fx
    W = words(cfg)
    PH = phrases(cfg)
    VOZ = voice_dur(cfg)
    TOTAL = end_time(cfg)
    t_of = lambda i: W[i]["s"]
    T1 = t_of(PH[1][0])                        # fin del gancho
    TB, TC, TCTA = (t_of(PH[i][0]) for i in cfg.MARKS)   # empieza a crecer, clímax, llamado a la acción
    B = 60 / 100.0
    r = rng(cfg.SEED if hasattr(cfg, "SEED") else 11)
    mus = np.zeros((2, int(TOTAL * SR) + SR))

    def beats(t0, t1):
        k = int(np.ceil(t0 / B))
        while k * B < t1:
            yield k, k * B
            k += 1

    DO = [[48, 55, 64], [45, 52, 60], [41, 48, 57], [43, 50, 59]]
    if getattr(cfg, "MINOR", False):
        DO = [[45, 52, 60], [41, 48, 57], [43, 50, 59], [40, 47, 56]]
    RE = [[c + 2 for c in ch] for ch in DO]
    mel = [72, 76, 79, 76, 74, 77, 81, 77, 72, 76, 79, 84, 83, 79, 74, 71]
    for k, t in beats(0, T1):                                     # gancho: pulso con tensión
        ch = DO[(k // 4) % 4]
        place(mus, pluck(m2f(ch[0] - 12), 0.8, r, 0.5), t, 0.9)
        if k % 2:
            place(mus, pluck(m2f(ch[2] + 12), 0.4, r, 0.4), t, 0.5)
    place(mus, timpani(m2f(43), 0.8, r), T1 - 0.05, 0.7)
    for k, t in beats(T1, TB):                                    # juguetón
        ch = DO[(k // 4) % 4]
        place(mus, pluck(m2f(ch[0] - 12), 0.75, r, 0.6), t, 0.9)
        place(mus, pluck(m2f(ch[1]), 0.35, r, 0.4), t + B / 2, 0.5)
        place(mus, pluck(m2f(ch[2]), 0.35, r, 0.4), t + B / 2, 0.5)
        if k % 2 == 0:
            place(mus, glock(m2f(mel[(k // 2) % len(mel)]), 0.35, r, 1.0), t, 0.35)
    for k, t in beats(TB, TC - 2.4):                              # crece
        ch = DO[(k // 4) % 4]
        u = (t - TB) / max(0.1, TC - TB)
        place(mus, pluck(m2f(ch[0] - 12), 0.85, r, 0.6), t, 1.0)
        if k % 4 == 0:
            place(mus, pad([m2f(n) for n in ch], 4 * B, 0.5 + 0.3 * u, r, 0.4, 0.5), t, 0.7)
        if k % 2 == 1:
            place(mus, snare(0.35 + 0.3 * u, r, 0.2), t, 0.5)
    for t, v in snare_roll(TC - 2.4, TC - 0.05, 0.15, 0.9, r):    # redoble
        place(mus, snare(v, r, 0.12, buzz=True), t, 0.5)
    place(mus, fx.whoosh(1.2, r, peak=0.8), TC - 1.1, 0.5)
    place(mus, cymbal(0.9, r, 3.0), TC, 0.8)                     # clímax
    place(mus, timpani(m2f(38), 1.0, r), TC, 1.0)
    for i, n in enumerate([62, 66, 69, 74]):
        place(mus, brass(m2f(n), 1.6, 0.9, r, "horn"), TC + i * 0.03, 0.35)
    for k, t in beats(TC + 2 * B, min(TCTA, TC + 16 * B)):
        ch = RE[(k // 4) % 4]
        place(mus, pluck(m2f(ch[0] - 12), 0.85, r, 0.5), t, 0.9)
        if k % 2 == 1:
            place(mus, snare(0.6, r, 0.2), t, 0.5)
        if k % 4 == 0:
            place(mus, pad([m2f(n) for n in ch], 4 * B, 0.7, r, 0.2, 0.4), t, 0.7)
        place(mus, glock(m2f(74 + [0, 4, 7, 12][k % 4]), 0.4, r, 0.8), t, 0.3)
    for k, t in beats(min(TCTA, TC + 16 * B), TCTA):              # calma
        ch = RE[(k // 4) % 4]
        if k % 4 == 0:
            place(mus, pad([m2f(n) for n in ch], 4 * B, 0.45, r, 0.6, 0.8), t, 0.8)
        place(mus, pluck(m2f(ch[0] - 12), 0.55, r, 0.6), t, 0.7)
    place(mus, triangle(0.5, r, 1.2), TCTA, 0.6)                 # llamado a la acción: ligero y con pulso
    for k, t in beats(TCTA, VOZ + 0.3):
        ch = RE[(k // 4) % 4]
        place(mus, pluck(m2f(ch[0] - 12), 0.7, r, 0.5), t, 0.8)
        if k % 2 == 0:
            place(mus, glock(m2f(ch[2] + 12), 0.3, r, 0.9), t, 0.3)
        if k % 2 == 1:
            place(mus, snare(0.4, r, 0.2), t, 0.35)
    END = VOZ + 0.4
    place(mus, cymbal(0.8, r, 2.6), END, 0.7)
    place(mus, timpani(m2f(38), 1.0, r), END, 1.0)
    for n in (50, 57, 62, 66):
        place(mus, brass(m2f(n), 1.2, 0.85, r, "stab"), END, 0.3)
    place(mus, glock(m2f(86), 0.5, r, 2.0), END + 0.3, 0.4)
    mus = mus[:, :int(TOTAL * SR)]
    fade = np.ones(mus.shape[1])
    n = int(0.8 * SR)
    fade[-n:] = np.linspace(1, 0, n)
    mus = lp(mus * fade, 9000)
    mus = norm_to(mus, -16.0, "integrated")
    snd = os.path.join(cfg.HERE, "sound")
    os.makedirs(snd, exist_ok=True)
    tmpv = os.path.join(snd, "_voz.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(cfg.HERE, "voice", "original.mp3"), "-ar", str(SR), "-ac", "2", tmpv], check=True)
    v, _ = read_wav(tmpv)
    mix = np.zeros_like(mus)
    mix[:, :min(v.shape[1], mix.shape[1])] = v[:, :mix.shape[1]]
    mix = mix + mus * dbg((integrated(mix) - 15) - integrated(mus))
    mix *= 0.95 / np.max(np.abs(mix))
    write_wav(os.path.join(snd, "_mix.wav"), mix)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(snd, "_mix.wav"), "-af", "loudnorm=I=-14:TP=-1", "-ar", "48000",
                    os.path.join(snd, "mix.wav")], check=True)
    os.remove(tmpv)
    os.remove(os.path.join(snd, "_mix.wav"))
    print("música lista:", TOTAL, "s")


def music_misterio(cfg):
    """música de suspenso: zumbido grave, caja de música desafinada, latidos, viento o grillos, y efectos atados a frases
    (cfg.SFX = [(frase, "creak"|"pasos"|"silbido"|"golpe"|"puerta", seg_extra)]); cfg.AMB = "viento" | "selva"."""
    sys.path.insert(0, os.path.join(ROOT, "_kit", "motor_sonido"))
    from dsp import SR, rng, place, write_wav, lp, norm_to, integrated, dbg, read_wav
    from instruments import m2f, pad, timpani, cymbal, musicbox, triangle, glock
    import sfx_gen as fx
    W = words(cfg)
    PH = phrases(cfg)
    VOZ = voice_dur(cfg)
    TOTAL = end_time(cfg)
    t_of = lambda i: W[i]["s"]
    T1 = t_of(PH[1][0])
    TB, TC, TCTA = (t_of(PH[i][0]) for i in cfg.MARKS)
    B = 60 / 72.0
    r = rng(getattr(cfg, "SEED", 11))
    mus = np.zeros((2, int(TOTAL * SR) + SR))
    sfx = np.zeros_like(mus)
    # zumbido grave (la menor con segunda bemol de vez en cuando)
    CH = [[33, 40, 45], [33, 40, 46], [33, 40, 45], [32, 39, 44]]
    t, k = 0.0, 0
    while t < TOTAL:
        place(mus, pad([m2f(n) for n in CH[k % 4]], 8 * B + 1.0, 0.55, r, 1.2, 1.4, 700.0, 9.0), t, 0.9)
        t += 8 * B; k += 1
    amb = getattr(cfg, "AMB", "viento")
    if amb == "selva":
        place(sfx, fx.crickets(TOTAL, r, 4), 0, 0.10)
        place(sfx, fx.breeze(TOTAL, r, 0.5, bright=600), 0, 0.18)
    else:
        place(sfx, fx.breeze(TOTAL, r, 1.0, bright=700), 0, 0.30)
    mel = [69, 72, 76, 75, 72, 69, 68, 71, 69, 72, 77, 76, 72, 69, 68, 64]
    k = 0
    t = 0.3
    while t < TC - 0.3:                                    # caja de música
        if not (TB - 0.2 < t < TB + 2 * B):
            place(mus, musicbox(m2f(mel[k % len(mel)] + 12), 0.55, r, 2.2), t, 0.45)
        t += B if t < TB else B / 2; k += 1
    place(mus, timpani(m2f(31), 1.0, r, 3.0), T1 - 0.05, 0.9)
    place(mus, fx.whoosh(1.0, r, peak=0.75, f_lo=200, f_hi=1400), T1 - 0.8, 0.45)
    t = TB
    while t < TC - 0.4:                                    # latidos
        u = (t - TB) / max(0.1, TC - TB)
        place(mus, timpani(m2f(28), 0.9, r, 0.8), t, 0.7 + 0.3 * u)
        place(mus, timpani(m2f(28), 0.7, r, 0.8), t + 0.24, 0.5 + 0.3 * u)
        t += 1.3 - 0.5 * u
    place(mus, fx.whoosh(1.6, r, peak=0.85, f_lo=300, f_hi=3000), TC - 1.5, 0.6)
    place(mus, cymbal(0.7, r, 3.5, bright=0.6), TC, 0.6)
    place(mus, timpani(m2f(26), 1.0, r, 3.5), TC, 1.0)
    place(mus, pad([m2f(n) for n in (45, 46, 52, 58)], 3.0, 0.8, r, 0.05, 1.5, 1400.0, 14.0), TC, 0.8)
    t = TC + 3.0
    while t < TCTA - 0.3:                                  # después del susto: notas sueltas
        place(mus, musicbox(m2f(mel[k % len(mel)] + 12), 0.4, r, 2.6), t, 0.35)
        t += 2 * B; k += 1
    place(mus, triangle(0.35, r, 1.6), TCTA, 0.5)
    END = VOZ + 0.4
    place(mus, timpani(m2f(28), 1.0, r, 3.0), END, 1.0)
    place(mus, musicbox(m2f(88), 0.7, r, 3.0), END + 0.4, 0.6)
    # efectos atados a frases
    for fr, kind, dt in getattr(cfg, "SFX", []):
        t0 = t_of(PH[fr][0]) + dt
        if kind == "creak":
            place(sfx, fx.creak(1.4, r, 70, 140), t0, 0.5)
        elif kind == "puerta":
            place(sfx, fx.creak(2.2, r, 45, 110, scale=0.7), t0, 0.6)
        elif kind == "pasos":
            for j in range(5):
                place(sfx, fx.stroll_step(r, 0.3), t0 + j * 0.42, 0.9)
        elif kind == "golpe":
            place(sfx, timpani(m2f(30), 1.0, r, 1.5), t0, 1.0)
        elif kind == "silbido":                            # silbido largo y triste que cae
            n = int(1.9 * SR); tt_ = np.arange(n) / SR
            f = 1650 - 520 * (tt_ / 1.9) ** 1.4 + 18 * np.sin(2 * np.pi * 5.2 * tt_)
            ph = 2 * np.pi * np.cumsum(f) / SR
            env = np.minimum(1, tt_ / 0.25) * np.minimum(1, (1.9 - tt_) / 0.6)
            y = (np.sin(ph) + 0.03 * r.standard_normal(n)) * env * 0.35
            place(sfx, lp(y, 4000), t0, 1.0)
    mus = mus[:, :int(TOTAL * SR)]
    sfx = sfx[:, :int(TOTAL * SR)]
    fade = np.ones(mus.shape[1]); n = int(0.8 * SR); fade[-n:] = np.linspace(1, 0, n)
    mus = norm_to(lp(mus * fade, 8000), -16.0, "integrated")
    snd = os.path.join(cfg.HERE, "sound")
    os.makedirs(snd, exist_ok=True)
    tmpv = os.path.join(snd, "_voz.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(cfg.HERE, "voice", "original.mp3"), "-ar", str(SR), "-ac", "2", tmpv], check=True)
    v, _ = read_wav(tmpv)
    mix = np.zeros_like(mus)
    mix[:, :min(v.shape[1], mix.shape[1])] = v[:, :mix.shape[1]]
    lv = integrated(mix)
    mix = mix + mus * dbg((lv - 13) - integrated(mus))
    if np.max(np.abs(sfx)) > 0:
        mix = mix + sfx * fade * dbg((lv - 12) - integrated(sfx))
    mix *= 0.95 / np.max(np.abs(mix))
    write_wav(os.path.join(snd, "_mix.wav"), mix)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(snd, "_mix.wav"), "-af", "loudnorm=I=-14:TP=-1", "-ar", "48000",
                    os.path.join(snd, "mix.wav")], check=True)
    os.remove(tmpv)
    os.remove(os.path.join(snd, "_mix.wav"))
    print("música de misterio lista:", TOTAL, "s")


def music_terror(cfg):
    """música de TERROR (más oscura y más presente que 'misterio'): clúster grave disonante, sub que retumba,
    chillidos de cuerdas, latidos que aceleran, silencio antes del susto y golpe fuerte; ambiente cfg.AMB = "mar" | "viento" | "selva".
    cfg.MARKS = (frase_tensión, frase_susto, frase_cierre). cfg.SFX: además de los de misterio, "ovni" (zumbido que ondula),
    "estatica" (radio con ruido), "apagon" (linterna que se apaga)."""
    sys.path.insert(0, os.path.join(ROOT, "_kit", "motor_sonido"))
    from dsp import SR, rng, place, write_wav, lp, hp, bp, norm_to, integrated, dbg, read_wav, colored, smooth_noise
    from instruments import m2f, pad, timpani, cymbal, musicbox
    import sfx_gen as fx
    W = words(cfg)
    PH = phrases(cfg)
    VOZ = voice_dur(cfg)
    TOTAL = end_time(cfg)
    t_of = lambda i: W[i]["s"]
    TB, TC, TCTA = (t_of(PH[i][0]) for i in cfg.MARKS)
    r = rng(getattr(cfg, "SEED", 11))
    NS = int(TOTAL * SR) + SR
    mus = np.zeros((2, NS)); sfx = np.zeros_like(mus)
    tt = np.arange(NS) / SR
    st = lambda x: np.vstack([x, x]) if x.ndim == 1 else x
    # 1) clúster grave disonante que respira (la, si bemol, mi bemol) + sub que retumba
    CH = [[33, 34, 39, 45], [32, 33, 39, 44], [33, 34, 40, 46], [31, 32, 38, 43]]
    t, k = 0.0, 0
    while t < TOTAL:
        place(mus, pad([m2f(n) for n in CH[k % 4]], 7.0, 0.7, r, 1.8, 2.0, 520.0, 16.0), t, 1.0)
        t += 6.0; k += 1
    sub = np.sin(2 * np.pi * 36.7 * tt) * (0.5 + 0.5 * np.sin(2 * np.pi * 0.11 * tt) ** 2) * 0.35
    place(mus, st(sub), 0, 1.0)
    # 2) chillidos de cuerdas (clúster agudo con vibrato nervioso)
    def screech(dur, f0, amp=0.16):
        n = int(dur * SR); x_ = np.arange(n) / SR
        y = sum(np.sin(2 * np.pi * f0 * m * x_ + 2.5 * np.sin(2 * np.pi * (6.3 + m) * x_)) for m in (1.0, 1.06, 1.122, 1.19))
        env = np.minimum(1, (x_ / dur) ** 2 * 1.3) * np.minimum(1, (dur - x_) / 0.3)
        return st(lp(y * env * amp, 6000))
    def riser(dur):
        n = int(dur * SR); y = bp(r.standard_normal(n), 300, 7000, 1) * np.linspace(0, 1, n) ** 3
        return st(y * 0.6)
    def boom(v=1.0):
        d = 3.2; x_ = np.arange(int(d * SR)) / SR
        y = np.sin(2 * np.pi * (48 * x_ - 14 * (1 - np.exp(-x_ / 0.4)) * 0.4)) * np.exp(-x_ / 1.0) * v
        return st(y) + st(timpani(m2f(28), v, r, d)) + st(cymbal(0.45 * v, r, d, bright=0.5))
    place(mus, boom(0.8), 0.0, 1.0)
    for a, b, f0 in ((TB - 3.0, TB, 1250.0), (TC - 4.0, TC - 0.6, 1480.0)):
        place(mus, screech(b - a, f0), max(0, a), 0.9)
        place(mus, riser(min(2.0, b - a)), b - min(2.0, b - a), 0.5)
    # 3) latidos de TB a TC que se aceleran
    t = TB
    while t < TC - 0.8:
        u = (t - TB) / max(0.1, TC - TB)
        place(mus, timpani(m2f(26), 1.0, r, 0.7), t, 0.8 + 0.4 * u)
        place(mus, timpani(m2f(26), 0.8, r, 0.7), t + 0.22, 0.6 + 0.4 * u)
        t += 1.1 - 0.55 * u
    # 4) silencio de 0,6 s y SUSTO en TC
    cut0, cut1 = int((TC - 0.6) * SR), int(TC * SR)
    mus[:, cut0:cut1] *= np.linspace(1, 0.05, cut1 - cut0)
    place(mus, boom(1.3), TC, 1.0)
    place(mus, screech(2.6, 1720.0, 0.22), TC, 1.0)
    # 5) caja de música rota y desafinada (pocas notas, muy separadas)
    mel = [76, 75, 71, 72, 68, 69, 64, 63]
    t, k = 1.2, 0
    while t < TB - 0.5:
        place(mus, musicbox(m2f(mel[k % 8]) * (1 + 0.015 * ((k % 3) - 1)), 0.5, r, 2.6), t, 0.4)
        t += 1.7; k += 1
    t = TC + 3.5
    while t < TCTA - 0.5:
        place(mus, musicbox(m2f(mel[k % 8]) * 0.985, 0.4, r, 3.0), t, 0.35)
        t += 2.2; k += 1
    END = VOZ + 0.3
    place(mus, boom(0.9), END, 1.0)
    place(mus, musicbox(m2f(88) * 0.98, 0.7, r, 3.0), END + 0.5, 0.6)
    # ambiente
    amb = getattr(cfg, "AMB", "viento")
    if amb == "mar":
        n = NS; y = lp(colored(n, r, slope=-1.0), 1400, 2) * (0.45 + 0.55 * np.sin(2 * np.pi * tt / 8.0) ** 2)
        place(sfx, st(y * 0.5), 0, 1.0)
        place(sfx, fx.breeze(TOTAL, r, 1.0, bright=600), 0, 0.35)
    elif amb == "selva":
        place(sfx, fx.crickets(TOTAL, r, 4), 0, 0.10)
        place(sfx, fx.breeze(TOTAL, r, 0.5, bright=600), 0, 0.18)
    else:
        place(sfx, fx.breeze(TOTAL, r, 1.0, bright=700), 0, 0.35)
    # efectos atados a frases
    for fr, kind, dt in getattr(cfg, "SFX", []):
        t0 = t_of(PH[fr][0]) + dt
        if kind == "ovni":                                   # zumbido que ondula y sube
            n = int(4.0 * SR); x_ = np.arange(n) / SR
            f = 95 + 25 * np.sin(2 * np.pi * 0.7 * x_) + 30 * x_ / 4.0
            y = np.sin(2 * np.pi * np.cumsum(f) / SR) + 0.5 * np.sin(2 * np.pi * np.cumsum(f * 2.01) / SR)
            y += 0.25 * np.sin(2 * np.pi * np.cumsum(880 + 120 * np.sin(2 * np.pi * 3.0 * x_)) / SR)
            env = np.minimum(1, x_ / 1.0) * np.minimum(1, (4.0 - x_) / 1.0)
            place(sfx, st(y * env * 0.35), t0, 1.0)
        elif kind == "estatica":
            n = int(1.6 * SR); y = bp(r.standard_normal(n), 800, 5000, 2) * (0.4 + 0.6 * (smooth_noise(n, r, 18) > 0))
            place(sfx, st(y * 0.35), t0, 1.0)
        elif kind == "apagon":
            n = int(0.35 * SR); x_ = np.arange(n) / SR
            y = np.sin(2 * np.pi * 60 * x_) * np.exp(-x_ / 0.08) + 0.4 * r.standard_normal(n) * np.exp(-x_ / 0.03)
            place(sfx, st(y * 0.6), t0, 1.0)
        elif kind == "golpe":
            place(sfx, boom(1.0), t0, 1.0)
        elif kind == "pasos":
            for j in range(5):
                place(sfx, fx.stroll_step(r, 0.3), t0 + j * 0.42, 0.9)
        elif kind in ("creak", "puerta"):
            place(sfx, fx.creak(1.6, r, 60, 130), t0, 0.5)
    mus = mus[:, :int(TOTAL * SR)]
    sfx = sfx[:, :int(TOTAL * SR)]
    fade = np.ones(mus.shape[1]); n = int(0.8 * SR); fade[-n:] = np.linspace(1, 0, n)
    mus = norm_to(lp(mus * fade, 9000), -16.0, "integrated")
    snd = os.path.join(cfg.HERE, "sound")
    os.makedirs(snd, exist_ok=True)
    tmpv = os.path.join(snd, "_voz.wav")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(cfg.HERE, "voice", "original.mp3"), "-ar", str(SR), "-ac", "2", tmpv], check=True)
    v, _ = read_wav(tmpv)
    mix = np.zeros_like(mus)
    mix[:, :min(v.shape[1], mix.shape[1])] = v[:, :mix.shape[1]]
    lv = integrated(mix)
    env_v = np.convolve(np.abs(mix).max(0), np.ones(int(0.25 * SR)) / int(0.25 * SR), "same")
    duck = 1 - 0.35 * np.clip(env_v / (env_v.max() * 0.25), 0, 1)
    mix = mix + mus * duck * dbg((lv - getattr(cfg, "MUSIC_DB", 9)) - integrated(mus))
    if np.max(np.abs(sfx)) > 0:
        mix = mix + sfx * fade * dbg((lv - 11) - integrated(sfx))
    mix *= 0.95 / np.max(np.abs(mix))
    write_wav(os.path.join(snd, "_mix.wav"), mix)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(snd, "_mix.wav"), "-af", "loudnorm=I=-14:TP=-1", "-ar", "48000",
                    os.path.join(snd, "mix.wav")], check=True)
    os.remove(tmpv)
    os.remove(os.path.join(snd, "_mix.wav"))
    print("música de terror lista:", TOTAL, "s")


# =============================================================== final
_U = {"cero": 0, "uno": 1, "un": 1, "una": 1, "dos": 2, "tres": 3, "cuatro": 4, "cinco": 5, "seis": 6, "siete": 7, "ocho": 8, "nueve": 9,
      "diez": 10, "once": 11, "doce": 12, "trece": 13, "catorce": 14, "quince": 15, "dieciséis": 16, "diecisiete": 17, "dieciocho": 18,
      "diecinueve": 19, "veinte": 20, "veintiuno": 21, "veintiún": 21, "veintiuna": 21, "veintidós": 22, "veintitrés": 23, "veinticuatro": 24,
      "veinticinco": 25, "veintiséis": 26, "veintisiete": 27, "veintiocho": 28, "veintinueve": 29, "treinta": 30, "cuarenta": 40,
      "cincuenta": 50, "sesenta": 60, "setenta": 70, "ochenta": 80, "noventa": 90, "cien": 100, "ciento": 100, "doscientos": 200,
      "doscientas": 200, "trescientos": 300, "trescientas": 300, "cuatrocientos": 400, "cuatrocientas": 400, "quinientos": 500,
      "quinientas": 500, "seiscientos": 600, "seiscientas": 600, "setecientos": 700, "setecientas": 700, "ochocientos": 800,
      "ochocientas": 800, "novecientos": 900, "novecientas": 900}
_M = {"mil": 1000, "millón": 10 ** 6, "millones": 10 ** 6}


def _bare(w):
    return re.sub(r"[^\wáéíóúñü]", "", w.lower())


def sub_tokens(ws):
    """Junta las palabras de un número dicho en letras ("doscientas cincuenta y una") en una sola ficha con cifras ("251")."""
    out, i, n = [], 0, len(ws)
    isnum = lambda k: k < n and (_bare(ws[k]["w"]) in _U or _bare(ws[k]["w"]) in _M)
    while i < n:
        b = _bare(ws[i]["w"])
        start_ok = b in _U and b not in ("un", "una") or (b in ("un", "una") and i + 1 < n and _bare(ws[i + 1]["w"]) in _M) \
            or b == "mil"
        if not start_ok:
            out.append(dict(ws[i])); i += 1; continue
        j, total, part = i, 0, 0
        while j < n:
            bj = _bare(ws[j]["w"])
            if bj in _U:
                part += _U[bj]
            elif bj == "mil":
                total += max(part, 1) * 1000; part = 0
            elif bj in _M:
                total = (total + max(part, 0 if total else 1)) * 10 ** 6; part = 0
            elif bj == "y" and isnum(j + 1) and j > i and ws[j - 1]["w"][-1].isalpha():
                pass
            else:
                break
            if not ws[j]["w"][-1].isalpha():   # la frase sigue con coma o punto: el número termina aquí
                j += 1; break
            j += 1
        val = total + part
        words_used = ws[i:j]
        tail = words_used[-1]["w"]
        punct = tail[len(tail.rstrip(",.:;!?")):]
        prev = _bare(ws[i - 1]["w"]) if i else ""
        if 1900 <= val <= 2100 and prev in ("de", "en", "año", "del"):
            txt = str(val)
        elif val >= 10 ** 6 and val % 10 ** 6 == 0:
            m = val // 10 ** 6
            txt = f"{m:,}".replace(",", ".") + (" MILLÓN" if m == 1 else " MILLONES")
        else:
            txt = f"{val:,}".replace(",", ".")
        k = j
        if k + 1 < n and _bare(ws[k]["w"]) == "por" and _bare(ws[k + 1]["w"]) == "ciento":
            txt += "%"; t2 = ws[k + 1]["w"]; punct = t2[len(t2.rstrip(",.:;!?")):]; k += 2
            words_used = ws[i:k]
        elif k < n and _bare(ws[k]["w"]) in ("pesos", "dólares", "soles"):
            sym = {"pesos": "$", "soles": "S/ "}.get(_bare(ws[k]["w"]), "US$")
            t2 = ws[k]["w"]; punct = t2[len(t2.rstrip(",.:;!?")):]
            txt = sym + txt; k += 1; words_used = ws[i:k]
        elif k + 2 < n and _bare(ws[k]["w"]) == "de" and _bare(ws[k + 1]["w"]) in ("pesos", "dólares", "soles") and "MILL" in txt:
            sym = {"pesos": "$", "soles": "S/ "}.get(_bare(ws[k + 1]["w"]), "US$")
            t2 = ws[k + 1]["w"]; punct = t2[len(t2.rstrip(",.:;!?")):]
            txt = sym + txt; k += 2; words_used = ws[i:k]
        out.append({"w": txt + punct, "s": words_used[0]["s"], "e": words_used[-1]["e"]})
        i = k
    return out



def es_events(W, PH):
    """Subtítulos en español: bloques cortos (≤4 palabras) atados a las palabras de la voz, con números en cifras."""
    ev = []
    for idx in PH:
        toks = sub_tokens([W[i] for i in idx])          # números ya en cifras, sin cortarlos
        cur = []
        for j, tk in enumerate(toks):
            cur.append(tk)
            txt = " ".join(t["w"] for t in cur)
            last = re.sub(r"[^\wáéíóúñü]", "", tk["w"].lower())
            weak = last in ("y", "e", "o", "de", "del", "a", "al", "en", "la", "el", "los", "las", "lo", "que", "por", "un", "una",
                            "con", "su", "tu", "mi", "se", "te", "no", "para", "cada", "más", "menos", "es", "son")
            if j == len(toks) - 1 or ((len(cur) >= 4 or len(txt) >= 18) and not weak and len(toks) - 1 - j != 1) or len(cur) >= 7:
                clean = " ".join(re.sub(r"[,.:;!]+$", "", t["w"].strip()) for t in cur)
                ev.append((cur[0]["s"], cur[-1]["e"], clean))
                cur = []
    return ev


def es_words(W, PH, fix=None):
    """Subtítulos de UNA palabra (pedido del usuario, 5 dic 2026): [(inicio, fin, TEXTO)], números en cifras."""
    fix = fix or {}
    toks = []
    for idx in PH:
        toks += sub_tokens([W[i] for i in idx])
    out = []
    for i, tk in enumerate(toks):
        txt = re.sub(r"[,.:;!]+$", "", tk["w"].strip()).upper()
        txt = fix.get(txt, txt)
        if not txt:
            continue
        nxt = toks[i + 1]["s"] if i + 1 < len(toks) else tk["e"] + 0.6
        out.append((tk["s"], max(tk["s"] + 0.08, min(nxt, tk["e"] + 0.5)), txt))
    return out


def final(cfg):
    W = words(cfg)
    PH = phrases(cfg)
    TOTAL = end_time(cfg)
    VOZ = voice_dur(cfg)
    pic = os.path.join(CANAL, cfg.NAME, "out", "v1.mp4")
    mix = os.path.join(cfg.HERE, "sound", "mix.wav")
    out = os.path.join(cfg.HERE, cfg.OUTFILE)
    vw, vh = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height", "-of", "csv=p=0", pic],
                                     capture_output=True, text=True).stdout.strip().split(","))
    k = vw / 1080
    # gancho
    hook = os.path.join(cfg.HERE, "hook.png")
    size = int(88 * k)
    fh = ImageFont.truetype(BLACK, size)
    lines = cfg.HOOK
    while max(fh.getlength(l) for l in lines) > vw * 0.92:
        size -= 4
        fh = ImageFont.truetype(BLACK, size)
    lh = int(size * 1.25)
    w = int(max(fh.getlength(l) for l in lines)) + int(60 * k)
    im = Image.new("RGBA", (w, lh * len(lines) + int(40 * k)), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        d.text(((w - fh.getlength(ln)) / 2, 20 * k + i * lh), ln, font=fh, fill=(255, 214, 64, 255) if i == len(lines) - 1 else WHITE,
               stroke_width=int(9 * k), stroke_fill=LINE)
    im.save(hook)
    # tarjeta del primer cuadro (pedido del usuario, 14 dic 2026): el número sorpresa grande desde el cuadro 0
    card = None
    if hasattr(cfg, "HOOK_CARD"):
        top, big, sub = cfg.HOOK_CARD
        cw = int(vw * 0.70)

        def fit1(t, mw, px):
            while px > 10 and ImageFont.truetype(BLACK, px).getlength(t) > mw:
                px -= 2
            return ImageFont.truetype(BLACK, px)
        ft = fit1(top, cw - int(60 * k), int(56 * k))
        fb = fit1(big, cw - int(60 * k), int(160 * k))
        fs_ = fit1(sub, cw - int(60 * k), int(60 * k))
        hb = int(ft.size * 1.7)
        ch = hb + int(fb.size * 1.15) + int(fs_.size * 1.3) + int(70 * k)
        im = Image.new("RGBA", (cw + int(16 * k), ch + int(16 * k)), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        r = int(36 * k)
        d.rounded_rectangle([int(12 * k), int(12 * k), cw + int(12 * k), ch + int(12 * k)], r, fill=(0, 0, 0, 110))
        d.rounded_rectangle([0, 0, cw, ch], r, fill=(248, 246, 240, 255), outline=LINE, width=int(7 * k))
        d.rounded_rectangle([0, 0, cw, hb], r, fill=RED, outline=LINE, width=int(7 * k))
        d.rectangle([int(4 * k), hb - r, cw - int(4 * k), hb - int(4 * k)], fill=RED)
        d.line([0, hb, cw, hb], fill=LINE, width=int(7 * k))
        d.text(((cw - ft.getlength(top)) / 2, (hb - ft.size) / 2 - ft.size * 0.08), top, font=ft, fill=WHITE)
        y = hb + int(25 * k)
        d.text(((cw - fb.getlength(big)) / 2, y), big, font=fb, fill=LINE)
        y += int(fb.size * 1.15)
        d.text(((cw - fs_.getlength(sub)) / 2, y), sub, font=fs_, fill=RED)
        card = os.path.join(cfg.HERE, "hook_card.png")
        im.save(card)
    # cierre: "MAÑANA:" + adelanto (tapa los últimos segundos)
    tease = os.path.join(cfg.HERE, "teaser.png")
    t1, t2 = cfg.TEASER
    f1 = ImageFont.truetype(BLACK, int(70 * k))
    f2s = int(76 * k)
    f2 = ImageFont.truetype(BLACK, f2s)
    l2 = t2.split("\n")
    while max(f2.getlength(l) for l in l2) > vw * 0.86:
        f2s -= 4
        f2 = ImageFont.truetype(BLACK, f2s)
    bw = int(vw * 0.92)
    bh = int(f2s * 1.25 * len(l2) + 210 * k)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], int(50 * k), fill=(39, 25, 37, 230), outline=(255, 214, 64, 255), width=int(8 * k))
    d.text(((bw - f1.getlength(t1)) / 2, 40 * k), t1, font=f1, fill=(255, 214, 64, 255))
    for i, ln in enumerate(l2):
        d.text(((bw - f2.getlength(ln)) / 2, 40 * k + 110 * k + i * f2s * 1.25), ln, font=f2, fill=WHITE)
    im.save(tease)
    # subtítulos en español, UNA PALABRA a la vez (pedido del usuario, 5 dic 2026); números en cifras y en amarillo
    ass = os.path.join(cfg.HERE, "subs_es.ass")
    ts = lambda x: "%d:%02d:%05.2f" % (x // 3600, x % 3600 // 60, x % 60)
    toks = es_words(W, PH, getattr(cfg, "SUB_FIX", {}))
    rows = []
    for i, (a, b, txt) in enumerate(toks):
        num = bool(re.search(r"\d", txt))
        col = "\\c&H40D6FF&" if num else ""
        big = 112 if num else 100
        rows.append(f"Dialogue: 0,{ts(a)},{ts(b)},ES,,0,0,0,,{{\\fscx80\\fscy80\\t(0,90,\\fscx{big}\\fscy{big}){col}}}{txt}")
    hdr = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {vw}", f"PlayResY: {vh}", "WrapStyle: 0", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
           "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           f"Style: ES,Archivo Black,{int(92 * k)},&H00FFFFFF,&H00FFFFFF,&H00251927,&H90000000,0,0,0,0,100,100,0,0,1,{int(9 * k)},{int(5 * k)},2,"
           f"{int(60 * k)},{int(60 * k)},{int(260 * k)},1", "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    open(ass, "w", encoding="utf-8").write("\n".join(hdr + rows) + "\n")
    # stickers
    ref = lambda i: PH[int(i[1:])][0] if isinstance(i, str) else i
    items = [(max(0.0, W[ref(i)]["s"] - 0.05), os.path.join(cfg.HERE, "stickers", n + ".png"), dur) for i, n, dur in cfg.STICKERS]
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", pic, "-i", mix, "-loop", "1", "-t", "2.6", "-i", hook,
           "-loop", "1", "-t", f"{TOTAL - VOZ + 0.2:.2f}", "-i", tease]
    for t, png, dur in items:
        cmd += ["-loop", "1", "-t", f"{dur:.2f}", "-i", png]
    # franja "QUÉDATE HASTA EL FINAL" (pedido del usuario, 12 dic 2026): cfg.QUEDATE = "p<frase>"
    franja = None
    if hasattr(cfg, "QUEDATE"):
        fpng = os.path.join(cfg.HERE, "franja.png")
        txt = getattr(cfg, "FRANJA", "QUÉDATE HASTA EL FINAL")
        fs = int(66 * k)
        ff = ImageFont.truetype(BLACK, fs)
        while ff.getlength(txt) > vw * 0.84:
            fs -= 2
            ff = ImageFont.truetype(BLACK, fs)
        bw, bh = int(ff.getlength(txt) + 90 * k), int(fs * 1.75)
        im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle([0, 0, bw - 1, bh - 1], int(24 * k), fill=(230, 40, 50, 245), outline=(255, 255, 255, 255), width=int(6 * k))
        d.text(((bw - ff.getlength(txt)) / 2, (bh - fs) / 2 - fs * 0.12), txt, font=ff, fill=WHITE, stroke_width=int(4 * k), stroke_fill=LINE)
        im.save(fpng)
        franja = (max(0.0, W[ref(cfg.QUEDATE)]["s"] - 0.05), fpng, getattr(cfg, "FRANJA_DUR", 3.4))
        cmd += ["-loop", "1", "-t", f"{franja[2]:.2f}", "-i", fpng]
    tz = VOZ - 0.2
    pv = getattr(cfg, "POST_VF", "")
    f = [f"[0:v]{pv or 'null'}[base]", "[2:v]format=rgba,fade=t=out:st=2.2:d=0.35:alpha=1[h]", f"[base][h]overlay=x=(W-w)/2:y={int(230 * k)}:eof_action=pass[v0]"]
    for j, (t, png, dur) in enumerate(items):
        f.append(f"[{j + 4}:v]format=rgba,scale=w='iw*{k:.4f}*min(1,0.7+t/0.6)':h=-1:eval=frame,"
                 f"fade=t=in:st=0:d=0.12:alpha=1,fade=t=out:st={dur - 0.2:.2f}:d=0.2:alpha=1,setpts=PTS+{t:.2f}/TB[s{j}]")
        f.append(f"[v{j}][s{j}]overlay=x='(W-w)/2':y={int(170 * k)}:eof_action=pass[v{j + 1}]")
    n = len(items)
    if franja:
        t0, _, dur = franja
        f.append(f"[{n + 4}:v]format=rgba,fade=t=in:st=0:d=0.15:alpha=1,fade=t=out:st={dur - 0.25:.2f}:d=0.25:alpha=1,setpts=PTS+{t0:.2f}/TB[fr]")
        f.append(f"[v{n}][fr]overlay=x=(W-w)/2:y={int(430 * k)}:eof_action=pass[vf{n}]")
        f[-1] = f[-1]  # noqa
        f.append(f"[vf{n}]null[v{n}b]")
        base_n = f"v{n}b"
    else:
        base_n = f"v{n}"
    f.append(f"[3:v]format=rgba,fade=t=in:st=0:d=0.25:alpha=1,setpts=PTS+{tz:.2f}/TB[tz]")
    f.append(f"[{base_n}][tz]overlay=x=(W-w)/2:y=(H-h)/2-{int(120 * k)}:eof_action=pass[v{n + 1}]")
    last = f"v{n + 1}"
    if card:
        cmd += ["-loop", "1", "-t", "2.6", "-i", card]
        ci = len([x for x in cmd if x == "-i"]) - 1
        f.append(f"[{ci}:v]format=rgba,fade=t=out:st=2.2:d=0.35:alpha=1[hc]")
        f.append(f"[{last}][hc]overlay=x=(W-w)/2:y=H*0.80-h:eof_action=pass[vhc]")
        last = "vhc"
    f.append(f"[{last}]subtitles={ass}:fontsdir={os.path.dirname(BLACK)}[vout]")
    cmd += ["-filter_complex", ";".join(f), "-map", "[vout]", "-map", "1:a:0", "-t", f"{TOTAL:.2f}",
            "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", out]
    subprocess.run(cmd, check=True)
    print("->", out)
    qc(out)


def qc(path):
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", path], capture_output=True, text=True).stdout)
    eb = subprocess.run(["ffmpeg", "-i", path, "-af", "ebur128", "-f", "null", "-"], capture_output=True, text=True).stderr
    lufs = re.findall(r"I:\s+(-?[\d.]+) LUFS", eb)[-1]
    bl = subprocess.run(["ffmpeg", "-i", path, "-vf", "blackdetect=d=0.3:pix_th=0.05", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    fr = subprocess.run(["ffmpeg", "-i", path, "-vf", "freezedetect=n=0.003:d=2.5", "-an", "-f", "null", "-"], capture_output=True, text=True).stderr
    print(f"QC: duración {dur:.2f}s | volumen {lufs} LUFS | negros {bl.count('black_start')} | congelados {fr.count('freeze_start')}")


if __name__ == "__main__":
    folder, *steps = sys.argv[1:]
    cfg = load(os.path.abspath(folder))
    if steps == ["all"]:
        steps = ["world", "scene", "music"]
    for s in steps:
        {"world": world, "scene": scene, "music": music, "final": final}[s](cfg)
