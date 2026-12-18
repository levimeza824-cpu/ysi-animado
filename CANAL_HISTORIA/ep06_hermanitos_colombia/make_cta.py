# Botón rojo SUSCRÍBETE + campanita (PNG transparente 1080x1920) para los llamados a la acción.
import os
from PIL import Image, ImageDraw, ImageFont
H = os.path.dirname(os.path.abspath(__file__))
F = os.path.join(H, "..", "_fuentes", "Montserrat-Black.ttf")
def boton(path, y=1600, texto="SUSCRÍBETE"):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = ImageFont.truetype(F, 76); w = d.textlength(texto, font=f)
    bw = int(w + 120 + 150); x0 = (1080 - bw) // 2
    d.rounded_rectangle((x0 + 8, y + 10, x0 + bw + 8, y + 150), 40, fill=(0, 0, 0, 120))
    d.rounded_rectangle((x0, y, x0 + bw, y + 140), 40, fill=(230, 20, 30, 255), outline=(255, 255, 255, 255), width=6)
    d.text((x0 + 60, y + 70), texto, font=f, fill="white", anchor="lm")
    cx, cy = x0 + bw - 85, y + 68                     # campanita
    d.pieslice((cx - 38, cy - 44, cx + 38, cy + 36), 180, 360, fill="white")
    d.rectangle((cx - 38, cy - 5, cx + 38, cy + 22), fill="white")
    d.polygon([(cx - 48, cy + 28), (cx + 48, cy + 28), (cx + 38, cy + 14), (cx - 38, cy + 14)], fill="white")
    d.ellipse((cx - 11, cy + 28, cx + 11, cy + 46), fill="white"); d.ellipse((cx - 7, cy - 56, cx + 7, cy - 42), fill="white")
    im.save(path)
os.makedirs(os.path.join(H, "cta"), exist_ok=True)
boton(os.path.join(H, "cta", "suscribete.png"))
boton(os.path.join(H, "cta", "suscribete_arriba.png"), y=330)
print("ok")
