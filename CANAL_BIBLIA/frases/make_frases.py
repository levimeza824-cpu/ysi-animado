"""Imágenes de Jesús con frase (sin música). Salida 4:5 (Facebook/Instagram) y 9:16 (TikTok).
Uso: python make_frases.py            -> hace todas las de FRASES
Frase: palabras entre *asteriscos* van en dorado."""
import os, re
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(HERE)
FD = os.path.join(os.path.dirname(ROOT), "CANAL_FE/marca/fonts")
SERIF = os.path.join(FD, "Lora-BoldItalic.ttf"); SERIF_R = os.path.join(FD, "Lora-Bold.ttf")
BLACK = os.path.join(os.path.dirname(ROOT), "ESPANOL/centavo-short/fonts/ArchivoBlack-Regular.ttf")
OUT = os.path.join(HERE, "salida"); os.makedirs(OUT, exist_ok=True)
GOLD = (255, 212, 90); RED = (200, 30, 40)

# nombre: (imagen, gancho arriba, frase, cita, llamado)
# (fecha de publicación, imagen[@recorte], gancho arriba, frase, cita, llamado en la imagen, pregunta para el texto)
FRASES = {
 "mano":     ("2026-12-15", "agua-anim/img/30.png", "SI ESTÁS LEYENDO ESTO, ES PARA TI", "No tengas miedo. *Toma mi mano*, yo no te voy a soltar.", "Inspirado en Mateo 14:31", "ESCRIBE \"AMÉN\" SI LA RECIBES"),
 "tormenta": ("2026-12-16", "tormenta-anim/img/21.png", "PARA QUIEN ESTÁ EN MEDIO DE UNA TORMENTA", "La misma voz que calmó el mar *puede calmar tu corazón*.", "Inspirado en Marcos 4:39", "COMPÁRTELO CON QUIEN LO NECESITA"),
 "lloro":    ("2026-12-17", "lazaro-anim/img/17.png", "DIOS NO ESTÁ LEJOS DE TU DOLOR", "Jesús *lloró* con sus amigos antes de devolverles la alegría.", "Inspirado en Juan 11:35", "ESCRIBE \"AMÉN\" SI CREES QUE VIENE TU ALEGRÍA"),
 "soyyo":    ("2026-12-18", "agua-anim/img/17.png@0.0", "CUANDO TODO SE MUEVE A TU ALREDEDOR", "\"No tengas miedo, *soy yo*.\"", "Inspirado en Mateo 14:27", "ESCRIBE \"AMÉN\" SI HOY NECESITABAS ESTO"),
 "nombre":   ("2026-12-19", "zaqueo-anim/img/30.png", "DIOS NO SE OLVIDÓ DE TI", "Te conoce *por tu nombre*, aunque te escondas entre la multitud.", "Inspirado en Lucas 19:5", "ESCRIBE TU NOMBRE EN LOS COMENTARIOS"),
 "tefe":     ("2026-12-20", "manto-anim/img/23.png", "SI LLEVAS AÑOS ESPERANDO UN MILAGRO", "Tu fe *no pasó desapercibida*. Él te vio.", "Inspirado en Marcos 5:34", "ESCRIBE \"AMÉN\" SI LO CREES"),
 "sed":      ("2026-12-21", "samaritana-anim/img/20.png", "SI NADA TE LLENA EL CORAZÓN", "\"Yo tengo agua para *tu sed más profunda*.\"", "Inspirado en Juan 4:14", "COMPÁRTELO CON QUIEN LO NECESITA"),
 "levantate":("2026-12-22", "jairo-anim/img/22.png", "PARA QUIEN SIENTE QUE YA NO PUEDE", "Él toma tu mano y te dice: *levántate*.", "Inspirado en Marcos 5:41", "ESCRIBE \"ME LEVANTO\" SI LO RECIBES"),
 "poco":     ("2026-12-23", "panes-anim/img/21.png", "SI SIENTES QUE NO TIENES SUFICIENTE", "Lo poco que tienes, en sus manos, *alcanza para muchos*.", "Inspirado en Juan 6:9", "ESCRIBE \"AMÉN\" SI LO CREES"),
 "nolugar":  ("2026-12-24", "nacimiento-anim/img/8.png", "ESTA NOCHE ES NOCHEBUENA", "No había lugar para ellos… *y Dios igual llegó*.", "Inspirado en Lucas 2:7", "COMENTA \"FELIZ NAVIDAD\""),
 "pequeno":  ("2026-12-25", "nacimiento-anim/img/7.png@0.75", "FELIZ NAVIDAD", "Dios vino *pequeño* para que nadie tuviera miedo de acercarse.", "Inspirado en Lucas 2:11", "COMPÁRTELO CON TU FAMILIA"),
 "descanso": ("2026-12-26", "panes-anim/img/31.png", "SI HOY ESTÁS CANSADO", "Jesús también *se apartaba a orar*. Descansar en Dios no es perder el tiempo.", "Inspirado en Lucas 5:16", "ESCRIBE \"AMÉN\" SI NECESITAS DESCANSO"),
 "nosolto":  ("2026-12-27", "agua-anim/img/25.png", "PARA QUIEN SE EQUIVOCÓ ESTE AÑO", "Te hundiste, pero *Él no te soltó*.", "Inspirado en Mateo 14:31", "ESCRIBE \"AMÉN\" SI ESTO ES PARA TI"),
 "terminado":("2026-12-28", "lazaro-anim/img/23.png", "SI ALGO EN TU VIDA PARECE TERMINADO", "Lo que parecía perdido, *Él lo puede levantar*.", "Inspirado en Juan 11:43", "ESCRIBE \"AMÉN\" SI LO CREES"),
}
CARRUSEL = {}

def cover(im, W, H, yf=0.30):
    w, h = im.size; s = max(W / w, H / h); im = im.resize((int(w * s + .5), int(h * s + .5)), Image.LANCZOS)
    x = (im.width - W) // 2; y = int((im.height - H) * yf)
    return im.crop((x, y, x + W, y + H))

def wrap(d, words, font, mw):
    lines, cur = [], []
    for w in words:
        t = " ".join(x for x, _ in cur + [(w[0], 0)])
        if cur and d.textlength(t, font=font) > mw: lines.append(cur); cur = []
        cur.append(w)
    if cur: lines.append(cur)
    return lines

def render(src, hook, phrase, ref, cta, W, H, path, num=False):
    src, _, yf = src.partition("@")
    im = cover(Image.open(os.path.join(ROOT, src)).convert("RGB"), W, H, float(yf or 0.30))
    # degradado oscuro abajo y arriba
    g = Image.new("L", (1, H))
    for y in range(H):
        b = max(0, (y - H * 0.42) / (H * 0.58)); t = max(0, (H * 0.16 - y) / (H * 0.16))
        g.putpixel((0, y), int(235 * min(1, b ** 1.1 + t * 0.7)))
    dark = Image.new("RGB", (W, H), (12, 8, 20)); im = Image.composite(dark, im, g.resize((W, H)))
    d = ImageDraw.Draw(im)
    # gancho arriba
    if hook and not num:
        px = 46
        while ImageFont.truetype(BLACK, px).getlength(hook) > W - 140: px -= 2
        f = ImageFont.truetype(BLACK, px); tw = f.getlength(hook); y0 = int(H * 0.05)
        d.rounded_rectangle((W/2 - tw/2 - 34, y0, W/2 + tw/2 + 34, y0 + px + 40), 40, fill=RED)
        d.text((W/2, y0 + (px + 40)/2), hook, font=f, fill="white", anchor="mm")
    if num:
        f = ImageFont.truetype(SERIF_R, 130); y0 = int(H * 0.05)
        cx = 150
        d.ellipse((cx - 85, y0, cx + 85, y0 + 170), fill=GOLD)
        d.text((cx, y0 + 82), hook, font=f, fill=(40, 20, 10), anchor="mm")
    # frase
    words, on = [], False
    for tok in phrase.split():
        start = on or tok.lstrip('"').startswith("*")
        if tok.count("*") % 2: on = not on
        words.append((tok.replace("*", ""), start))
    px = 92 if W * 16 == H * 9 else 84
    while True:
        f = ImageFont.truetype(SERIF, px); lines = wrap(d, words, f, W - 150)
        if len(lines) <= 4 or px < 50: break
        px -= 4
    lh = px * 1.22; bottom = H - (230 if cta else 150); y = bottom - lh * len(lines) - 70
    for ln in lines:
        tw = d.textlength(" ".join(w for w, _ in ln), font=f); x = W/2 - tw/2
        for w, hi in ln:
            d.text((x + 3, y + 4), w, font=f, fill=(0, 0, 0))
            d.text((x, y), w, font=f, fill=GOLD if hi else "white"); x += d.textlength(w + " ", font=f)
        y += lh
    fr = ImageFont.truetype(SERIF_R, 34)
    if ref: d.text((W/2, y + 22), "— " + ref + " —", font=fr, fill=GOLD, anchor="mm")
    if cta:
        cp = 40
        while ImageFont.truetype(BLACK, cp).getlength(cta) > W - 160: cp -= 2
        fc = ImageFont.truetype(BLACK, cp); tw = fc.getlength(cta); yb = H - 175
        d.rounded_rectangle((W/2 - tw/2 - 30, yb, W/2 + tw/2 + 30, yb + cp + 36), 14, fill=GOLD)
        d.text((W/2, yb + (cp + 36)/2), cta, font=fc, fill=(30, 15, 5), anchor="mm")
    fm = ImageFont.truetype(SERIF_R, 32); d.text((W/2, H - 60), "Fe Animada", font=fm, fill=(255, 255, 255), anchor="mm")
    im.save(path, quality=92)

for n, (_, src, hook, ph, ref, cta) in FRASES.items():
    for tag, (W, H) in {"fb_ig": (1080, 1350), "tiktok": (1080, 1920)}.items():
        render(src, hook, ph, ref, cta, W, H, os.path.join(OUT, f"frase_{n}_{tag}.jpg"))
for n, slides in CARRUSEL.items():
    for i, (src, hook, ph, ref, cta) in enumerate(slides, 1):
        for tag, (W, H) in {"fb_ig": (1080, 1350), "tiktok": (1080, 1920)}.items():
            render(src, hook, ph, ref, cta, W, H, os.path.join(OUT, f"carrusel_{n}_{i}_{tag}.jpg"), num=hook.isdigit())
print("ok")
