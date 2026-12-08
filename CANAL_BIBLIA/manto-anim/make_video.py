# "La mujer que tocó el manto" — versión 2D animada (clips Seedance + karaoke + llamado a la acción).
# Uso: PY make_video.py [inicio fin]  -> La_mujer_que_toco_el_manto.mp4 (o un tramo de prueba)
import os, sys, json, math
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_motor"))
import motion
from motion import render, W, H, FONT_B, ease

V = lambda n: os.path.join(HERE, "vid", f"{n}.mp4")
D = lambda n: os.path.join(HERE, "..", "motion_demo", "vid", f"{n}.mp4")
TOTAL = 138.4
CTA_AT = 133.0

# palabras: voz original (hasta el adelanto) + llamado a la acción
raw = json.load(open(os.path.join(HERE, "..", "..", "HIPERREAL", "manto", "voice", "words_scribe.json")))["words"]
words = [{"w": x["text"].replace('"', "").replace("“", "").replace("”", ""), "s": x["start"], "e": x["end"]}
         for x in raw if x["type"] == "word" and not x["text"].startswith("[") and x["start"] < 132.9]
words += [{"w": x["text"], "s": x["start"] + CTA_AT, "e": x["end"] + CTA_AT}
          for x in json.load(open(os.path.join(HERE, "voice", "cta_words.json")))]

# (inicio, fin, clip, velocidad)
PLAN = [
    (0.00, 3.36, D(1), 1.4), (3.36, 6.40, D(2), 1.0), (6.40, 10.24, D(3), 1.0), (10.24, 14.24, D(4), 1.8),
    (14.24, 17.52, V(5), 1.0), (17.52, 20.60, V(6), 1.0), (20.60, 23.16, V(7), 1.0), (23.16, 25.28, V(8), 1.0),
    (25.28, 28.48, V(9), 1.0), (28.48, 32.88, V(10), 1.0), (32.88, 36.40, V(11), 1.0), (36.40, 41.92, V(12), 1.0),
    (41.92, 45.04, V(13), 1.0), (45.04, 47.60, V(14), 1.0), (47.60, 55.44, V(15), 1.0), (55.44, 59.76, V(16), 1.0),
    (59.76, 62.80, V(17), 1.0), (62.80, 65.88, V(18), 1.0), (65.88, 69.96, V(19), 1.0), (69.96, 75.84, V(20), 1.0),
    (75.84, 81.52, V(21), 1.0), (81.52, 87.20, V(22), 1.0), (87.20, 91.92, V(23), 1.0), (91.92, 96.40, V(24), 1.0),
    (96.40, 103.28, V(25), 1.0), (103.28, 109.76, V(26), 1.0), (109.76, 115.76, V(27), 1.0), (115.76, 119.92, V(28), 1.0),
    (119.92, 126.24, V(29), 1.0), (126.24, 128.16, V(30), 1.0), (128.16, 132.40, V(31), 1.0), (132.40, TOTAL, V(32), 0.8),
]
SH = [(a, b, {"video": src, "speed": sp, "zoom": 1.06}) for a, b, src, sp in PLAN]

# ---------- llamado a la acción: botón SUSCRÍBETE (se toca y queda SUSCRITO) + globo COMENTA
F_BTN = ImageFont.truetype(FONT_B, 66)
F_SM = ImageFont.truetype(FONT_B, 54)


def pop(x):  # 0→1 con rebote
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2


def button(subscribed):
    w, h = 700, 150
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((24, 30, 24 + w, 30 + h), 75, fill=(0, 0, 0, 140))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    col = (90, 90, 96, 255) if subscribed else (225, 30, 40, 255)
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), 75, fill=col)
    # ícono: campana (sin suscribir: triángulo de play)
    cx, cy = 20 + 95, 20 + h // 2
    if subscribed:
        d.line([(cx - 26, cy + 2), (cx - 6, cy + 24), (cx + 30, cy - 22)], fill=(255, 255, 255, 255), width=12, joint="curve")
    else:
        d.rounded_rectangle((cx - 42, cy - 30, cx + 42, cy + 30), 16, fill=(255, 255, 255, 255))
        d.polygon([(cx - 12, cy - 16), (cx - 12, cy + 16), (cx + 16, cy)], fill=col)
    txt = "SUSCRITO" if subscribed else "SUSCRÍBETE"
    tw = d.textlength(txt, font=F_BTN)
    d.text((20 + 165 + (w - 185 - tw) / 2, cy - 40), txt, font=F_BTN, fill=(255, 255, 255, 255))
    return im


def bubble():
    w, h = 560, 140
    im = Image.new("RGBA", (w + 40, h + 80), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((24, 30, 24 + w, 30 + h), 40, fill=(0, 0, 0, 140))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), 40, fill=(255, 255, 255, 250))
    d.polygon([(90, 20 + h - 2), (80, 20 + h + 50), (150, 20 + h - 2)], fill=(255, 255, 255, 250))
    # tres puntitos + texto
    for k in range(3):
        d.ellipse((60 + k * 34, 20 + h // 2 - 11, 82 + k * 34, 20 + h // 2 + 11), fill=(225, 30, 40, 255))
    d.text((190, 20 + h // 2 - 33), "COMENTA", font=F_SM, fill=(30, 30, 36, 255))
    return im


BTN0, BTN1, BUB = button(False), button(True), bubble()


def place_scaled(frame, im, cx, cy, s):
    if s <= 0.02:
        return
    w, h = max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))
    frame.alpha_composite(im.resize((w, h), Image.LANCZOS), (int(cx - w / 2), int(cy - h / 2)))


def hand(frame, x, y, press):
    """mano (cursor) simple que toca el botón"""
    d = ImageDraw.Draw(frame)
    r = 38 - 8 * press
    d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=(0, 0, 0, 90))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 235))
    if press > 0.2:
        rr = 60 + 50 * press
        d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(255, 255, 255, int(200 * (1 - press))), width=6)


def overlay(frame, t):
    u = t - CTA_AT
    if u < -0.1 or t > TOTAL:
        return frame
    by, cy2 = 1380, 1590
    s = pop((u + 0.1) / 0.45)
    if u > 4.9:
        s *= max(0.0, 1 - (u - 4.9) / 0.4)
    tap = 1.05
    sub = u > tap
    bump = 1 + (0.08 * math.sin(min(1, (u - tap) / 0.25) * math.pi) if 0 < u - tap < 0.25 else 0)
    place_scaled(frame, BTN1 if sub else BTN0, W / 2, by, s * bump)
    # mano que se acerca y toca
    if 0.35 < u < tap + 0.55:
        k = ease(min(1, (u - 0.35) / (tap - 0.35)))
        hx, hy = W / 2 + 210 + (1 - k) * 260, by + 30 + (1 - k) * 260
        press = max(0.0, min(1, (u - tap + 0.1) / 0.4))
        hand(frame, hx, hy, press)
    sb = pop((u - 0.85) / 0.45)
    if u > 4.9:
        sb *= max(0.0, 1 - (u - 4.9) / 0.4)
    place_scaled(frame, BUB, W / 2, cy2, sb * (1 + 0.03 * math.sin(u * 5)))
    return frame


if __name__ == "__main__":
    out = os.path.join(HERE, "La_mujer_que_toco_el_manto.mp4")
    audio = os.path.join(HERE, "sound", "mix.wav")
    if len(sys.argv) == 3:   # tramo de prueba
        a, b = float(sys.argv[1]), float(sys.argv[2])
        sh = [(max(0, x - a), y - a, dict(d)) for x, y, d in SH if y > a and x < b]
        ws = [{"w": w["w"], "s": w["s"] - a, "e": w["e"] - a} for w in words if a <= w["s"] < b]
        CTA_AT -= a
        os.system(f"ffmpeg -v error -y -ss {a} -t {b - a} -i {audio} {HERE}/tramo.wav")
        print(render(sh, ws, os.path.join(HERE, "tramo.wav"), os.path.join(HERE, "tramo.mp4"), b - a, overlay=overlay))
    else:
        print(render(SH, words, audio, out, TOTAL, overlay=overlay, crf=21))
