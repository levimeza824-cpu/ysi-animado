"""Utilería extra para los shorts de dinero (dic 2026): se llama desde config.draw(dr).
Cada función dibuja con el mismo estilo del kit (línea gruesa oscura, colores planos) y crea sus caritas."""
import os
import sys

from PIL import Image

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from kit import new, B, font, fit_font, coin, bill, LINE, LW, S, WHITE, GOLD, GOLD_D, GREEN, RED, BLUE, PINK, BLACK, FONT  # noqa: E402

BROWN, BROWN_D = (150, 92, 52, 255), (110, 64, 34, 255)
ORANGE = (250, 140, 40, 255)
YELLOW = (255, 214, 64, 255)
GREY = (200, 200, 210, 255)


def plato(dr):
    w, h = 700, 420
    im, d = new(w, h)
    d.ellipse(B([20, 150, 680, 400]), fill=WHITE, outline=LINE, width=LW)
    d.ellipse(B([110, 190, 590, 360]), fill=(235, 235, 240, 255), outline=LINE, width=4 * S)
    d.ellipse(B([170, 120, 400, 300]), fill=(250, 190, 80, 255), outline=LINE, width=LW)       # arroz / papas
    d.ellipse(B([330, 150, 540, 300]), fill=(190, 90, 50, 255), outline=LINE, width=LW)        # carne
    d.ellipse(B([250, 90, 330, 160]), fill=(90, 180, 80, 255), outline=LINE, width=4 * S)      # lechuga
    dr.save(im, "plato.png", w, h)
    dr.faces("plato", 0.5, 0.62, 0.36, ("feliz", "susto", "sobrado"))


def billetera(dr):
    w, h = 620, 460
    im, d = new(w, h)
    d.rounded_rectangle(B([30, 60, 590, 430]), 40 * S, fill=BROWN, outline=LINE, width=LW)
    d.rounded_rectangle(B([60, 90, 560, 400]), 30 * S, outline=BROWN_D, width=5 * S)
    bill(d, 120, 20, 300, 110)
    d.rounded_rectangle(B([400, 180, 600, 320]), 30 * S, fill=BROWN_D, outline=LINE, width=LW)
    d.ellipse(B([470, 225, 520, 275]), fill=GOLD, outline=LINE, width=4 * S)
    dr.save(im, "billetera.png", w, h)
    dr.faces("billetera", 0.4, 0.6, 0.4, ("feliz", "susto", "dormido"))


def cartel2x1(dr):
    w, h = 620, 560
    im, d = new(w, h)
    d.rectangle(B([290, 380, 330, 560]), fill=(120, 120, 130, 255), outline=LINE, width=4 * S)
    d.regular_polygon((310 * S, 230 * S, 230 * S), 12, fill=YELLOW, outline=LINE, width=LW)
    f = fit_font("2x1", 330, 200)
    bb = f.getbbox("2x1")
    d.text(((310 * S - (bb[2] - bb[0]) / 2), 250 * S - (bb[3] - bb[1]) / 2 - bb[1] - 30 * S), "2x1", font=f, fill=RED,
           stroke_width=5 * S, stroke_fill=LINE)
    dr.save(im, "cartel2x1.png", w, h)
    dr.faces("cartel2x1", 0.5, 0.58, 0.3, ("sobrado", "feliz"))


def carrito(dr):
    w, h = 720, 560
    im, d = new(w, h)
    d.line(B([20, 60, 120, 60, 190, 380, 600, 380]), fill=LINE, width=12 * S, joint="curve")
    d.polygon(B([130, 120, 680, 120, 620, 330, 180, 330]), fill=(200, 230, 255, 255), outline=LINE)
    d.line(B([130, 120, 680, 120, 620, 330, 180, 330, 130, 120]), fill=LINE, width=LW, joint="curve")
    for k in range(1, 6):
        x = 130 + k * 92
        d.line(B([x, 120, x - 10 * k / 3 + 10, 330]), fill=(120, 150, 190, 255), width=4 * S)
    for x, c in ((250, RED), (380, GREEN), (500, YELLOW)):                    # cosas dentro
        d.rounded_rectangle(B([x - 50, 40, x + 50, 150]), 14 * S, fill=c, outline=LINE, width=5 * S)
    for x in (230, 560):
        d.ellipse(B([x - 45, 420, x + 45, 510]), fill=(40, 40, 52, 255), outline=LINE, width=LW)
    dr.save(im, "carrito.png", w, h)


def lata(dr):
    w, h = 380, 520
    im, d = new(w, h)
    d.rounded_rectangle(B([40, 40, 340, 500]), 40 * S, fill=GREY, outline=LINE, width=LW)
    d.rectangle(B([44, 140, 336, 400]), fill=RED)
    d.line(B([44, 140, 336, 140]), fill=LINE, width=5 * S)
    d.line(B([44, 400, 336, 400]), fill=LINE, width=5 * S)
    f = fit_font("SOPA", 240, 70)
    d.text(B([190 - f.getlength("SOPA") / S / 2, 300]), "SOPA", font=f, fill=WHITE)
    dr.save(im, "lata.png", w, h)
    dr.faces("lata", 0.5, 0.42, 0.55, ("feliz", "susto", "dormido"))


def taper(dr):
    w, h = 640, 420
    im, d = new(w, h)
    d.rounded_rectangle(B([40, 140, 600, 400]), 40 * S, fill=(150, 220, 160, 200), outline=LINE, width=LW)
    d.ellipse(B([110, 170, 330, 300]), fill=(250, 190, 80, 255), outline=LINE, width=4 * S)
    d.ellipse(B([300, 180, 520, 300]), fill=(190, 90, 50, 255), outline=LINE, width=4 * S)
    d.rounded_rectangle(B([20, 90, 620, 160]), 26 * S, fill=GREEN, outline=LINE, width=LW)
    dr.save(im, "taper.png", w, h)
    dr.faces("taper", 0.5, 0.78, 0.36, ("feliz", "sobrado"))


def mochila(dr):
    """caja térmica de delivery (sin marca)"""
    w, h = 560, 560
    im, d = new(w, h)
    d.rounded_rectangle(B([40, 60, 520, 520]), 40 * S, fill=ORANGE, outline=LINE, width=LW)
    d.rounded_rectangle(B([40, 60, 520, 170]), 40 * S, fill=(220, 110, 20, 255), outline=LINE, width=LW)
    f = fit_font("APP", 300, 120)
    d.text(B([280 - f.getlength("APP") / S / 2, 230]), "APP", font=f, fill=WHITE, stroke_width=4 * S, stroke_fill=LINE)
    dr.save(im, "mochila.png", w, h)
    dr.faces("mochila", 0.5, 0.78, 0.4, ("sobrado", "feliz", "susto"))


def caja(dr):
    """caja registradora"""
    w, h = 700, 560
    im, d = new(w, h)
    d.rounded_rectangle(B([60, 260, 640, 520]), 30 * S, fill=(90, 120, 200, 255), outline=LINE, width=LW)
    d.polygon(B([120, 260, 580, 260, 520, 120, 180, 120]), fill=(110, 140, 220, 255), outline=LINE)
    d.line(B([120, 260, 580, 260, 520, 120, 180, 120, 120, 260]), fill=LINE, width=LW, joint="curve")
    d.rounded_rectangle(B([220, 30, 480, 130]), 16 * S, fill=(30, 40, 50, 255), outline=LINE, width=LW)
    f = font(56, BLACK)
    d.text(B([250, 48]), "-10%", font=f, fill=(120, 255, 140, 255))
    for r in range(3):
        for c in range(5):
            x, y = 170 + c * 75, 150 + r * 34
            d.rounded_rectangle(B([x, y, x + 55, y + 24]), 6 * S, fill=WHITE, outline=LINE, width=3 * S)
    d.rounded_rectangle(B([110, 440, 590, 500]), 14 * S, fill=(70, 95, 170, 255), outline=LINE, width=5 * S)
    dr.save(im, "caja.png", w, h)
    dr.faces("caja", 0.5, 0.72, 0.3, ("sobrado", "feliz"))


def libro(dr):
    w, h = 560, 460
    im, d = new(w, h)
    d.polygon(B([40, 80, 280, 120, 280, 440, 40, 400]), fill=WHITE, outline=LINE)
    d.polygon(B([520, 80, 280, 120, 280, 440, 520, 400]), fill=WHITE, outline=LINE)
    d.line(B([40, 80, 280, 120, 520, 80, 520, 400, 280, 440, 40, 400, 40, 80]), fill=LINE, width=LW, joint="curve")
    d.line(B([280, 120, 280, 440]), fill=LINE, width=5 * S)
    for k in range(5):
        y = 170 + k * 45
        d.line(B([80, y, 240, y + 8]), fill=(150, 160, 190, 255), width=5 * S)
        d.line(B([320, y + 8, 480, y]), fill=(150, 160, 190, 255), width=5 * S)
    d.rounded_rectangle(B([30, 400, 530, 450]), 16 * S, fill=BLUE, outline=LINE, width=LW)
    dr.save(im, "libro.png", w, h)
    dr.faces("libro", 0.5, 0.5, 0.36, ("feliz", "sobrado"))


def auto_viejo(dr):
    """el mismo auto del kit, en azul y con una abolladura (el del vecino B)"""
    p = os.path.join(dr.c.CARDS, "auto.png")
    if not os.path.exists(p):
        dr.auto()
    im = Image.open(p).convert("RGBA")
    r, g, b, a = im.split()
    im = Image.merge("RGBA", (b, g, r, a))          # rojo -> azul
    im.save(os.path.join(dr.c.CARDS, "auto_viejo.png"))
    dr.faces("auto_viejo", 0.5, 0.6, 0.3, ("feliz", "sobrado"))


ALL = {"plato": plato, "billetera": billetera, "cartel2x1": cartel2x1, "carrito": carrito, "lata": lata, "taper": taper,
       "mochila": mochila, "caja": caja, "libro": libro, "auto_viejo": auto_viejo}


def draw(dr, *names):
    for n in names:
        ALL[n](dr)
