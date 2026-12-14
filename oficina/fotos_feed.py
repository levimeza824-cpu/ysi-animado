"""Foto de feed 4:5 (1080x1350): recorte de <n>_instagram.jpg + franja roja. Uso: python oficina/fotos_feed.py n1 n2 ..."""
import os, sys
from PIL import Image, ImageDraw, ImageFont
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
F = ImageFont.truetype(os.path.join(ROOT, "ESPANOL/centavo-short/fonts/ArchivoBlack-Regular.ttf"), 56)
for n in sys.argv[1:]:
    src = Image.open(os.path.join(ROOT, f"publicados/miniaturas/instagram/{n}_instagram.jpg")).convert("RGB").resize((1080, 1920))
    im = Image.new("RGB", (1080, 1350)); im.paste(src.crop((0, 200, 1080, 1400)), (0, 0))
    d = ImageDraw.Draw(im); d.rectangle((0, 1200, 1080, 1350), fill=(230, 30, 35))
    d.text((540, 1275), "VIDEO COMPLETO EN MI PERFIL", font=F, fill="white", anchor="mm")
    im.save(os.path.join(ROOT, f"publicados/fotos/foto_{n}.jpg"), quality=90); print("ok", n)
