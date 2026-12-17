# Marca de Historia Chueca: perfil (800x800) y portada de YouTube (2560x1440, zona segura 1546x423 al centro).
import os
from PIL import Image, ImageDraw, ImageFont, ImageFilter
H = os.path.dirname(os.path.abspath(__file__)); S = os.path.join(H, "salida"); os.makedirs(S, exist_ok=True)
FB = os.path.join(H, "..", "_fuentes", "Montserrat-Black.ttf")
GOLD, GOLD2 = (246, 200, 92), (196, 140, 40)
def gold_text(base, xy, txt, font, anchor="mm", stroke=10):
    # texto dorado con degradado, contorno oscuro y sombra
    w, h = base.size
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 0)); ImageDraw.Draw(sh).text((xy[0] + 8, xy[1] + 12), txt, font=font, anchor=anchor, fill=(0, 0, 0, 200), stroke_width=stroke, stroke_fill=(0, 0, 0, 200))
    base.alpha_composite(sh.filter(ImageFilter.GaussianBlur(8)))
    mask = Image.new("L", (w, h), 0); ImageDraw.Draw(mask).text(xy, txt, font=font, anchor=anchor, fill=255)
    ImageDraw.Draw(base).text(xy, txt, font=font, anchor=anchor, fill=(25, 18, 10, 255), stroke_width=stroke, stroke_fill=(25, 18, 10, 255))
    bbox = mask.getbbox(); grad = Image.new("RGBA", (w, h))
    gd = ImageDraw.Draw(grad)
    for y in range(bbox[1], bbox[3] + 1):
        k = (y - bbox[1]) / max(1, bbox[3] - bbox[1]); k = abs(k - 0.35) * 1.4
        c = tuple(int(GOLD[i] * (1 - k) + GOLD2[i] * k) for i in range(3)); gd.line((0, y, w, y), fill=c + (255,))
    base.paste(grad, (0, 0), mask)
# --- portada
src = Image.open(os.path.join(H, "fuentes_ia", "portada_ia.png")).convert("RGB")
ban = src.resize((2560, round(2560 * src.height / src.width)), Image.LANCZOS)
can = Image.new("RGBA", (2560, 1440), (8, 10, 24, 255)); can.paste(ban, (0, (1440 - ban.height) // 2))
vig = Image.new("L", (2560, 1440), 0); ImageDraw.Draw(vig).ellipse((700, 430, 1860, 1010), fill=190)
dark = Image.new("RGBA", (2560, 1440), (5, 6, 18, 255)); can = Image.composite(dark, can, vig.filter(ImageFilter.GaussianBlur(90))).convert("RGBA")
gold_text(can, (1280, 585), "HISTORIA", ImageFont.truetype(FB, 165))
gold_text(can, (1280, 745), "CHUECA", ImageFont.truetype(FB, 165))
d = ImageDraw.Draw(can); ft = ImageFont.truetype(FB, 46)
d.line((900, 836, 1660, 836), fill=GOLD + (255,), width=3)
d.text((1280, 880), "HISTORIAS REALES QUE SALIERON CHUECAS", font=ft, anchor="mm", fill="white", stroke_width=5, stroke_fill=(0, 0, 0))
can.convert("RGB").save(os.path.join(S, "portada_youtube.jpg"), quality=95)
# vista de prueba con la zona segura marcada
prev = can.copy(); ImageDraw.Draw(prev).rectangle((507, 508, 2053, 931), outline=(0, 255, 0, 255), width=6); prev.convert("RGB").resize((1280, 720)).save(os.path.join(S, "_portada_zona_segura.jpg"))
# --- perfil
p = Image.open(os.path.join(H, "fuentes_ia", "perfil_ia.png")).convert("RGBA").resize((800, 800), Image.LANCZOS)
p.convert("RGB").save(os.path.join(S, "perfil_youtube.png"))
print("ok")
