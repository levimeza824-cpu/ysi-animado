"""Miniaturas: vertical 1080x1920 (portada de Instagram/TikTok/Facebook) y horizontal 1280x720 (YouTube).
Uso: python make_miniaturas.py [nombre ...]"""
import os, sys, subprocess, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
BLACK = os.path.join(ROOT, "ESPANOL", "centavo-short", "fonts", "ArchivoBlack-Regular.ttf")
OUT = os.path.join(HERE, "salida"); os.makedirs(OUT, exist_ok=True)
F = lambda px: ImageFont.truetype(BLACK, px)
LINE = (39, 25, 37, 255); WHITE = (255, 255, 255, 255); YEL = (255, 214, 64, 255); RED = (230, 40, 50, 255); GRN = (60, 200, 110, 255)

# nombre: (segundo del cuadro de fondo, línea 1, línea 2 (amarilla), llamado a la acción, color del botón)
M = {
    "centavo":   (45.0, "¿$1 MILLÓN O", "1 CENTAVO?", "¿CUÁL ELIGES TÚ?", RED),
    "tarjeta":   (43.0, "¿SOLO PAGAS", "EL MÍNIMO?", "MIRA CUÁNTO PIERDES", RED),
    "app":       (41.5, "PEDÍ $3.000…", "DEBO $34.000", "NO PIDAS SIN VER ESTO", RED),
    "cafe":      (0.8,  "TU CAFÉ", "= UNA CASA", "HAZ LA CUENTA AQUÍ", RED),
    "millon":    (0.8,  "$1 MILLÓN EN", "EL BANCO", "¿CUÁNTO TE PAGA AL DÍA?", GRN),
    "celular":   (44.0, "$400 A LA SEMANA", "= 2 CELULARES", "NO FIRMES SIN VER ESTO", RED),
    "inflacion": (0.8,  "TU DINERO", "SE ENCOGE", "¿CUÁNTO PIERDES?", RED),
    "empezar":   (44.5, "MISMO AHORRO", "+$4 MILLONES", "¿QUIÉN ERES TÚ?", GRN),
    "loteria":   (0.8,  "¿CUÁNDO GANAS", "LA LOTERÍA?", "LA RESPUESTA TE VA A DOLER", RED),
    "aguinaldo": (0.8,  "TU AGUINALDO", "= $700.000", "¿EN QUÉ LO GASTAS?", GRN),
    "hora": (18.2, "TU HORA NO VALE", "$57", "¿CUÁNTO VALE LA TUYA?", RED),
    "suscripciones": (2.0, "5 SUSCRIPCIONES", "= $120.000", "REVISA TU CUENTA HOY", RED),
    "regla72": (0.8, "¿CUÁNDO SE DUPLICA", "TU DINERO?", "SOLO DIVIDE ENTRE 72", GRN),
    "auto": (0.8, "AUTO A CRÉDITO", "+$128.000", "NO FIRMES SIN VER ESTO", RED),
    "banco": (0.8, "¿Y SI TODOS VAN", "AL BANCO HOY?", "TU DINERO NO ESTÁ AHÍ", RED),
    "cajetilla": (21.6, "1 CAJETILLA AL DÍA", "= $1.600.000", "HAZ LA CUENTA AQUÍ", RED),
    "regla503020": (23.2, "GANAS $12.000", "50 · 30 · 20", "¿CUÁNTO ES PARA TI?", RED),
    "aburridos": (1.6, "EL NEGOCIO MÁS ABURRIDO", "= S/ 6.750 AL MES", "¿LO PONDRÍAS?", RED),
    "matusita": (1.6, "¿UNA NOCHE EN LA", "CASA MATUSITA?", "¿TÚ ENTRARÍAS?", (110, 60, 190, 255)),
    "chilca": (37.6, "SI VES UNA LUZ QUE", "NO PARPADEA… NO MIRES", "¿TE ATREVERÍAS?", (110, 60, 190, 255)),
    "tunche": (14.2, "SI OYES ESTE SILBIDO", "NO CONTESTES", "¿QUÉ ES EL TUNCHE?", (110, 60, 190, 255)),
    "invito": (1.6, "SIEMPRE DICES", "\"INVITO YO\"", "¿CUÁNTO TE CUESTA?", RED),
    "invito_b": (1.6, "1 CENA AL MES", "= S/ 2.880 AL AÑO", "¿TÚ INVITAS?", RED),
    "billetera": (1.6, "TU AMIGO SIEMPRE", "OLVIDA LA BILLETERA", "¿CUÁNTO TE CUESTA?", RED),
    "billetera_b": (1.6, "S/ 25 DOS VECES AL MES", "= CASI S/ 8.000", "¿TIENES UN AMIGO ASÍ?", RED),
    "dosxuno": (1.6, "EL 2X1", "ES UNA TRAMPA", "¿POR QUÉ?", RED),
    "dosxuno_b": (1.6, "S/ 50 EN 2X1", "= S/ 1.200 AL AÑO", "¿CAÍSTE ALGUNA VEZ?", RED),
    "delivery": (1.6, "DELIVERY TODOS LOS DÍAS", "= S/ 4.680 AL AÑO", "¿ERES EL VECINO A O B?", RED),
    "delivery_b": (1.6, "APP VS. TÁPER", "+S/ 23.000", "¿EN CUÁNTOS AÑOS?", RED),
    "tarjetacaja": (1.6, "LA TARJETA DE LA CAJA", "−10 % HOY…", "¿Y DESPUÉS?", RED),
    "tarjetacaja_b": (1.6, "AHORRAS S/ 20", "DEBES S/ 200 MÁS", "¿TE LA SACASTE?", RED),
    "vecino": (1.6, "TU VECINO APARENTA", "AUTO NUEVO", "¿QUIÉN ES MÁS RICO?", RED),
    "vecino_b": (1.6, "AUTO NUEVO VS. AHORRO", "= S/ 140.000", "¿A O B?", RED),
    "horasextra": (1.6, "HORAS EXTRA", "VS. APRENDER", "¿QUIÉN GANA MÁS?", RED),
    "horasextra_b": (1.6, "+S/ 500 AL MES", "O +S/ 18.000", "¿QUÉ ELIGES?", RED),
    "colchon": (1.6, "S/ 10.000 EN EL COLCHÓN", "= −S/ 1.400 EN 5 AÑOS", "¿POR QUÉ?", RED),
    "gotagota": (13.0, "S/ 500 DEL GOTA A GOTA", "= +200 % AL AÑO", "¿Y SI NO PAGAS?", RED),
    "vender": (1.6, "LO QUE HACES GRATIS", "= +S/ 800 AL MES", "¿CÓMO?", RED),
    "mbappe": (1.6, "TU SUELDO DEL MES", "= 5 MINUTOS DE MBAPPÉ", "¿CUÁNTO GANA?", RED),
    "quiebra": (1.6, "GANABA S/ 50.000 AL MES", "= TERMINÓ EN QUIEBRA", "¿POR QUÉ?", RED),
    "mil30": (31.1, "S/ 1.000 AL MES", "= S/ 1.490.000", "¿EN CUÁNTOS AÑOS?", RED),
    "unoxciento": (22.6, "MEJORAS 1 % AL DÍA", "= ×37 EN UN AÑO", "¿TE ANIMAS?", RED),
    "reto52": (29.8, "$50 CADA SEMANA", "= $68.900", "¿TE ANIMAS?", RED),
    "reto365": (31.5, "$1, $2, $3…", "= $66.795", "¿TE ANIMAS AL RETO?", RED),
    "cien": (31.0, "$100 AL DÍA", "= $1.000.000", "¿EN CUÁNTOS AÑOS?", RED),
    "deudas2": (40.0, "2 DEUDAS, $3.000", "ELIGE MAL = −$9.000", "¿CUÁL PAGAS PRIMERO?", RED),
    "libertad": (26.0, "NO TRABAJAR NUNCA", "= $6.000.000", "¿CUÁNTO NECESITAS TÚ?", RED),
    "sueldo": (35.0, "TE SUBEN +5 %", "Y ERES MÁS POBRE", "¿CÓMO PUEDE SER?", RED),
    "billetes": (18.0, "$20 DIARIOS", "= 137 AÑOS", "¿Y SI TE PAGAN $1 MILLÓN?", RED),
    "hipoteca": (29.0, "CASA DE $2 MILLONES", "PAGAS $4.954.504", "¿Y SI LA COMPRAS A CRÉDITO?", RED),
    "deuda": (29.5, "DEBÍAS $10.000", "= $105.196", "¿Y SI NO LA PAGAS?", RED),
    "despido": (1.0, "¿Y SI MAÑANA", "TE DESPIDEN?", "¿CUÁNTOS DÍAS AGUANTAS?", RED),
    "renta": (31.3, "30 AÑOS DE RENTA", "= $5.384.154", "¿Y LA CASA? NO ES TUYA", RED),
}
# shorts hiperrealistas: el fondo sale del montaje sin textos
HIPER = {"cajetilla": "cajetilla", "renta": "renta", "gotagota": "gotagota"}
YTOP = {"centavo": 120}  # dónde empieza el recorte de la miniatura de YouTube (por defecto 560)

def frame(name, t):
    name_out = name; name = name[:-2] if name.endswith("_b") else name
    src = os.path.join(ROOT, "HIPERREAL", HIPER[name], "out", "pic.mp4") if name in HIPER else os.path.join(ROOT, "canal", name, "out", "v1.mp4"); tmp = os.path.join(OUT, f"_{name}.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-ss", str(t), "-i", src, "-frames:v", "1", "-vf", "scale=1080:1920", tmp], check=True)
    im = Image.open(tmp).convert("RGBA"); os.remove(tmp); return im

def fit(lines, maxw, px):
    while max(F(px).getlength(l) for l in lines) > maxw: px -= 4
    return px

def pill(d, cx, cy, s, px, col):
    f = F(px); w = f.getlength(s) + px * 1.4; h = px * 1.9
    d.rounded_rectangle([cx - w / 2 + 8, cy - h / 2 + 10, cx + w / 2 + 8, cy + h / 2 + 10], h / 2, fill=(20, 10, 30, 170))
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], h / 2, fill=col, outline=LINE, width=max(5, px // 9))
    d.text((cx, cy + 2), s, font=f, fill=WHITE, anchor="mm")
    return h

def flecha(d, cx, top, s, col=YEL):
    d.polygon([(cx - s * 0.35, top), (cx + s * 0.35, top), (cx + s * 0.35, top + s * 0.5), (cx + s * 0.7, top + s * 0.5),
               (cx, top + s * 1.1), (cx - s * 0.7, top + s * 0.5), (cx - s * 0.35, top + s * 0.5)], fill=col, outline=LINE, width=8)

CANAL_DE = {"matusita": "misterio", "tunche": "misterio", "chilca": "misterio"}   # shorts de otros canales (cambia la etiqueta)
BADGES = {"dinero": ("DINERO EN 1 MINUTO", (40, 170, 90, 235)), "misterio": ("LEYENDAS DE MEDIANOCHE", (110, 60, 190, 235))}
_cur = ["dinero"]

def badge(d, x, y, px):
    txt, col = BADGES[_cur[0]]
    px = int(px * min(1, 18 / len(txt)))           # nombres largos: misma anchura que "DINERO EN 1 MINUTO"
    d.rounded_rectangle([x, y, x + F(px).getlength(txt) + px * 1.2, y + px * 1.8], px * 0.5, fill=col, outline=LINE, width=4)
    d.text((x + px * 0.6, y + px * 0.9), txt, font=F(px), fill=WHITE, anchor="lm")

# llamado a la acción propio de cada red (va en una etiqueta abajo)
REDES = {"instagram": ("GUÁRDALO Y COMPÁRTELO", (225, 48, 108, 255)),
         "tiktok":    ("SÍGUEME PARA MÁS", (20, 20, 25, 255)),
         "facebook":  ("COMPÁRTELO CON ALGUIEN", (24, 119, 242, 255)),
         "youtube":   ("SUSCRÍBETE", (230, 30, 35, 255))}

def etiqueta(d, cx, cy, txt, col, px):
    f = F(px); w = f.getlength(txt) + px * 1.2; h = px * 1.8
    d.rounded_rectangle([cx - w / 2, cy - h / 2, cx + w / 2, cy + h / 2], px * 0.45, fill=col, outline=WHITE, width=max(3, px // 10))
    d.text((cx, cy + 1), txt, font=f, fill=WHITE, anchor="mm")

def vertical(name, t, l1, l2, cta, col):
    """Base 9:16. Todo el texto queda dentro de la franja central 3:4 (y 240-1680),
    que es lo que se ve en la cuadrícula del perfil de Instagram/TikTok/Facebook."""
    fr = frame(name, t)
    # bajamos la escena 120 px para dejar sitio al texto sin tapar al personaje
    bg = fr.crop((0, 0, 1080, 1)).resize((1080, 1920)); bg.paste(fr.crop((0, 0, 1080, 1800)), (0, 120))
    bg = ImageEnhance.Color(bg).enhance(1.25)
    g = Image.new("L", (1, 1920)); [g.putpixel((0, y), int(200 * max(0, 1 - y / 1000) ** 1.3)) for y in range(1920)]
    shade = Image.new("RGBA", bg.size, (25, 10, 45, 255)); shade.putalpha(g.resize(bg.size)); bg.alpha_composite(shade)
    d = ImageDraw.Draw(bg)
    px = fit([l1, l2], 980, 150)
    while F(int(px * 1.12)).getlength(l2) > 980: px -= 4
    y0 = 400
    d.text((540, y0), l1, font=F(px), fill=WHITE, stroke_width=px // 9, stroke_fill=LINE, anchor="mm")
    d.text((540, y0 + px * 1.18), l2, font=F(int(px * 1.12)), fill=YEL, stroke_width=px // 8, stroke_fill=LINE, anchor="mm")
    y = y0 + px * 1.18 + px * 0.95
    pill(d, 540, y + 60, cta, fit([cta], 820, 62), col)
    flecha(d, 540, y + 150, 110)
    base = bg
    for red, (txt, rc) in REDES.items():
        if red == "youtube": continue
        im = base.copy(); dd = ImageDraw.Draw(im)
        badge(dd, 60, 1440, 36)
        etiqueta(dd, 540, 1580, txt, rc, 46)
        im.convert("RGB").save(os.path.join(OUT, f"{name}_{red}.jpg"), quality=92)
        if red == "instagram":  # nombre usado por las portadas ya programadas
            im.convert("RGB").save(os.path.join(OUT, f"{name}_vertical.jpg"), quality=92)
    return base

def horizontal(name, vert, l1, l2, cta, col):
    W, H = 1280, 720
    bg = Image.new("RGBA", (W, H), (59, 42, 128, 255)); d = ImageDraw.Draw(bg)
    for k in range(24):
        a0, a1 = 2 * math.pi * k / 24, 2 * math.pi * (k + 0.5) / 24
        d.polygon([(900, 380), (900 + 3000 * math.cos(a0), 380 + 3000 * math.sin(a0)), (900 + 3000 * math.cos(a1), 380 + 3000 * math.sin(a1))], fill=(95, 60, 190, 255))
    # el cuadro del video, recortado a la zona del personaje, a la derecha
    y0 = YTOP.get(name, 560); crop = frame(name, M[name][0]).crop((0, y0, 1080, y0 + 1140)).resize((640, 676))
    m = Image.new("L", crop.size, 0); ImageDraw.Draw(m).rounded_rectangle([0, 0, crop.width - 1, crop.height - 1], 36, fill=255)
    sh = Image.new("RGBA", (crop.width + 40, crop.height + 40), (0, 0, 0, 0)); ImageDraw.Draw(sh).rounded_rectangle([20, 20, crop.width + 20, crop.height + 20], 36, fill=(10, 5, 20, 160))
    bg.alpha_composite(sh.filter(ImageFilter.GaussianBlur(12)), (W - crop.width - 30, 12)); bg.paste(crop, (W - crop.width - 20, 22), m)
    d = ImageDraw.Draw(bg)
    px = fit([l1, l2], 560, 96)
    while F(int(px * 1.1)).getlength(l2) > 560: px -= 4
    d.text((310, 190), l1, font=F(px), fill=WHITE, stroke_width=px // 9, stroke_fill=LINE, anchor="mm")
    d.text((310, 190 + px * 1.2), l2, font=F(int(px * 1.1)), fill=YEL, stroke_width=px // 8, stroke_fill=LINE, anchor="mm")
    pill(d, 310, 520, cta, fit([cta], 520, 40), col)
    badge(d, 30, 640, 26)
    etiqueta(d, 500, 657, *REDES['youtube'], 26)
    bg.convert("RGB").save(os.path.join(OUT, f"{name}_youtube.jpg"), quality=90)

SHIFT = {n: 60 for n in M}  # todas: personaje arriba del botón
SYT = {"tarjeta": 2.0, "app": 30.0, "hipoteca": 2.0, "sueldo": 14.0, "libertad": 18.0, "deudas2": 34.0}  # cuadro propio para la portada de Shorts
_OLD_SHIFT = {"cien": 60, "reto365": 60, "regla503020": 60, "reto52": 60, "unoxciento": 60, "mil30": 60}  # cuánto se baja la escena en la portada de YouTube Shorts (por defecto 420 px)

def short_yt(name, t, l1, l2, cta, col):
    """Portada vertical para YouTube Shorts: texto arriba, personaje completo al centro, sin tapar la cara."""
    fr = frame(name, t); sh = SHIFT.get(name, 420)
    bg = fr.crop((0, 0, 1080, 1)).resize((1080, 1920)); bg.paste(fr.crop((0, 0, 1080, 1920 - sh)), (0, sh))
    bg = ImageEnhance.Color(bg).enhance(1.25)
    g = Image.new("L", (1, 1920)); [g.putpixel((0, y), int(215 * max(0, 1 - y / 640) ** 1.2)) for y in range(1920)]
    shade = Image.new("RGBA", bg.size, (25, 10, 45, 255)); shade.putalpha(g.resize(bg.size)); bg.alpha_composite(shade)
    d = ImageDraw.Draw(bg)
    px = fit([l1, l2], 980, 140)
    while F(int(px * 1.12)).getlength(l2) > 980: px -= 4
    y0 = 200
    d.text((540, y0), l1, font=F(px), fill=WHITE, stroke_width=px // 9, stroke_fill=LINE, anchor="mm")
    d.text((540, y0 + px * 1.18), l2, font=F(int(px * 1.12)), fill=YEL, stroke_width=px // 8, stroke_fill=LINE, anchor="mm")
    pill(d, 540, 1560, cta, fit([cta], 860, 64), col)
    badge(d, 60, 1700, 36)
    etiqueta(d, 820, 1733, "SUSCRÍBETE", (230, 30, 35, 255), 40)
    bg.convert("RGB").save(os.path.join(OUT, f"{name}_short_youtube.jpg"), quality=92)

names = sys.argv[1:] or list(M)
for n in names:
    _cur[0] = CANAL_DE.get(n, "dinero")
    t, l1, l2, cta, col = M[n]
    v = vertical(n, t, l1, l2, cta, col); horizontal(n, v, l1, l2, cta, col); short_yt(n, SYT.get(n, t), l1, l2, cta, col); print("listo:", n)
