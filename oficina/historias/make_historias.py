"""Historias 'Nuevo video' 1080x1920 para Instagram/Facebook. Uso: python make_historias.py"""
import os, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
FONT = os.path.join(ROOT, "ESPANOL/centavo-short/fonts/ArchivoBlack-Regular.ttf")
OUT = os.path.join(ROOT, "publicados/historias"); os.makedirs(OUT, exist_ok=True)
F = lambda px: ImageFont.truetype(FONT, px)
SHORTS = "app cafe millon celular inflacion empezar loteria aguinaldo hora suscripciones regla72 auto banco cajetilla renta despido deuda hipoteca billetes sueldo libertad deudas2 cien reto365 regla503020 reto52 unoxciento mil30 aburridos quiebra mbappe vender colchon gotagota invito billetera dosxuno delivery tarjetacaja vecino horasextra".split()
MEMES = ["pago", "cafecito", "tarjeta", "suscripcion", "boleto", "enero", "credito", "semanal", "porhora", "cuenta", "amigo", "barato", "app30", "descuento", "estreno", "horas"]

def card(src, label, name):
    base = src.convert("RGB").resize((1080, 1920))
    bg = base.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.45))
    w, h = 760, 1351; th = base.resize((w, h))
    mask = Image.new("L", (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w, h), 40, fill=255)
    x, y = (1080 - w) // 2, 300
    sh = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle((x - 10, y - 10, x + w + 10, y + h + 10), 48, fill=(255, 255, 255, 255))
    bg.paste(sh, (0, 0), sh); bg.paste(th, (x, y), mask)
    d = ImageDraw.Draw(bg)
    f = F(84); tw = d.textlength(label, font=f)
    d.rounded_rectangle((540 - tw / 2 - 50, 120, 540 + tw / 2 + 50, 250), 65, fill=(230, 30, 35))
    d.text((540, 185), label, font=f, fill="white", anchor="mm")
    # flecha hacia arriba + texto
    d.polygon([(540, 1690), (500, 1735), (580, 1735)], fill=(255, 214, 0))
    d.text((540, 1785), "YA ESTÁ EN MI PERFIL", font=F(62), fill=(255, 214, 0), anchor="mm", stroke_width=4, stroke_fill="black")
    d.text((540, 1860), "@Dinero_En_1_Minuto", font=F(40), fill="white", anchor="mm", stroke_width=4, stroke_fill="black")
    bg.save(os.path.join(OUT, f"historia_{name}.jpg"), quality=90)

for n in SHORTS:
    card(Image.open(os.path.join(ROOT, f"publicados/miniaturas/{n}_vertical.jpg")), "NUEVO VIDEO", n)
for n in MEMES:
    fr = os.path.join(HERE, f"_{n}.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "5.5", "-i", os.path.join(ROOT, f"entregas/memes/meme_{n}.mp4"), "-frames:v", "1", fr], check=True)
    card(Image.open(fr), "NUEVO MEME", n); os.remove(fr)
print("OK", len(SHORTS) + len(MEMES))
