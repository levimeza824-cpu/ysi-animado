"""Marca del canal 'Biblia Curiosa': perfil 800x800, portada YouTube 2560x1440, portada Facebook 1640x624,
marca de agua 300x300 (SUSCRÍBETE). Todo dibujado con PIL. Uso: PY make_marca_fe.py"""
import os, sys, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "_kit", "herramientas")); sys.path.insert(0, os.path.join(ROOT, "oficina", "marca"))
from caritas import face
BLACK = os.path.join(ROOT, "ESPANOL", "centavo-short", "fonts", "ArchivoBlack-Regular.ttf")
OUT = os.path.join(HERE, "salida"); os.makedirs(OUT, exist_ok=True)
F = lambda px: ImageFont.truetype(BLACK, px)
LINE = (39, 25, 37, 255); WHITE = (255, 255, 255, 255); GOLD = (255, 205, 60, 255); CREAM = (255, 246, 222, 255)
NAVY = (22, 34, 92, 255); NAVY2 = (40, 62, 150, 255); RED = (225, 38, 48, 255); BROWN = (150, 70, 40, 255)

def rays(w, h, c1, c2, n=24, cx=None, cy=None):
    im = Image.new("RGBA", (w, h), c1); d = ImageDraw.Draw(im)
    cx = w / 2 if cx is None else cx; cy = h / 2 if cy is None else cy; R = max(w, h) * 2
    for k in range(n):
        a0, a1 = 2 * math.pi * k / n, 2 * math.pi * (k + .5) / n
        d.polygon([(cx, cy), (cx + R * math.cos(a0), cy + R * math.sin(a0)), (cx + R * math.cos(a1), cy + R * math.sin(a1))], fill=c2)
    return im

def glow(im, cx, cy, r, col=(255, 225, 120)):
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for k in range(12, 0, -1):
        rr = r * k / 12; d.ellipse([cx - rr, cy - rr, cx + rr, cy + rr], fill=col + (int(26 * (13 - k) / 12 * 2),))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * .15)))

def libro(w, expr="feliz"):
    """Libro abierto con cara (la mascota del canal)."""
    S = 3; W, H = w * S, int(w * .72) * S
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im); lw = 7 * S * w // 600
    cx = W / 2
    d.polygon([(W*.03, H*.30), (cx, H*.42), (W*.97, H*.30), (W*.97, H*.92), (cx, H*.99), (W*.03, H*.92)], fill=BROWN, outline=LINE, width=lw)
    for side in (-1, 1):
        ox = lambda f: cx + side * f * W / 2
        pts = [(cx, H*.36), (ox(.35), H*.10), (ox(.90), H*.16), (ox(.90), H*.86), (ox(.35), H*.80), (cx, H*.92)]
        d.polygon(pts, fill=CREAM, outline=LINE, width=lw)
        for j in range(5):
            y = H * (.34 + j * .085) + (0 if side < 0 else 0)
            d.line([(ox(.18), y + H*.02), (ox(.78), y - H*.02)], fill=(205, 190, 160, 255), width=lw)
    d.line([(cx, H*.36), (cx, H*.92)], fill=LINE, width=lw)
    d.polygon([(cx - W*.025, H*.88), (cx + W*.025, H*.88), (cx + W*.025, H*1.0), (cx, H*.97), (cx - W*.025, H*1.0)], fill=RED, outline=LINE, width=lw//2)
    im = im.resize((w, int(w * .72)), Image.LANCZOS)
    return face(im, expr, .5, .43, .48)

def paste(bg, im, cx, by, shadow=True):
    x, y = int(cx - im.width / 2), int(by - im.height)
    if shadow:
        sh = Image.new("RGBA", bg.size, (0, 0, 0, 0)); a = im.split()[3].point(lambda v: v * .35)
        blk = Image.new("RGBA", im.size, (10, 10, 30, 255)); blk.putalpha(a)
        sh.alpha_composite(blk, (x + 12, y + 16)); bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    bg.alpha_composite(im, (x, y))

def text(d, xy, s, px, fill=WHITE, sw=None, anchor="mm"):
    d.text(xy, s, font=F(px), fill=fill, stroke_width=sw if sw is not None else max(3, px // 9), stroke_fill=LINE, anchor=anchor)

def boton(bg, cx, cy, s, px, col=RED, campana=True):
    d = ImageDraw.Draw(bg); f = F(px); extra = px * 1.3 if campana else 0
    w = f.getlength(s) + px * 1.6 + extra; h = px * 1.9
    d.rounded_rectangle([cx - w/2 + 8, cy - h/2 + 10, cx + w/2 + 8, cy + h/2 + 10], h/2, fill=(10, 10, 30, 150))
    d.rounded_rectangle([cx - w/2, cy - h/2, cx + w/2, cy + h/2], h/2, fill=col, outline=LINE, width=max(4, px // 10))
    d.text((cx - extra/2, cy + 2), s, font=f, fill=WHITE, anchor="mm")
    if campana:   # campanita dibujada
        bx, by, r = cx + w/2 - px * 1.25, cy, px * .5
        d.pieslice([bx - r, by - r*1.2, bx + r, by + r*.8], 180, 360, fill=GOLD, outline=LINE, width=3)
        d.polygon([(bx - r, by - r*.2), (bx + r, by - r*.2), (bx + r*1.2, by + r*.5), (bx - r*1.2, by + r*.5)], fill=GOLD, outline=LINE, width=3)
        d.ellipse([bx - r*.25, by + r*.45, bx + r*.25, by + r*.85], fill=GOLD, outline=LINE, width=3)

def estrellas(bg, n, box, seed=3):
    import random; R = random.Random(seed); d = ImageDraw.Draw(bg); x0, y0, x1, y1 = box
    for _ in range(n):
        x, y, s = R.uniform(x0, x1), R.uniform(y0, y1), R.uniform(6, 16)
        d.polygon([(x, y - s), (x + s*.3, y - s*.3), (x + s, y), (x + s*.3, y + s*.3), (x, y + s), (x - s*.3, y + s*.3), (x - s, y), (x - s*.3, y - s*.3)], fill=(255, 240, 170, 230))

# ---------- PERFIL 800x800
S = 800
p = rays(S, S, NAVY, NAVY2, cx=400, cy=380); estrellas(p, 25, (40, 40, 760, 300))
glow(p, 400, 380, 330); paste(p, libro(600), 400, 640)
d = ImageDraw.Draw(p); text(d, (400, 700), "¿Y SI…?", 92, GOLD)
p.convert("RGB").save(os.path.join(OUT, "perfil.png"))
m = Image.new("L", (S, S), 0); ImageDraw.Draw(m).ellipse([0, 0, S-1, S-1], fill=255)
pv = Image.new("RGB", (S, S), (245, 245, 245)); pv.paste(p.convert("RGB"), (0, 0), m); pv.save(os.path.join(OUT, "_vista_perfil.png"))

# ---------- PORTADA YOUTUBE 2560x1440 (zona segura 1546x423 al centro)
BW, BH = 2560, 1440; SX0, SX1, SY0, SY1 = (BW-1546)//2, (BW+1546)//2, (BH-423)//2, (BH+423)//2
def portada(w, h, sx0, sx1, sy0, sy1, k=1.0, libros=None):
    bg = rays(w, h, NAVY, NAVY2, n=30, cx=w/2, cy=h*.62); estrellas(bg, int(70*k), (0, 0, w, h), 5)
    glow(bg, w/2, (sy0+sy1)/2, (sy1-sy0)*1.2)
    d = ImageDraw.Draw(bg); cy = (sy0 + sy1) / 2; sh = sy1 - sy0
    bw, lx, rx, by = libros or (int(sh*.7), sx0 + sh*.38, sx1 - sh*.38, sy1 - 6)
    paste(bg, libro(bw, "feliz"), lx, by); paste(bg, libro(bw, "susto"), rx, by)
    text(d, (w/2, sy0 + sh*.18), "BIBLIA CURIOSA", int(sh*.27), GOLD)
    text(d, (w/2, sy0 + sh*.43), "HISTORIAS BONITAS · CURIOSIDADES · ¿QUÉ PASARÍA SI…?", int(sh*.075), WHITE, sw=5)
    text(d, (w/2, sy0 + sh*.58), "UN VIDEO NUEVO CADA DÍA", int(sh*.07), (190, 215, 255, 255), sw=5)
    boton(bg, w/2, sy0 + sh*.82, "SUSCRÍBETE", int(sh*.1))
    return bg
portada(BW, BH, SX0, SX1, SY0, SY1).convert("RGB").save(os.path.join(OUT, "portada_youtube.jpg"), quality=92)
g = Image.open(os.path.join(OUT, "portada_youtube.jpg")).convert("RGBA"); dg = ImageDraw.Draw(g)
dg.rectangle([SX0, SY0, SX1, SY1], outline=(0, 255, 120, 255), width=6); g.convert("RGB").save(os.path.join(OUT, "_guia_portada_youtube.jpg"), quality=85)

# ---------- PORTADA FACEBOOK 1640x624 (en celular se recorta a los lados: todo al centro)
FW, FH = 1640, 624
portada(FW, FH, 300, 1340, 90, 560, .5, libros=(260, 185, 1455, 600)).convert("RGB").save(os.path.join(OUT, "portada_facebook.jpg"), quality=92)

# ---------- MARCA DE AGUA (YouTube: 150x150 mínimo, PNG transparente) → 300x300
wm = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); dw = ImageDraw.Draw(wm)
dw.ellipse([8, 8, 292, 292], fill=RED, outline=WHITE, width=10)
b = libro(190); wm.alpha_composite(b, (55, 52))
dw.text((150, 240), "SUSCRÍBETE", font=F(34), fill=WHITE, stroke_width=4, stroke_fill=LINE, anchor="mm")
wm.save(os.path.join(OUT, "marca_agua_suscribete.png"))
print("ok")
