"""Portada de Facebook (1640x624) para el PERFIL PERSONAL de Levi Meza con el tema Fe Animada.
Uso: PY make_perfil_personal.py  -> salida/portada_perfil_personal.jpg (+ _guia_portada_perfil_personal.jpg)
Mismo fondo que la portada de la página; el texto va chico en la franja central (y 180-444, x 262-1378),
que se ve en celular, tableta y computadora."""
import os
from PIL import Image, ImageDraw, ImageFilter
import make_marca as M

W, H = 1640, 624
im, oy, ph = M.fondo(W, H)
cx, y0, bw, bh = W / 2, 232, 680, 175

# sombra suave detrás del texto
sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
ImageDraw.Draw(sh).rounded_rectangle([cx - bw * .55, y0 - 12, cx + bw * .55, y0 + bh + 12], 60, fill=(40, 10, 50, 105))
im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(30)))

# fila 1: HISTORIAS DE JESÚS (JESÚS en dorado)
A, B = "HISTORIAS DE ", "JESÚS"
f1 = M.F(M.BLACK, 90)
while M.bb(f1, A + B)[2] > bw:
    f1 = M.F(M.BLACK, f1.size - 2)
wa = f1.getlength(A); wt = M.bb(f1, A + B)[2]; x = cx - wt / 2
M.glow_text(im, x, y0, A, f1, M.WHITE)
M.glow_text(im, x + wa, y0 + (M.bb(f1, B)[1] - M.bb(f1, A)[1]), B, f1, M.GOLD)

# fila 2: píldora roja SÍGUEME + lema
cy = y0 + f1.size + 62
px = 30
fb = M.F(M.BLACK, px); t = "SÍGUEME"; l, tp, tw, th = M.bb(fb, t)
ph_ = px * 1.9; pw = tw + px * 1.8
tag = "Animadas · Video nuevo 7 PM (Perú)"
f2 = M.F(M.BOLD, px * 0.95); l2, tp2, tw2, th2 = M.bb(f2, tag)
rw = pw + px * 0.8 + tw2; rx = cx - rw / 2
d = ImageDraw.Draw(im)
d.rounded_rectangle([rx, cy - ph_ / 2, rx + pw, cy + ph_ / 2], ph_ / 2, fill=M.RED, outline=M.WHITE, width=3)
d.text((rx + (pw - tw) / 2 - l, cy - th / 2 - tp), t, font=fb, fill=M.WHITE)
d.text((rx + pw + px * 0.8 - l2, cy - th2 / 2 - tp2), tag, font=f2, fill=M.WHITE, stroke_width=3, stroke_fill=M.INK)

im.convert("RGB").save(os.path.join(M.OUT, "portada_perfil_personal.jpg"), quality=93)
g = im.copy(); gd = ImageDraw.Draw(g)
gd.rectangle((0, 180, W, 444), outline=(255, 255, 0, 255), width=4)
gd.rectangle((262, 0, W - 262, H), outline=(0, 255, 120, 255), width=4)
g.convert("RGB").save(os.path.join(M.OUT, "_guia_portada_perfil_personal.jpg"), quality=85)
print("ok")
