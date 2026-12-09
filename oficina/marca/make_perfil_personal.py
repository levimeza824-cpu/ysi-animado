"""Portada de Facebook para el PERFIL PERSONAL de Levi Meza (finanzas). Uso: PY make_perfil_personal.py
Reusa las piezas de make_marca.py (al importarlo vuelve a generar sus archivos, que quedan iguales)."""
import os
from PIL import ImageDraw
import make_marca as M

FW, FH = 1640, 924; FY0, FY1 = (FH - 624) // 2, (FH + 624) // 2
fb = M.rays(FW, FH, M.GREEN, (60, 200, 115, 255), n=28, cx=FW / 2, cy=FH * 0.6)
d = ImageDraw.Draw(fb)
M.paste(fb, M.sz(M.H_HAPPY, 400), 300, FY1 - 20)
M.paste(fb, M.sz(M.maletin, 220), FW - 240, FY1 - 40)
CX = FW / 2 + 90
M.text(d, (CX, FY0 + 95), "TE EXPLICO EL DINERO", 74, M.WHITE)
M.text(d, (CX, FY0 + 215), "EN 1 MINUTO", 132, M.GOLD)
M.text(d, (CX, FY0 + 318), "DEUDAS · TARJETAS · PRÉSTAMOS · AHORRO", 33, M.WHITE, sw=5)
M.boton(fb, CX, FY0 + 420, "SÍGUEME… O SIGUES PAGANDO EL MÍNIMO", 34)
out = os.path.join(M.OUT, "portada_perfil_personal.jpg")
fb.convert("RGB").save(out, quality=92)
pv = fb.convert("RGB").copy(); g = ImageDraw.Draw(pv)
g.rectangle([0, FY0, FW - 1, FY1], outline=(0, 255, 255), width=5)
pv.resize((820, 462)).save(os.path.join(M.OUT, "_guia_portada_perfil_personal.jpg"), quality=80)
print(out)
