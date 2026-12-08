"""Mundo de 'Leyendas de Medianoche' para el kit de shorts (ESPANOL/_dinero/kit.py):
- títeres que se mueven: o_fantasma (flota) y o_tunche (sombra con ojos), con caras que cambian;
- fondos de noche (ciudad limeña con balcones, selva con luciérnagas) y luz de luna;
- utilería: casa Matusita (normal / ventana encendida), farol, tele de los 70, sillón, carpa, linterna, palafito, ave nocturna.
Cada config.py del canal hace: from _misterio import *  (después de agregar CANAL_MISTERIO al sys.path)."""
import json, math, os, random, sys
from PIL import Image, ImageDraw, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, ".."))
CANAL = os.path.join(ROOT, "canal")
sys.path.insert(0, os.path.join(ROOT, "_kit", "herramientas"))
from caritas import face as _face

INK = (39, 25, 37, 255)
WIN = (255, 214, 100, 255)
GHOST = (248, 248, 255, 255)
S = 2

MOODS = {"noche": {"sun": {"azimuth": 210, "elevation": 45, "color": "#d8dcff", "intensity": 2.5},
                   "sky": {"top": "#1a1c4a", "horizon": "#6a4a9a"},
                   "fill": {"sky": "#a8a4f0", "ground": "#5a4870", "intensity": 1.7}, "exposure": 1.2}}
FLOOR, ROOM = "#4a3a72", "#5a4a9a"
GROUND = {"color": "#3a3058"}
MUSIC = "misterio"
GREEN, PURPLE, BLUE = (60, 170, 90, 255), (120, 70, 200, 255), (70, 120, 220, 255)
RED = (200, 50, 70, 255)


# --------------------------------------------------------------- títeres
def _puppet(name, img, faces, center, diameter):
    """títere de objeto: la imagen entera es la 'cabeza' y cada cara es la imagen completa con otra expresión"""
    d = os.path.join(CANAL, "puppets", name)
    os.makedirs(os.path.join(d, "faces"), exist_ok=True)
    w, h = img.size
    img.save(os.path.join(d, "head.png"))
    Image.new("RGBA", (4, 4), (0, 0, 0, 0)).save(os.path.join(d, "body.png"))
    img.save(os.path.join(d, "preview.png"))
    rig = {"version": 2, "name": name, "size": [w, h], "feetY": h,
           "head": {"center": list(center), "diameter": diameter},
           "layers": {"body": {"file": "body.png", "box": [w // 2 - 2, h - 4, 4, 4], "pivot": [w / 2, h]},
                      "head": {"file": "head.png", "box": [0, 0, w, h], "pivot": [w / 2, h]}},
           "order": ["body", "head"], "faces": {}}
    for fname, fim in faces.items():
        fim.save(os.path.join(d, "faces", fname + ".png"))
        rig["faces"][fname] = {"file": f"faces/{fname}.png", "size": [w, h], "pivot": [w / 2, h],
                               "center": list(center), "diameter": diameter}
    json.dump(rig, open(os.path.join(d, "rig.json"), "w"), indent=1)


def fantasma():
    w, h = 600, 760
    m = Image.new("L", (w, h), 0); md = ImageDraw.Draw(m)
    md.ellipse([w * .14, h * .04, w * .86, h * .04 + w * .72], fill=255)
    md.rectangle([w * .14, h * .04 + w * .36, w * .86, h * .82], fill=255)
    for k in range(4):
        x0 = w * .14 + k * w * .18
        md.ellipse([x0, h * .74, x0 + w * .18, h * .94], fill=255)
    md.ellipse([w * .02, h * .5, w * .24, h * .62], fill=255)
    md.ellipse([w * .76, h * .46, w * .98, h * .58], fill=255)
    ol = m.filter(ImageFilter.MaxFilter(15))
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    im.paste(Image.new("RGBA", (w, h), INK), (0, 0), ol)
    im.paste(Image.new("RGBA", (w, h), GHOST), (0, 0), m)
    d = ImageDraw.Draw(im)
    for x in (.32, .68):
        d.ellipse([w * x - 40, h * .5, w * x + 40, h * .55], fill=(255, 170, 190, 200))
    exprs = {"neutral": "abiertos", "happy": "feliz", "shocked": "susto", "sobrado": "sobrado", "enojado": "enojado", "apretados": "apretados"}
    faces = {k: _face(im.copy(), v, .5, .36, .5) for k, v in exprs.items()}
    _puppet("o_fantasma", faces["neutral"], faces, (w / 2, h * .36), w * .72)


def tunche():
    """sombra con capucha y sombrero de paja, ojos grandes: da miedito pero es de dibujo"""
    w, h = 620, 900
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    cloak = [(w * .5, h * .14), (w * .9, h * .98), (w * .1, h * .98)]
    d.polygon(cloak, fill=(78, 52, 120, 255))
    d.line(cloak + [cloak[0]], fill=INK, width=10, joint="curve")
    for k in range(6):
        x = w * .14 + k * w * .145
        d.polygon([(x, h * .98), (x + w * .07, h * .9), (x + w * .14, h * .98)], fill=(50, 32, 80, 255))
    d.ellipse([w * .2, h * .12, w * .8, h * .52], fill=(70, 46, 110, 255), outline=INK, width=10)
    d.ellipse([w * .27, h * .2, w * .73, h * .46], fill=(26, 16, 40, 255))
    d.ellipse([w * .02, h * .1, w * .98, h * .2], fill=(200, 160, 80, 255), outline=INK, width=8)       # sombrero de paja
    d.pieslice([w * .25, h * -.04, w * .75, h * .3], 180, 360, fill=(215, 175, 95, 255), outline=INK, width=8)
    d.line([(w * .27, h * .13), (w * .73, h * .13)], fill=(140, 60, 40, 255), width=14)
    for k in range(9):
        x = w * .08 + k * w * .105
        d.line([(x, h * .175), (x - 8, h * .23)], fill=(200, 160, 80, 255), width=6)
    exprs = {"neutral": "abiertos", "happy": "sobrado", "shocked": "susto", "enojado": "enojado", "dormido": "dormido"}
    faces = {k: _face(im.copy(), v, .5, .33, .36) for k, v in exprs.items()}
    _puppet("o_tunche", faces["neutral"], faces, (w / 2, h * .33), w * .6)


# --------------------------------------------------------------- fondos
def _sky(d, w, h, top=(10, 12, 40), bot=(70, 40, 120)):
    for y in range(h):
        t = y / h
        d.line([(0, y), (w, y)], fill=tuple(int(top[i] + (bot[i] - top[i]) * t) for i in range(3)) + (255,))


def _stars(d, w, h, n, seed=3):
    r = random.Random(seed)
    for _ in range(n):
        x, y, rr = r.uniform(0, w), r.uniform(0, h), r.choice((1, 1, 2, 3))
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 230, r.randint(140, 255)))


def _moon(im, cx, cy, r):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for k in range(10, 0, -1):
        rr = r * (1 + k * .18); gd.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=(230, 255, 200, 16))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * .3)))
    d = ImageDraw.Draw(im)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=(245, 248, 215, 255))
    d.ellipse([cx - r * .4, cy - r * .3, cx - r * .1, cy], fill=(225, 230, 195, 255))
    d.ellipse([cx + r * .15, cy + r * .2, cx + r * .4, cy + r * .45], fill=(225, 230, 195, 255))


def _balcon_facade(d, x, w, top, base, col, seed):
    r = random.Random(seed)
    d.rectangle([x, top, x + w, base], fill=col, outline=INK, width=6)
    d.rectangle([x - 8, top - 18, x + w + 8, top], fill=tuple(max(0, c - 25) for c in col[:3]) + (255,), outline=INK, width=6)
    # balcón limeño de madera (cerrado, con celosías)
    bx0, bx1, by0, by1 = x + w * .15, x + w * .85, top + (base - top) * .12, top + (base - top) * .45
    d.rectangle([bx0, by0, bx1, by1], fill=(92, 52, 36, 255), outline=INK, width=6)
    for k in range(5):
        cx = bx0 + (k + .5) * (bx1 - bx0) / 5
        lit = r.random() < .3
        d.rectangle([cx - (bx1 - bx0) / 14, by0 + 14, cx + (bx1 - bx0) / 14, by1 - 20], fill=WIN if lit else (40, 28, 50, 255))
    d.rectangle([bx0 - 6, by1 - 18, bx1 + 6, by1], fill=(70, 38, 26, 255), outline=INK, width=5)
    d.rectangle([x + w * .4, base - (base - top) * .35, x + w * .6, base], fill=(50, 30, 30, 255), outline=INK, width=5)


def wall_ciudad(dr):
    """pared del set: calle de noche del centro de Lima con balcones"""
    w, h = 1600, 600
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    _sky(d, w, h, (12, 14, 46), (60, 40, 110))
    _stars(d, w, h * .5, 160)
    _moon(im, 1320, 110, 62)
    d = ImageDraw.Draw(im)
    cols = [(70, 80, 140, 255), (110, 70, 120, 255), (60, 110, 120, 255), (120, 90, 70, 255), (80, 70, 150, 255)]
    x = -30
    k = 0
    while x < w:
        fw = 260 + (k % 3) * 40
        _balcon_facade(d, x, fw, 170 + (k % 2) * 50, h - 60, cols[k % len(cols)], k)
        x += fw + 10; k += 1
    d.rectangle([0, h - 60, w, h], fill=(30, 24, 50, 255))
    dr.save(im.resize((w * S, h * S)), "set_wall.png", w, h)


def wall_selva(dr):
    w, h = 1600, 600
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    _sky(d, w, h, (20, 34, 70), (60, 90, 110))
    _stars(d, w, h * .4, 120, 5)
    _moon(im, 300, 100, 56)
    d = ImageDraw.Draw(im)
    r = random.Random(9)
    for layer, (col, base) in enumerate((((48, 100, 92, 255), 330), ((36, 80, 70, 255), 400), ((26, 62, 52, 255), 470))):
        for k in range(14):
            x = r.uniform(-50, w)
            tw = r.uniform(18, 34)
            top = base - r.uniform(120, 260)
            d.rectangle([x - tw / 2, top, x + tw / 2, h], fill=col)
            for j in range(4):
                cx, cy, rr = x + r.uniform(-90, 90), top + r.uniform(-40, 40), r.uniform(60, 110)
                d.ellipse([cx - rr, cy - rr * .6, cx + rr, cy + rr * .6], fill=col)
        for k in range(7):                           # lianas
            x = r.uniform(0, w)
            d.line([(x, 0), (x + r.uniform(-30, 30), base - 40)], fill=col, width=5)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    for k in range(40):                              # luciérnagas
        x, y = r.uniform(0, w), r.uniform(200, h - 80)
        gd.ellipse([x - 10, y - 10, x + 10, y + 10], fill=(220, 255, 120, 90))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(5)))
    d = ImageDraw.Draw(im)
    for x, y in ((240, 470), (1180, 500)):          # ojos entre las hojas
        for ex in (x - 16, x + 16):
            d.ellipse([ex - 9, y - 6, ex + 9, y + 6], fill=(255, 230, 80, 255))
            d.ellipse([ex - 2, y - 5, ex + 2, y + 5], fill=INK)
    d.rectangle([0, h - 40, w, h], fill=(30, 56, 44, 255))
    dr.save(im.resize((w * S, h * S)), "set_wall.png", w, h)


def backdrop_selva():
    p = os.path.join(CANAL, "bg", "selva_noche.jpg")
    w, h = 2048, 868
    im = Image.new("RGBA", (w, h)); d = ImageDraw.Draw(im)
    _sky(d, w, h, (22, 30, 70), (70, 90, 120))
    _stars(d, w, h * .55, 260, 7)
    _moon(im, 1500, 180, 70)
    d = ImageDraw.Draw(im)
    r = random.Random(4)
    for col, base in (((48, 96, 92, 255), 640), ((32, 70, 64, 255), 720)):
        pts = [(0, h)] + [(x, base - 60 * abs(math.sin(x / 140)) - r.uniform(0, 30)) for x in range(0, w + 40, 40)] + [(w, h)]
        d.polygon(pts, fill=col)
    im.convert("RGB").save(p, quality=90)
    return {"image": "bg/selva_noche.jpg", "blur": 3}


# --------------------------------------------------------------- utilería
def casa_matusita(dr):
    """casona de 2 pisos con balcón; versión 'luz' con la ventana del 2.º piso encendida (y algo mirando)"""
    for name, lit in (("casa_matusita.png", False), ("casa_luz.png", True)):
        w, h = 900, 1000
        im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        B = lambda b: [v * S for v in b]
        d.rectangle(B([40, 120, 860, 990]), fill=(176, 160, 196, 255), outline=INK, width=10 * S)
        d.rectangle(B([20, 90, 880, 130]), fill=(140, 120, 165, 255), outline=INK, width=8 * S)
        d.line(B([40, 520, 860, 520]), fill=INK, width=8 * S)
        for x in (100, 560):                                     # 2.º piso: balcones
            d.rectangle(B([x, 190, x + 240, 460]), fill=(92, 52, 36, 255), outline=INK, width=8 * S)
            for k in range(3):
                cx = x + 40 + k * 80
                on = lit and x == 560 and k == 1
                d.rectangle(B([cx - 26, 220, cx + 26, 420]), fill=WIN if on else (30, 22, 40, 255), outline=INK, width=4 * S)
                if on:                                           # dos ojitos en la ventana
                    for ex in (cx - 10, cx + 10):
                        d.ellipse(B([ex - 6, 290, ex + 6, 304]), fill=INK)
            d.rectangle(B([x - 10, 440, x + 250, 470]), fill=(70, 38, 26, 255), outline=INK, width=6 * S)
        for x in (110, 620):                                     # 1.er piso
            d.rectangle(B([x, 610, x + 170, 840]), fill=(40, 30, 50, 255), outline=INK, width=8 * S)
            for k in range(1, 4):
                d.line(B([x + k * 42, 610, x + k * 42, 840]), fill=(90, 90, 100, 255), width=4 * S)
        d.rectangle(B([380, 640, 520, 990]), fill=(70, 40, 30, 255), outline=INK, width=8 * S)
        d.ellipse(B([492, 800, 506, 814]), fill=(220, 190, 80, 255))
        dr.save(im, name, w, h)


def farol(dr):
    w, h = 220, 900
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([0, 0, w * S, 300 * S], fill=(255, 220, 120, 110))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(30)))
    d = ImageDraw.Draw(im); B = lambda b: [v * S for v in b]
    d.rectangle(B([96, 200, 124, 880]), fill=(40, 40, 50, 255), outline=INK, width=5 * S)
    d.rectangle(B([70, 860, 150, 900]), fill=(40, 40, 50, 255), outline=INK, width=5 * S)
    d.polygon(B([60, 90, 160, 90, 140, 200, 80, 200]), fill=(255, 225, 120, 255), outline=INK)
    d.line(B([60, 90, 160, 90, 140, 200, 80, 200, 60, 90]), fill=INK, width=6 * S)
    d.polygon(B([50, 90, 110, 40, 170, 90]), fill=(40, 40, 50, 255), outline=INK)
    dr.save(im, "farol.png", w, h)


def tele(dr):
    """tele de los 70 con 'EN VIVO'; con caras"""
    w, h = 600, 560
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); B = lambda b: [v * S for v in b]
    d.line(B([230, 90, 160, 10]), fill=INK, width=6 * S); d.line(B([370, 90, 440, 10]), fill=INK, width=6 * S)
    d.rounded_rectangle(B([30, 90, 570, 480]), 40 * S, fill=(150, 95, 55, 255), outline=INK, width=10 * S)
    d.rounded_rectangle(B([70, 130, 420, 440]), 50 * S, fill=(170, 200, 190, 255), outline=INK, width=8 * S)
    for y in (180, 260, 340):
        d.ellipse(B([460, y, 520, y + 60]), fill=(220, 200, 150, 255), outline=INK, width=5 * S)
    d.rectangle(B([90, 480, 130, 550]), fill=INK); d.rectangle(B([470, 480, 510, 550]), fill=INK)
    from PIL import ImageFont
    f = ImageFont.truetype(os.path.join(ROOT, "ESPANOL", "centavo-short", "fonts", "ArchivoBlack-Regular.ttf"), 34 * S)
    d.rounded_rectangle(B([110, 380, 300, 425]), 10 * S, fill=(220, 40, 50, 255))
    d.text(B([124, 382]), "EN VIVO", font=f, fill=(255, 255, 255, 255))
    dr.save(im, "tele.png", w, h)
    dr.faces("tele", 0.41, 0.42, 0.5, ("susto", "feliz"))


def sillon(dr):
    w, h = 560, 520
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); B = lambda b: [v * S for v in b]
    d.rounded_rectangle(B([80, 40, 480, 330]), 60 * S, fill=(140, 40, 70, 255), outline=INK, width=9 * S)
    d.rounded_rectangle(B([20, 200, 140, 440]), 40 * S, fill=(120, 30, 60, 255), outline=INK, width=9 * S)
    d.rounded_rectangle(B([420, 200, 540, 440]), 40 * S, fill=(120, 30, 60, 255), outline=INK, width=9 * S)
    d.rounded_rectangle(B([110, 290, 450, 440]), 30 * S, fill=(160, 50, 80, 255), outline=INK, width=9 * S)
    for x in (60, 480):
        d.rectangle(B([x, 440, x + 24, 510]), fill=(70, 40, 30, 255), outline=INK, width=4 * S)
    dr.save(im, "sillon.png", w, h)
    dr.faces("sillon", 0.5, 0.33, 0.45, ("susto", "dormido"))


def carpa(dr):
    w, h = 900, 620
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); B = lambda b: [v * S for v in b]
    d.polygon(B([450, 40, 880, 600, 20, 600]), fill=(230, 120, 50, 255))
    d.polygon(B([450, 40, 880, 600, 600, 600]), fill=(200, 95, 40, 255))
    d.line(B([450, 40, 880, 600, 20, 600, 450, 40]), fill=INK, width=10 * S, joint="curve")
    d.polygon(B([450, 200, 560, 600, 340, 600]), fill=(40, 25, 30, 255), outline=INK)
    d.line(B([450, 200, 560, 600]), fill=INK, width=6 * S); d.line(B([450, 200, 340, 600]), fill=INK, width=6 * S)
    dr.save(im, "carpa.png", w, h)


def linterna(dr):
    w, h = 340, 460
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0))
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
    gd.ellipse([0, 60 * S, w * S, 400 * S], fill=(255, 220, 120, 120))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(26)))
    d = ImageDraw.Draw(im); B = lambda b: [v * S for v in b]
    d.arc(B([110, 10, 230, 120]), 180, 360, fill=INK, width=10 * S)
    d.rectangle(B([90, 60, 250, 110]), fill=(60, 60, 70, 255), outline=INK, width=6 * S)
    d.rounded_rectangle(B([100, 110, 240, 380]), 30 * S, fill=(255, 225, 120, 255), outline=INK, width=8 * S)
    d.rectangle(B([80, 380, 260, 440]), fill=(60, 60, 70, 255), outline=INK, width=6 * S)
    dr.save(im, "linterna.png", w, h)
    dr.faces("linterna", 0.5, 0.52, 0.42, ("susto", "feliz"))


def palafito(dr):
    w, h = 900, 760
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); B = lambda b: [v * S for v in b]
    for x in (120, 330, 570, 780):
        d.rectangle(B([x - 14, 470, x + 14, 760]), fill=(90, 60, 40, 255), outline=INK, width=5 * S)
    d.rectangle(B([80, 300, 820, 480]), fill=(150, 105, 60, 255), outline=INK, width=9 * S)
    d.polygon(B([30, 310, 450, 60, 870, 310]), fill=(200, 170, 90, 255))
    d.line(B([30, 310, 450, 60, 870, 310, 30, 310]), fill=INK, width=9 * S, joint="curve")
    for k in range(12):
        x = 60 + k * 70
        d.line(B([x, 300, x + 20, 330]), fill=(160, 130, 60, 255), width=5 * S)
    d.rectangle(B([380, 340, 520, 480]), fill=WIN, outline=INK, width=7 * S)
    dr.save(im, "palafito.png", w, h)


def ave(dr):
    """ave nocturna en su rama (ojos grandes)"""
    w, h = 520, 600
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); B = lambda b: [v * S for v in b]
    d.rounded_rectangle(B([0, 500, 520, 540]), 18 * S, fill=(90, 60, 40, 255), outline=INK, width=6 * S)
    d.ellipse(B([120, 120, 400, 520]), fill=(140, 115, 90, 255), outline=INK, width=9 * S)
    d.ellipse(B([170, 300, 350, 500]), fill=(200, 180, 150, 255))
    d.polygon(B([140, 150, 170, 60, 220, 130]), fill=(140, 115, 90, 255), outline=INK)
    d.polygon(B([380, 150, 350, 60, 300, 130]), fill=(140, 115, 90, 255), outline=INK)
    d.polygon(B([240, 290, 280, 290, 260, 330]), fill=(230, 180, 60, 255), outline=INK)
    dr.save(im, "ave.png", w, h)
    dr.faces("ave", 0.5, 0.36, 0.48, ("abiertos", "susto", "sobrado"))


# =============================================================== Chilca (ovnis): look más realista y oscuro
import numpy as _np


def _noise(w, h, scale, seed, octaves=4):
    """ruido suave (valor) para texturas realistas: arena, nubes, vía láctea"""
    r = _np.random.default_rng(seed)
    out = _np.zeros((h, w), _np.float32); amp, tot = 1.0, 0.0
    for o in range(octaves):
        s = max(1, int(scale / (2 ** o)))
        g = r.random((h // s + 2, w // s + 2)).astype(_np.float32)
        im = Image.fromarray((g * 255).astype(_np.uint8)).resize((w + 2 * s, h + 2 * s), Image.BICUBIC)
        out += _np.asarray(im, _np.float32)[:h, :w] / 255 * amp; tot += amp; amp *= 0.5
    return out / tot


def _night_desert(w, h, seed=21, horizon=.62, moon=(.78, .2), sea=True):
    """cielo nocturno con vía láctea, mar con reflejo de luna y pampa de arena con grano"""
    y = _np.linspace(0, 1, h)[:, None]
    sky = _np.dstack([6 + 26 * y, 8 + 30 * y, 22 + 46 * y]) * _np.ones((1, w, 1))
    n = _noise(w, h, 220, seed); band = _np.exp(-((_np.linspace(0, 1, w)[None, :] * .8 + y * .9 - .75) ** 2) / .02)
    sky += (n[..., None] * band[..., None] * _np.array([40, 42, 60])) * (y < horizon)[..., None]
    img = _np.clip(sky, 0, 255)
    r = _np.random.default_rng(seed)
    hy = int(h * horizon)
    for _ in range(int(w * h / 900)):                                   # estrellas
        sx, sy = r.integers(0, w), r.integers(0, hy - 4)
        img[sy, sx] = _np.minimum(255, img[sy, sx] + r.uniform(60, 230))
    im = Image.fromarray(img.astype(_np.uint8)).convert("RGBA")
    mx, my = int(w * moon[0]), int(h * moon[1])
    _moon(im, mx, my, int(w * .028))
    d = ImageDraw.Draw(im)
    if sea:                                                             # mar oscuro con olas y camino de luna
        sh = int(h * .08)
        for yy in range(hy, hy + sh):
            t = (yy - hy) / sh
            d.line([(0, yy), (w, yy)], fill=(10 + int(8 * t), 18 + int(10 * t), 34 + int(10 * t), 255))
        for k in range(260):
            yy = hy + r.uniform(0, sh); xx = mx + r.normal(0, w * .03 * (1 + (yy - hy) / sh * 2))
            ln = r.uniform(6, 30)
            d.line([(xx - ln, yy), (xx + ln, yy)], fill=(190, 200, 210, int(r.uniform(60, 170))), width=2)
        hy += sh
    sand = _noise(w, h - hy, 90, seed + 1, 5)                           # pampa con dunas y grano
    grain = _np.random.default_rng(seed + 2).random((h - hy, w)) * .25
    yy = _np.linspace(0, 1, h - hy)[:, None]
    base = _np.dstack([46 + 40 * yy, 40 + 32 * yy, 44 + 26 * yy])
    val = (0.6 + 0.5 * sand + grain)[..., None]
    land = Image.fromarray(_np.clip(base * val, 0, 255).astype(_np.uint8)).convert("RGBA")
    m = Image.new("L", land.size, 0); md = ImageDraw.Draw(m)
    pts = [(0, 0)] + [(x, 30 + 26 * math.sin(x / 260 + seed) + 18 * math.sin(x / 90)) for x in range(0, w + 20, 20)] + [(w, 0)]
    md.rectangle([0, 0, w, land.height], fill=255); md.polygon(pts, fill=0)
    im.paste(land, (0, hy), m)
    return im


def backdrop_chilca():
    p = os.path.join(CANAL, "bg", "chilca_noche.jpg")
    im = _night_desert(2400, 1000, 31, .6, (.18, .18))
    d = ImageDraw.Draw(im)
    for k in range(40):                                                 # luces lejanas del pueblo
        x = 1500 + k * 14 + random.Random(k).uniform(-6, 6)
        d.ellipse([x - 2, 598, x + 2, 602], fill=(255, 190, 110, 200))
    im.convert("RGB").filter(ImageFilter.GaussianBlur(1)).save(p, quality=92)
    return {"image": "bg/chilca_noche.jpg", "blur": 2}


def wall_chilca(dr):
    w, h = 1600, 600
    im = _night_desert(w, h, 44, .55, (.7, .22))
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)      # luces raras sobre el mar
    for x, y in ((420, 150), (520, 170), (1180, 110)):
        gd.ellipse([x - 30, y - 30, x + 30, y + 30], fill=(255, 240, 200, 110))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14)))
    d = ImageDraw.Draw(im)
    for x, y in ((420, 150), (520, 170), (1180, 110)):
        d.ellipse([x - 5, y - 5, x + 5, y + 5], fill=(255, 255, 235, 255))
    fog = Image.new("RGBA", im.size, (0, 0, 0, 0)); fd = ImageDraw.Draw(fog)  # neblina baja
    for k in range(18):
        x = random.Random(k).uniform(-200, w); fd.ellipse([x, h * .62, x + 500, h * .9], fill=(150, 160, 190, 40))
    im.alpha_composite(fog.filter(ImageFilter.GaussianBlur(40)))
    dr.save(im.resize((w * S, h * S)), "set_wall.png", w, h)


def ovni():
    """platillo metálico realista (degradado + remaches) con luces; caras = estados de luz: neutral (apagado),
    happy (luces blancas), shocked (luces rojas), enojado (rayo de luz hacia abajo)"""
    w, h = 900, 900
    def make(lights, beam=False):
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
        if beam:
            b = Image.new("RGBA", (w, h), (0, 0, 0, 0)); bd = ImageDraw.Draw(b)
            bd.polygon([(w * .4, h * .36), (w * .6, h * .36), (w * .95, h), (w * .05, h)], fill=(220, 240, 255, 110))
            im.alpha_composite(b.filter(ImageFilter.GaussianBlur(18)))
        if lights:
            gl = Image.new("RGBA", (w, h), (0, 0, 0, 0)); gd = ImageDraw.Draw(gl)
            gd.ellipse([w * .02, h * .14, w * .98, h * .46], fill=lights[:3] + (120,))
            im.alpha_composite(gl.filter(ImageFilter.GaussianBlur(40)))
        body = Image.new("RGBA", (w, h), (0, 0, 0, 0)); bd = ImageDraw.Draw(body)
        for k in range(40):                                              # disco con degradado metálico
            t = k / 39
            c = int(60 + 120 * (1 - abs(t - .35) * 1.6))
            bd.ellipse([w * .06 + t * 6, h * .26 + t * h * .06, w * .94 - t * 6, h * .38 - t * h * .015], fill=(c, c + 4, c + 12, 255))
        bd.pieslice([w * .3, h * .1, w * .7, h * .42], 180, 360, fill=(70, 90, 110, 255))   # cúpula oscura
        bd.pieslice([w * .36, h * .14, w * .5, h * .3], 200, 260, fill=(170, 200, 220, 140))
        for k in range(9):
            x = w * .14 + k * w * .09
            col = lights[:3] + (255,) if lights else (40, 44, 50, 255)
            bd.ellipse([x - 13, h * .325 - 9, x + 13, h * .325 + 9], fill=col)
        bd.ellipse([w * .36, h * .35, w * .64, h * .4], fill=(25, 28, 34, 255))
        im.alpha_composite(body)
        return im
    faces = {"neutral": make(None), "happy": make((255, 248, 220)), "shocked": make((255, 60, 50)), "enojado": make((200, 230, 255), True)}
    _puppet("o_ovni", faces["neutral"], faces, (w / 2, h * .3), w * .9)


def gris():
    """silueta alta y flaca a contraluz, ojos negros enormes; caras: neutral (ojos negros), shocked (ojos que brillan)"""
    w, h = 420, 1000
    def make(glow):
        im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        col = (96, 102, 114, 255)
        d.ellipse([w * .2, 0, w * .8, h * .3], fill=col)                         # cabeza grande
        d.polygon([(w * .3, h * .24), (w * .7, h * .24), (w * .58, h * .34), (w * .42, h * .34)], fill=col)
        d.rectangle([w * .46, h * .3, w * .54, h * .38], fill=col)                # cuello fino
        d.rounded_rectangle([w * .33, h * .36, w * .67, h * .66], 40, fill=col)   # torso
        for x0, x1 in ((.36, .45), (.55, .64)):                                   # piernas
            d.rounded_rectangle([w * x0, h * .64, w * x1, h * .99], 16, fill=col)
        for s_ in (-1, 1):                                                        # brazos largos
            x = w * (.5 + s_ * .2)
            d.line([(x, h * .39), (x + s_ * w * .1, h * .6), (x + s_ * w * .08, h * .78)], fill=col, width=22, joint="curve")
        sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); sd = ImageDraw.Draw(sh)    # sombreado lateral
        sd.ellipse([w * .5, 0, w * .9, h * .3], fill=(40, 44, 60, 110)); sd.rectangle([w * .52, h * .36, w * .7, h, ], fill=(40, 44, 60, 90))
        im.alpha_composite(Image.composite(sh, Image.new("RGBA", (w, h), (0, 0, 0, 0)), im.split()[3]))
        d = ImageDraw.Draw(im)
        for s_ in (-1, 1):                                                        # ojos negros almendrados e inclinados
            e = Image.new("RGBA", (200, 110), (0, 0, 0, 0)); ed = ImageDraw.Draw(e)
            ed.ellipse([0, 0, 199, 109], fill=(255, 255, 235, 255) if glow else (6, 6, 10, 255))
            if not glow:
                ed.ellipse([40, 20, 70, 44], fill=(170, 180, 205, 170))
            e = e.resize((int(w * .25), int(h * .075))).rotate(28 * s_, expand=True, resample=Image.BICUBIC)
            im.alpha_composite(e, (int(w * (.5 + s_ * .14) - e.width / 2), int(h * .135 - e.height / 2)))
        if glow:
            g = Image.new("RGBA", (w, h), (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
            gd.ellipse([w * .15, h * .05, w * .85, h * .26], fill=(255, 255, 220, 130))
            im.alpha_composite(g.filter(ImageFilter.GaussianBlur(20)))
        return im
    faces = {"neutral": make(False), "shocked": make(True)}
    _puppet("o_gris", faces["neutral"], faces, (w / 2, h * .15), w * .6)


def fogata(dr):
    for name, on in (("fogata.png", True), ("fogata_off.png", False)):
        w, h = 520, 520
        im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); B = lambda b: [v * S for v in b]
        if on:
            g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
            gd.ellipse(B([0, 40, 520, 520]), fill=(255, 150, 60, 120)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(40 * S)))
        d = ImageDraw.Draw(im)
        for a, b in (((90, 470), (430, 400)), ((90, 400), (430, 470))):
            d.line(B([*a, *b]), fill=(70, 48, 34, 255), width=34 * S)
        if on:
            d.polygon(B([170, 430, 260, 160, 350, 430]), fill=(255, 140, 40, 255))
            d.polygon(B([205, 430, 265, 260, 320, 430]), fill=(255, 220, 110, 255))
        else:
            for k in range(5):
                d.line(B([230 + k * 14, 380, 220 + k * 20, 200 - k * 20]), fill=(140, 140, 150, 120), width=8 * S)
        dr.save(im, name, w, h)


def radio(dr):
    w, h = 520, 380
    im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); d = ImageDraw.Draw(im); B = lambda b: [v * S for v in b]
    d.line(B([380, 70, 470, 0]), fill=(40, 40, 46, 255), width=8 * S)
    d.rounded_rectangle(B([20, 70, 500, 370]), 26 * S, fill=(52, 50, 48, 255), outline=(20, 20, 22, 255), width=6 * S)
    for k in range(9):
        d.line(B([60, 120 + k * 22, 250, 120 + k * 22]), fill=(28, 28, 30, 255), width=8 * S)
    d.rounded_rectangle(B([290, 110, 470, 190]), 10 * S, fill=(120, 150, 90, 255))
    d.line(B([330, 110, 330, 190]), fill=(220, 40, 40, 255), width=4 * S)
    for x in (320, 430):
        d.ellipse(B([x - 26, 250, x + 26, 302]), fill=(30, 30, 32, 255), outline=(90, 90, 96, 255), width=4 * S)
    dr.save(im, "radio.png", w, h)


def linterna_real(dr):
    for name, on in (("linterna_on.png", True), ("linterna_off.png", False)):
        w, h = 360, 300
        im = Image.new("RGBA", (w * S, h * S), (0, 0, 0, 0)); B = lambda b: [v * S for v in b]
        if on:
            g = Image.new("RGBA", im.size, (0, 0, 0, 0)); gd = ImageDraw.Draw(g)
            gd.polygon(B([250, 150, 360, 20, 360, 280]), fill=(255, 245, 200, 150)); im.alpha_composite(g.filter(ImageFilter.GaussianBlur(14 * S)))
        d = ImageDraw.Draw(im)
        d.rounded_rectangle(B([30, 120, 200, 180]), 16 * S, fill=(40, 40, 44, 255))
        d.polygon(B([200, 110, 260, 90, 260, 210, 200, 190]), fill=(60, 60, 66, 255))
        d.ellipse(B([245, 90, 275, 210]), fill=(255, 250, 210, 255) if on else (70, 72, 80, 255))
        dr.save(im, name, w, h)
