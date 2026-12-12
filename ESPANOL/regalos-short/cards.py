"""Globos, etiquetas y utilería del short de regalos (PIL, 0 créditos)."""
import os
from PIL import Image, ImageDraw, ImageFont

ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))
OUT = os.path.join(ROOT, "canal", "regalos", "cards"); os.makedirs(OUT, exist_ok=True)
BLACK = os.path.join(ROOT, "ESPANOL", "centavo-short", "fonts", "ArchivoBlack-Regular.ttf")
INK = (30, 22, 30, 255); WHITE = (255, 255, 255, 255); RED = (226, 45, 50, 255); YEL = (255, 214, 64, 255)
S = 2

def F(px): return ImageFont.truetype(BLACK, px * S)

def bubble(name, lines, tail="left", think=False, w=None):
    f = F(46); lh = 58 * S
    tw = max(f.getlength(l) for l in lines); W = int(w * S if w else tw + 110 * S); H = int(len(lines) * lh + 70 * S)
    im = Image.new("RGBA", (W + 40 * S, H + 110 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    x0, y0 = 20 * S, 10 * S
    if think:
        d.ellipse([x0, y0, x0 + W, y0 + H], fill=WHITE, outline=INK, width=7 * S)
        tx = x0 + W * (0.25 if tail == "left" else 0.75)
        for k, r in enumerate((26, 17, 10)):
            cy = y0 + H + 18 * S + k * 30 * S; cx = tx + (-1 if tail == "left" else 1) * k * 22 * S
            d.ellipse([cx - r * S, cy - r * S, cx + r * S, cy + r * S], fill=WHITE, outline=INK, width=6 * S)
    else:
        d.rounded_rectangle([x0, y0, x0 + W, y0 + H], 46 * S, fill=WHITE, outline=INK, width=7 * S)
        bx = x0 + W * (0.28 if tail == "left" else 0.72); dx = -50 * S if tail == "left" else 50 * S
        d.polygon([(bx - 30 * S, y0 + H - 6 * S), (bx + 30 * S, y0 + H - 6 * S), (bx + dx, y0 + H + 80 * S)], fill=WHITE)
        d.line([(bx - 30 * S, y0 + H - 2 * S), (bx + dx, y0 + H + 80 * S), (bx + 30 * S, y0 + H - 2 * S)], fill=INK, width=7 * S, joint="curve")
    for i, l in enumerate(lines):
        d.text((x0 + (W - f.getlength(l)) / 2, y0 + 30 * S + i * lh), l, font=f, fill=INK)
    im.resize((im.width // S, im.height // S), Image.LANCZOS).save(os.path.join(OUT, name + ".png"))

def label(name, text, color=INK, fg=WHITE, arrow="down"):
    f = F(54); W = int(f.getlength(text) + 70 * S); H = 96 * S
    im = Image.new("RGBA", (W + 20 * S, H + 150 * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10 * S, 10 * S, 10 * S + W, 10 * S + H], 20 * S, fill=color, outline=INK, width=6 * S)
    d.text((10 * S + 35 * S, 10 * S + 14 * S), text, font=f, fill=fg)
    if arrow:  # flecha roja hacia abajo
        cx = 10 * S + W * 0.5; y = 10 * S + H + 10 * S
        d.line([(cx, y), (cx, y + 95 * S)], fill=INK, width=24 * S); d.line([(cx, y), (cx, y + 95 * S)], fill=RED, width=14 * S)
        d.polygon([(cx - 36 * S, y + 80 * S), (cx + 36 * S, y + 80 * S), (cx, y + 135 * S)], fill=RED, outline=INK, width=5 * S)
    im.resize((im.width // S, im.height // S), Image.LANCZOS).save(os.path.join(OUT, name + ".png"))

def tarjeta():
    w, h = 640, 400; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8 * S, 8 * S, (w - 8) * S, (h - 8) * S], 40 * S, fill=(40, 90, 200, 255), outline=INK, width=8 * S)
    d.rectangle([8 * S, 80 * S, (w - 8) * S, 130 * S], fill=(25, 50, 120, 255))
    d.rounded_rectangle([60 * S, 170 * S, 160 * S, 245 * S], 12 * S, fill=YEL, outline=INK, width=5 * S)
    d.text((60 * S, 280 * S), "•••• •••• •••• 2026", font=F(40), fill=WHITE)
    im.resize((w, h), Image.LANCZOS).save(os.path.join(OUT, "tarjeta.png"))

def calendario(name, mes, color):
    w, h = 520, 600; im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([8 * S, 30 * S, (w - 8) * S, (h - 8) * S], 30 * S, fill=WHITE, outline=INK, width=8 * S)
    d.rounded_rectangle([8 * S, 30 * S, (w - 8) * S, 170 * S], 30 * S, fill=color, outline=INK, width=8 * S)
    f = F(78); d.text(((w * S - f.getlength(mes)) / 2, 58 * S), mes, font=f, fill=WHITE)
    for r in range(4):
        for c in range(5):
            x, y = 50 + c * 88, 210 + r * 92
            d.rounded_rectangle([x * S, y * S, (x + 66) * S, (y + 66) * S], 10 * S, fill=(235, 235, 240, 255))
    for x in (140, 380): d.ellipse([(x - 18) * S, 12 * S, (x + 18) * S, 48 * S], fill=(120, 120, 130, 255), outline=INK, width=5 * S)
    im.resize((w, h), Image.LANCZOS).save(os.path.join(OUT, name + ".png"))

if __name__ == "__main__":
    bubble("b_poquito", ["LO PAGO", "DE A POQUITO"], "left")
    bubble("b_cuanto", ["¿CUÁNTO", "DEBO AÚN?"], "left", think=True)
    bubble("b_parque", ["¡EL DÍA EN", "EL PARQUE!"], "right")
    label("l_3000", "$3.000 EN REGALOS", YEL, INK)
    label("l_interes", "4 % DE INTERÉS AL MES", RED, WHITE)
    label("l_pagado", "PAGÓ $882", (40, 170, 90, 255), WHITE)
    label("l_debe", "DEBE $2.820", RED, WHITE)
    label("l_debe2", "DEBE $2.640", RED, WHITE)
    label("l_gratis", "COSTÓ $0", (40, 170, 90, 255), WHITE)
    label("l_quedate", "QUÉDATE HASTA EL FINAL", YEL, INK, arrow=None)
    tarjeta()
    calendario("cal_enero", "ENERO", (70, 150, 230, 255))
    calendario("cal_junio", "JUNIO", (240, 140, 40, 255))
    calendario("cal_dic", "DICIEMBRE", (210, 40, 50, 255))
    print(sorted(os.listdir(OUT)))
