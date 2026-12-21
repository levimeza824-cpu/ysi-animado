# Montaje de "Mi billetera renunció": clips + subtítulos karaoke + textos interactivos.
# Uso: PY make_video.py [salida.mp4]
import os, sys, json, re, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "CANAL_BIBLIA", "_motor"))
from motion import render, W, H, FONT_B

TOTAL = 65.52
OUT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(HERE, "Mi_billetera_renuncio.mp4")

# ---------- palabras (con números en cifras para el subtítulo)
raw = json.load(open(os.path.join(HERE, "voice", "words.json")))
NUM = [(["tres", "días,"], "3 días,"), (["veinte", "soles,"], "S/ 20,"), (["cuatro", "veces"], "4 veces"),
       (["cuatro", "mil", "ciento", "sesenta", "soles."], "S/ 4.160."), (["doscientas", "ocho"], "208"),
       (["cinco", "por", "ciento"], "5 %"), (["cien", "soles"], "S/ 100"), (["ciento", "ochenta"], "S/ 180"),
       (["un", "año."], "1 año."), (["diez", "soles"], "S/ 10")]
def norm(w): return w.lower().strip("¡!¿?…\"")
words, i = [], 0
while i < len(raw):
    for seq, rep in NUM:
        if [norm(x["w"]) for x in raw[i:i + len(seq)]] == [norm(s) for s in seq]:
            words.append({"w": rep, "s": raw[i]["s"], "e": raw[i + len(seq) - 1]["e"], "sp": raw[i]["sp"]})
            i += len(seq); break
    else:
        words.append(dict(raw[i])); i += 1

# ---------- planos
T = json.load(open(os.path.join(HERE, "times.json"))); T[-1][1] = TOTAL
def dur(p): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
SH = []
for (n, a), (_, b) in zip(T, T[1:]):
    src = os.path.join(HERE, "vid", f"{n}.mp4")
    need = b - a + 0.3
    d = dur(src)
    sp = max(0.7, d / need) if d < need else 1.0
    SH.append((a, b, {"video": src, "speed": sp, "zoom": 1.05}))

# ---------- utilidades de dibujo
def F(s): return ImageFont.truetype(FONT_B, s)
def shadow_box(w, h, rad, fill, outline=None, ow=0):
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((24, 30, 24 + w, 30 + h), rad, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(im).rounded_rectangle((20, 20, 20 + w, 20 + h), rad, fill=fill, outline=outline, width=ow)
    return im
def card(lines, fill, fg=(255, 255, 255, 255), outline=(255, 205, 40, 255), w=None, pad=34, small=None):
    """lines: [(texto, tamaño)]"""
    tmp = ImageDraw.Draw(Image.new("RGBA", (8, 8)))
    ws = [tmp.textlength(t, font=F(s)) for t, s in lines]
    w = w or int(max(ws) + 2 * pad + 20)
    hs = [int(s * 1.2) for _, s in lines]
    h = sum(hs) + 2 * pad - 10 + (44 if small else 0)
    im = shadow_box(w, h, 30, fill, outline, 7)
    d = ImageDraw.Draw(im); y = 20 + pad - 6
    for (t, s), wl, hl in zip(lines, ws, hs):
        d.text((20 + (w - wl) / 2, y), t, font=F(s), fill=fg); y += hl
    if small:
        f = F(30); wl = d.textlength(small, font=f)
        d.text((20 + (w - wl) / 2, y + 2), small, font=f, fill=(fg[0], fg[1], fg[2], 200))
    return im
def pop(x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2
def place(frame, im, cx, cy, s, alpha=1.0):
    if s <= 0.02: return
    w, h = max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))
    x = im.resize((w, h), Image.LANCZOS)
    if alpha < 1:
        a = x.getchannel("A").point(lambda v: int(v * alpha)); x.putalpha(a)
    frame.alpha_composite(x, (int(cx - w / 2), int(cy - h / 2)))
def show(frame, im, t, a, b, cx, cy, wobble=False):
    if not (a <= t <= b): return
    s = pop((t - a) / 0.35)
    out = min(1.0, (b - t) / 0.2)
    if wobble: s *= 1 + 0.025 * __import__("math").sin((t - a) * 7)
    place(frame, im, cx, cy, s * (0.6 + 0.4 * out), alpha=out)

RED, YEL, DARK = (225, 30, 40, 255), (255, 205, 40, 255), (30, 28, 40, 245)
EJ = "(ejemplo ilustrativo)"
HOOK = card([("¿Y SI TU BILLETERA", 70), ("PUDIERA HABLAR?", 70)], RED)
FRANJA = card([("EL CHANCHITO HABLA AL FINAL", 54)], RED, w=980)
GUESS = card([("¿CUÁNTO GASTA AL AÑO?", 64), ("COMENTA TU NÚMERO", 50)], DARK, fg=(255, 255, 255, 255))
STK = [
    (16.0, 19.4, card([("S/ 20 × 4 POR SEMANA", 66)], (255, 255, 255, 250), fg=(30, 28, 40, 255), outline=RED, small=EJ)),
    (23.9, 26.75, card([("S/ 4.160", 120), ("AL AÑO", 60)], RED, small=EJ)),
    (29.6, 31.6, card([("208 HAMBURGUESAS", 70)], YEL, fg=(30, 28, 40, 255), outline=RED)),
    (40.4, 43.5, card([("S/ 100 → S/ 180", 86), ("EN 1 AÑO · 5 % AL MES", 46)], (255, 255, 255, 250), fg=(30, 28, 40, 255), outline=RED, small=EJ)),
    (53.0, 56.1, card([("1° EL CHANCHITO", 72), ("DESPUÉS, GASTAS", 50)], (40, 170, 90, 255))),
]
FINAL = card([("¿TU BILLETERA YA RENUNCIÓ?", 60), ("A) RENUNCIÓ    B) AGUANTA", 56), ("COMENTA A o B", 46)], DARK, fg=(255, 255, 255, 255), outline=YEL, w=1000)
# nombre de quien habla
COL = {"BILLETERA": (150, 90, 50, 255), "TONO": (70, 110, 200, 255), "TARJETA": (210, 160, 20, 255), "CHANCHITO": (235, 110, 150, 255)}
NAME = {"BILLETERA": "BILLETERA", "TONO": "TOÑO", "TARJETA": "TARJETA", "CHANCHITO": "CHANCHITO"}
PILL = {k: card([(NAME[k], 50)], c, outline=(255, 255, 255, 255), pad=20) for k, c in COL.items()}
SEG = []  # (inicio, fin, hablante)
for w in words:
    if SEG and SEG[-1][2] == w["sp"] and w["s"] - SEG[-1][1] < 0.6:
        SEG[-1][1] = w["e"]
    else:
        SEG.append([w["s"], w["e"], w["sp"]])

def countdown(frame, t):
    # 3-2-1 en círculo durante la adivinanza
    for k, (a, b) in enumerate([(21.8, 22.5), (22.5, 23.2), (23.2, 23.85)]):
        if a <= t < b:
            n = 3 - k; s = pop((t - a) / 0.25)
            c = Image.new("RGBA", (300, 300), (0, 0, 0, 0)); d = ImageDraw.Draw(c)
            d.ellipse((20, 20, 280, 280), fill=YEL, outline=(255, 255, 255, 255), width=10)
            f = F(170); tw = d.textlength(str(n), font=f)
            d.text((150 - tw / 2, 50), str(n), font=f, fill=(30, 28, 40, 255))
            place(frame, c, W / 2, 1180, s)

def overlay(fr, t):
    fr = fr.convert("RGBA")
    show(fr, HOOK, t, 0.0, 3.7, W / 2, 1420)
    show(fr, FRANJA, t, 11.22, 14.85, W / 2, 1500)
    show(fr, GUESS, t, 19.66, 23.85, W / 2, 1450, wobble=True)
    countdown(fr, t)
    for a, b, im in STK:
        show(fr, im, t, a, b, W / 2, 1430)
    show(fr, FINAL, t, 61.4, TOTAL + 1, W / 2, 1430, wobble=True)
    for a, b, sp in SEG:
        if sp in PILL and a - 0.05 <= t <= b + 0.3:
            place(fr, PILL[sp], W / 2, 160, pop((t - a + 0.05) / 0.25))
    return fr

if __name__ == "__main__":
    a = float(sys.argv[2]) if len(sys.argv) > 2 else None
    if a is not None:  # cuadro de prueba
        from motion import render_shot
        j = max(k for k, (s, e, _) in enumerate(SH) if s <= a)
        fr = render_shot(SH[j][2], a - SH[j][0], SH[j][1] - SH[j][0])
        overlay(fr, a).convert("RGB").save(OUT); sys.exit()
    render(SH, words, os.path.join(HERE, "sound", "mix.wav"), OUT, TOTAL, overlay=overlay)
    print("DONE", OUT)
