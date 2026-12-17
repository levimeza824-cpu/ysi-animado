# Marca de agua de YouTube para Historia Chueca (PNG transparente, cuadrado, <1 MB)
import os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__))
FB = os.path.join(H, "..", "_fuentes", "Montserrat-Black.ttf")
S = 600  # se dibuja grande y se reduce
src = Image.open(os.path.join(H, "salida", "perfil_youtube.png")).convert("RGBA").resize((S, S), Image.LANCZOS)
mask = Image.new("L", (S * 4, S * 4), 0)
ImageDraw.Draw(mask).ellipse((22, 22, S * 4 - 22, S * 4 - 22), fill=255)
mask = mask.resize((S, S), Image.LANCZOS)
circ = Image.new("RGBA", (S, S), (0, 0, 0, 0)); circ.paste(src, (0, 0), mask)
# 1) solo el logo redondo
circ.resize((300, 300), Image.LANCZOS).save(os.path.join(H, "salida", "marca_agua_logo.png"))
# 2) logo + cinta roja SUSCRÍBETE abajo
im = circ.copy(); d = ImageDraw.Draw(im)
f = ImageFont.truetype(FB, 64)
x0, y0, x1, y1 = 40, S - 150, S - 40, S - 50
d.rounded_rectangle((x0 + 6, y0 + 8, x1 + 6, y1 + 8), 22, fill=(0, 0, 0, 150))
d.rounded_rectangle((x0, y0, x1, y1), 22, fill=(214, 20, 30, 255), outline=(246, 200, 92, 255), width=6)
d.text(((x0 + x1) / 2, (y0 + y1) / 2 + 2), "SUSCRÍBETE", font=f, anchor="mm", fill="white", stroke_width=3, stroke_fill=(90, 0, 0))
im.resize((300, 300), Image.LANCZOS).save(os.path.join(H, "salida", "marca_agua_suscribete.png"))
print("ok")
