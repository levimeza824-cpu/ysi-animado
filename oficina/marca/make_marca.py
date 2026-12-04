"""Foto de perfil (800x800) y portada (2560x1440) para 'Dinero en 1 Minuto'. Uso: python make_marca.py"""
import os, json, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
C = os.path.join(ROOT, "canal")
HERO = os.path.join(C, "puppets", "hero")
BLACK = os.path.join(ROOT, "ESPANOL", "centavo-short", "fonts", "ArchivoBlack-Regular.ttf")
OUT = os.path.join(HERE, "salida"); os.makedirs(OUT, exist_ok=True)
LINE = (39, 25, 37, 255); WHITE = (255, 255, 255, 255); GOLD = (255, 214, 64, 255)
RED = (230, 40, 50, 255); GREEN = (40, 170, 90, 255); PURPLE = (59, 42, 128, 255); PINK = (255, 120, 190, 255)
F = lambda px: ImageFont.truetype(BLACK, px)

def hero(face="happy", armL=0, armR=0):
    r = json.load(open(os.path.join(HERO, "rig.json")))
    W, H = r["size"]
    cv = Image.new("RGBA", (W + 400, H + 200), (0, 0, 0, 0)); ox, oy = 200, 150
    for name in r["order"]:
        L = r["layers"][name]; im = Image.open(os.path.join(HERO, L["file"])).convert("RGBA")
        x, y, w, h = L["box"]; ang = {"armL": armL, "armR": armR}.get(name, 0)
        if ang:
            px, py = L["pivot"]; big = Image.new("RGBA", cv.size, (0, 0, 0, 0)); big.paste(im, (ox + x, oy + y), im)
            big = big.rotate(ang, center=(ox + px, oy + py), resample=Image.BICUBIC); cv.alpha_composite(big)
        else:
            cv.alpha_composite(im, (ox + x, oy + y))
        if name == "head":
            fc = r["faces"][face]; fim = Image.open(os.path.join(HERO, fc["file"])).convert("RGBA")
            s = r["head"]["diameter"] / fc["diameter"]
            fim = fim.resize((int(fim.width * s), int(fim.height * s)), Image.LANCZOS)
            hx, hy = r["head"]["center"]
            cv.alpha_composite(fim, (int(ox + hx - fc["center"][0] * s), int(oy + hy - fc["center"][1] * s)))
    return cv.crop(cv.getbbox())

def card(path, h):
    im = Image.open(path).convert("RGBA"); im = im.crop(im.getbbox())
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

def paste(bg, im, cx, by, shadow=True):
    x, y = int(cx - im.width / 2), int(by - im.height)
    if shadow:
        sh = Image.new("RGBA", bg.size, (0, 0, 0, 0)); a = im.split()[3].point(lambda v: v * 0.35)
        blk = Image.new("RGBA", im.size, (20, 10, 30, 255)); blk.putalpha(a)
        sh.alpha_composite(blk, (x + 14, y + 18)); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    bg.alpha_composite(im, (x, y))

def rays(w, h, c1, c2, n=18, cx=None, cy=None):
    im = Image.new("RGBA", (w, h), c1); d = ImageDraw.Draw(im)
    cx = w / 2 if cx is None else cx; cy = h * 0.55 if cy is None else cy; R = max(w, h) * 2
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + 0.5) / n
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=c2)
    return im

def text(d, xy, s, px, fill=WHITE, stroke=LINE, sw=None, anchor="mm"):
    d.text(xy, s, font=F(px), fill=fill, stroke_width=sw if sw is not None else max(3, px // 9), stroke_fill=stroke, anchor=anchor)

def boton(bg, cx, cy, s, px, col=RED):
    d = ImageDraw.Draw(bg); f = F(px); w = f.getlength(s) + px * 1.6; h = px * 1.9
    d.rounded_rectangle([cx - w / 2 + 8, cy - h / 2 + 10, cx + w / 2 + 8, cy + h / 2 + 10], h / 2, fill=(20, 10, 30, 160))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], h / 2, fill=col, outline=LINE, width=max(4, px // 10))
    d.text((cx, cy + 2), s, font=f, fill=WHITE, anchor="mm")

def cronometro(px, num="1", col=GOLD):
    im = Image.new("RGBA", (px, int(px * 1.18)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    r = px // 2 - 6; cx, cy = px // 2, int(px * 1.18) - r - 6
    d.rounded_rectangle([cx - px * 0.09, cy - r - px * 0.16, cx + px * 0.09, cy - r + 4], 8, fill=col, outline=LINE, width=px // 40)
    d.ellipse([cx - r, cy - r, cx + r, cy + r], fill=col, outline=LINE, width=px // 30)
    r2 = int(r * 0.8); d.ellipse([cx - r2, cy - r2, cx + r2, cy + r2], fill=WHITE, outline=LINE, width=px // 60)
    for k in range(12):
        a = 2 * math.pi * k / 12; d.line([cx + r2 * 0.85 * math.cos(a), cy + r2 * 0.85 * math.sin(a), cx + r2 * 0.95 * math.cos(a), cy + r2 * 0.95 * math.sin(a)], fill=LINE, width=px // 70)
    d.pieslice([cx - r2 * 0.8, cy - r2 * 0.8, cx + r2 * 0.8, cy + r2 * 0.8], -90, -30, fill=(140, 240, 160, 255))
    d.text((cx, cy + px * 0.02), num, font=F(int(r2 * 1.0)), fill=LINE, anchor="mm")
    d.text((cx, cy + r2 * 0.62), "MIN", font=F(int(r2 * 0.26)), fill=LINE, anchor="mm")
    return im

H_HAPPY = hero("happy", armL=-150, armR=150)
H_SMILE = hero("happy")
H_SHOCK = hero("shocked", armL=-140, armR=140)
coin = card(os.path.join(C, "centavo", "cards", "moneda_feliz.png"), 300)
coin_plain = card(os.path.join(C, "centavo", "cards", "moneda.png"), 300)
pila = card(os.path.join(C, "centavo", "cards", "pila_25.png"), 500)
maletin = card(os.path.join(C, "millon", "cards", "maletin_feliz.png"), 420)
fajo = card(os.path.join(C, "millon", "cards", "fajo.png"), 380)
alcancia = card(os.path.join(C, "millon", "cards", "alcancia_feliz.png"), 420)

def circle_guide(im):           # recorte circular (como lo muestra YouTube) para la vista previa
    m = Image.new("L", im.size, 0); ImageDraw.Draw(m).ellipse([0, 0, im.width - 1, im.height - 1], fill=255)
    o = Image.new("RGBA", im.size, (0, 0, 0, 0)); o.paste(im, (0, 0), m); return o

# ---------------- PERFIL 800x800 (todo lo importante dentro del círculo)
S = 800
def perfil1():   # el muñeco feliz + cronómetro dorado
    bg = rays(S, S, PURPLE, (95, 60, 190, 255), cx=400, cy=430)
    h = H_HAPPY.resize((int(H_HAPPY.width * 520 / H_HAPPY.height), 520), Image.LANCZOS)
    paste(bg, h, 330, 760)
    paste(bg, cronometro(300), 590, 560)
    d = ImageDraw.Draw(bg); text(d, (400, 130), "$ EN 1 MIN", 92, GOLD)
    return bg
def perfil2():   # cronómetro gigante con $1
    bg = rays(S, S, GREEN, (60, 200, 115, 255), cx=400, cy=400)
    paste(bg, cronometro(560, "$"), 400, 730)
    return bg
def perfil3():   # moneda con cara + "1 MIN"
    bg = rays(S, S, (255, 190, 40, 255), GOLD, cx=400, cy=400)
    c = coin.resize((480, int(coin.height * 480 / coin.width)), Image.LANCZOS); paste(bg, c, 400, 560)
    d = ImageDraw.Draw(bg); text(d, (400, 650), "EN 1 MIN", 100, WHITE)
    return bg
def perfil4():   # cara del muñeco sorprendido + billetes + listón SUSCRÍBETE
    bg = rays(S, S, (225, 70, 140, 255), PINK, cx=400, cy=420)
    paste(bg, fajo.resize((560, int(fajo.height * 560 / fajo.width))), 400, 700)
    h = H_SHOCK.resize((int(H_SHOCK.width * 470 / H_SHOCK.height), 470), Image.LANCZOS); paste(bg, h, 400, 640)
    boton(bg, 400, 670, "SUSCRÍBETE", 58)
    return bg

for i, fn in enumerate([perfil1, perfil2, perfil3, perfil4], 1):
    im = fn().convert("RGB"); im.save(os.path.join(OUT, f"perfil_{i}.png"))
# hoja de vista previa (en círculo, como se verá)
sheet = Image.new("RGB", (4 * 420 + 50, 470), (245, 245, 245))
for i in range(4):
    p = circle_guide(Image.open(os.path.join(OUT, f"perfil_{i+1}.png")).convert("RGBA").resize((400, 400), Image.LANCZOS))
    sheet.paste(p, (10 + i * 430, 10), p); ImageDraw.Draw(sheet).text((210 + i * 430, 440), f"Opción {i+1}", font=F(28), fill=(30, 30, 30), anchor="mm")
sheet.save(os.path.join(OUT, "perfil_vista_previa.png"))

# ---------------- PORTADA 2560x1440 (zona segura para todos: 1546x423 al centro)
BW, BH = 2560, 1440; SX0, SX1, SY0, SY1 = (BW - 1546) // 2, (BW + 1546) // 2, (BH - 423) // 2, (BH + 423) // 2
def portada(c1, c2, titulo_col, sub, boton_txt, izq, der, extra=None):
    bg = rays(BW, BH, c1, c2, n=28, cx=BW / 2, cy=BH * 0.62)
    d = ImageDraw.Draw(bg)
    # personajes en las orillas de la zona segura
    paste(bg, izq, SX0 + 140, SY1 - 4); paste(bg, der, SX1 - der.width / 2 - 20, SY1 - 4)
    text(d, (BW / 2, SY0 + 62), "DINERO EN", 92, WHITE)
    text(d, (BW / 2, SY0 + 165), "1 MINUTO", 124, titulo_col)
    text(d, (BW / 2, SY0 + 252), sub, 38, WHITE, sw=5)
    boton(bg, BW / 2, SY0 + 340, boton_txt, 44 if len(boton_txt) < 20 else 34)
    if extra: extra(bg, d)
    return bg

def sz(im, h): return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)
ports = [
    portada(PURPLE, (95, 60, 190, 255), GOLD, "FINANZAS FÁCILES · UN SHORT NUEVO CADA DÍA", "SUSCRÍBETE 🔔".replace(" 🔔", ""),
            sz(H_HAPPY, 400), sz(pila, 250)),
    portada(GREEN, (60, 200, 115, 255), GOLD, "AHORRA · INVIERTE · SAL DE DEUDAS", "SUSCRÍBETE… O SIGUES PAGANDO EL MÍNIMO",
            sz(H_SHOCK, 400), sz(maletin, 220)),
    portada((225, 70, 140, 255), PINK, GOLD, "LO QUE NADIE TE EXPLICÓ DEL DINERO", "SUSCRÍBETE",
            sz(H_SMILE, 400), sz(alcancia, 210)),
    portada((255, 170, 30, 255), GOLD, WHITE, "TODOS LOS DÍAS A LAS 7:00 PM", "SUSCRÍBETE Y ACTIVA LA 🔔".replace(" 🔔", " CAMPANITA"),
            sz(H_HAPPY, 400), sz(cronometro(330), 300)),
]
for i, im in enumerate(ports, 1):
    im.convert("RGB").save(os.path.join(OUT, f"portada_{i}.jpg"), quality=92)
    # vista previa con la zona segura marcada (solo para revisar)
    pv = im.convert("RGB").copy(); ImageDraw.Draw(pv).rectangle([SX0, SY0, SX1, SY1], outline=(0, 255, 255), width=6)
    pv.resize((1280, 720)).save(os.path.join(OUT, f"_guia_portada_{i}.jpg"), quality=80)
print("listo:", sorted(os.listdir(OUT)))

# ---------------- PORTADA DE FACEBOOK 1640x924
# Computadora: se ve la franja central de 1640x624. Celular: se ve todo (16:9).
# Abajo a la izquierda va la foto de perfil de la página: ahí no va nada importante.
FW, FH = 1640, 924; FY0, FY1 = (FH - 624) // 2, (FH + 624) // 2
fb = rays(FW, FH, GREEN, (60, 200, 115, 255), n=28, cx=FW / 2, cy=FH * 0.6)
d = ImageDraw.Draw(fb)
paste(fb, sz(H_SHOCK, 430), 360, FY1 - 20)
paste(fb, sz(maletin, 230), FW - 250, FY1 - 40)
text(d, (FW / 2 + 60, FY0 + 120), "DINERO EN", 104, WHITE)
text(d, (FW / 2 + 60, FY0 + 240), "1 MINUTO", 140, GOLD)
text(d, (FW / 2 + 60, FY0 + 340), "AHORRA · INVIERTE · SAL DE DEUDAS", 38, WHITE, sw=5)
boton(fb, FW / 2 + 60, FY0 + 440, "SÍGUENOS… O SIGUES PAGANDO EL MÍNIMO", 34)
fb.convert("RGB").save(os.path.join(OUT, "portada_facebook.jpg"), quality=92)
pv = fb.convert("RGB").copy(); g = ImageDraw.Draw(pv)
g.rectangle([0, FY0, FW - 1, FY1], outline=(0, 255, 255), width=5)
g.ellipse([40, FY1 - 140, 300, FY1 + 120], outline=(255, 0, 0), width=5)
pv.resize((820, 462)).save(os.path.join(OUT, "_guia_portada_facebook.jpg"), quality=80)

# ---------------- MARCA DE AGUA DE YOUTUBE (150x150, PNG transparente, sale abajo a la derecha)
def agua(fn, name):
    big = Image.new("RGBA", (600, 600), (0, 0, 0, 0)); fn(big)
    big = big.crop(big.getbbox()); s = 600 / max(big.size)
    sq = Image.new("RGBA", (600, 600), (0, 0, 0, 0)); big = big.resize((int(big.width * s * 0.96), int(big.height * s * 0.96)), Image.LANCZOS)
    sq.alpha_composite(big, ((600 - big.width) // 2, (600 - big.height) // 2))
    sq.resize((150, 150), Image.LANCZOS).save(os.path.join(OUT, f"marca_agua_{name}.png"), optimize=True)
    return sq

def a1(im):   # cronómetro con $ (igual que la foto de perfil 2)
    im.alpha_composite(cronometro(560, "$"), (20, 0))
def a2(im):   # moneda sonriente + "SUSCRÍBETE"
    c = coin.resize((440, int(coin.height * 440 / coin.width)), Image.LANCZOS); im.alpha_composite(c, (80, 10))
    boton(im, 300, 500, "SUSCRÍBETE", 62)
def a3(im):   # círculo verde con "DINERO EN 1 MIN"
    d = ImageDraw.Draw(im); d.ellipse([20, 20, 580, 580], fill=GREEN, outline=LINE, width=18)
    d.ellipse([60, 60, 540, 540], outline=WHITE, width=8)
    text(d, (300, 215), "DINERO", 104, WHITE); text(d, (300, 325), "EN 1", 118, GOLD); text(d, (300, 432), "MIN", 104, WHITE)

marcas = [agua(a1, "1_cronometro"), agua(a2, "2_suscribete"), agua(a3, "3_logo")]
# vista previa: cada marca sobre un cuadro de video, en la esquina como la pone YouTube
frame = os.path.join(ROOT, "ESPANOL", "cafe-short", "Cafe_casa.mp4")
import subprocess
fpng = os.path.join(OUT, "_frame.png")
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", "20", "-i", frame, "-frames:v", "1", "-vf", "scale=540:960", fpng], check=True)
pv = Image.new("RGB", (3 * 560 + 20, 1000), (240, 240, 240))
for i, m in enumerate(marcas):
    f = Image.open(fpng).convert("RGBA"); w = m.resize((110, 110), Image.LANCZOS)
    f.alpha_composite(w, (540 - 110 - 20, 960 - 110 - 150)); pv.paste(f.convert("RGB"), (20 + i * 560, 20))
pv.save(os.path.join(OUT, "marca_agua_vista_previa.jpg"), quality=85); os.remove(fpng)
