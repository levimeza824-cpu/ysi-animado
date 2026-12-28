# Marca nueva "Cuentacasos | Historias Reales". No toca los archivos de Historia Chueca. Sin creditos.
import os, shutil
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import make_marca as M   # reutiliza el texto dorado
S = os.path.join(M.H, "salida", "cuentacasos"); os.makedirs(S, exist_ok=True)
F = lambda n: ImageFont.truetype(M.FB, n)
def fit(t, w, n):
    while F(n).getlength(t) > w: n -= 2
    return F(n)
def fondo(W, H, cy):
    s = Image.open(os.path.join(M.H, "fuentes_ia", "portada_ia.png")).convert("RGB")
    k = max(W / s.width, H / s.height); s = s.resize((round(s.width * k), round(s.height * k)), Image.LANCZOS)
    x, y = (s.width - W) // 2, (s.height - H) // 2; c = s.crop((x, y, x + W, y + H)).convert("RGBA")
    m = Image.new("L", (W, H), 0); ImageDraw.Draw(m).ellipse((W * .29, cy - W * .1, W * .71, cy + W * .1), fill=200)
    return Image.composite(Image.new("RGBA", (W, H), (5, 6, 18, 255)), c, m.filter(ImageFilter.GaussianBlur(W * .035))).convert("RGBA")
def textos(c, cx, cy, w):
    f = fit("CUENTACASOS", w, 300); u = f.size
    M.gold_text(c, (cx, cy - u * .45), "CUENTACASOS", f, stroke=max(4, u // 16))
    d = ImageDraw.Draw(c)
    d.text((cx, cy + u * .45), "HISTORIAS REALES", font=fit("HISTORIAS REALES", w * .8, 200), anchor="mm", fill="white", stroke_width=max(3, u // 25), stroke_fill="black")
    g = fit("AMOR · TRAICIÓN · MISTERIO", w * .84, 200); y = cy + u * 1.2; h = g.size * .85
    d.rounded_rectangle((cx - w * .47, y - h, cx + w * .47, y + h), h * .5, fill=(200, 18, 30), outline=M.GOLD, width=3)
    d.text((cx, y), "AMOR · TRAICIÓN · MISTERIO", font=g, anchor="mm", fill="white")
yt = fondo(2560, 1440, 720); textos(yt, 1280, 700, 800); yt.convert("RGB").save(f"{S}/portada_youtube.jpg", quality=94)
fb = fondo(1640, 624, 312); textos(fb, 820, 290, 510); fb.convert("RGB").save(f"{S}/portada_facebook.jpg", quality=95)
p = Image.open(os.path.join(M.S, "perfil_youtube.png")).convert("RGBA"); d = ImageDraw.Draw(p)
f = fit("CUENTACASOS", 540, 120)
d.rounded_rectangle((95, 590, 705, 700), 28, fill=(200, 18, 30), outline=M.GOLD, width=7)
d.text((400, 645), "CUENTACASOS", font=f, anchor="mm", fill="white", stroke_width=4, stroke_fill=(70, 0, 0))
p.convert("RGB").save(f"{S}/perfil.png")
c = Image.new("RGB", (1640, 1500), "white"); a = yt.convert("RGB"); ImageDraw.Draw(a).rectangle((507, 508, 2053, 931), outline=(0, 255, 0), width=4)
c.paste(a.resize((1200, 675)), (0, 0)); q = p.convert("RGB"); c.paste(q.resize((400, 400)), (1220, 0)); c.paste(q.resize((98, 98)), (1220, 430)); c.paste(fb.convert("RGB"), (0, 700))
c.save("/tmp/claude-0/s/206803743164/scratchpad/cc.jpg")
