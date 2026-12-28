# Video genérico de Fe Animada: lee <historia>-anim/cfg.json (total, cta, q_at, q_end, franja).
# Uso: PY ../_motor/fa_video.py <carpeta> [inicio fin]
import os, sys, json, math, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.abspath(sys.argv[1])
sys.argv = sys.argv[:1] + sys.argv[2:]
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, HERE)
import motion
from motion import render, W, H, FONT_B, ease
from plan import S

CFG = json.load(open(os.path.join(HERE, "cfg.json")))
TOTAL = CFG["total"]
CTA_AT = CFG["cta"]
V = lambda n: os.path.join(HERE, "vid", f"{n}.mp4")
M = lambda f: os.path.join(HERE, "..", "manto-anim", "vid", f)

raw = json.load(open(os.path.join(HERE, "voice", "words_scribe.json")))["words"]
Q = '"\u201c\u201d'
words = [{"w": "".join(c for c in x["text"] if c not in Q), "s": x["start"], "e": x["end"]} for x in raw if x["type"] == "word"]
words = [w for w in words if not any(a - 0.05 <= w["s"] < b for a, b, _ in CFG.get("ganchos", []))]   # el gancho grande tapa solo sus propias palabras

import motion as _mo   # mientras se ve un gancho grande no hay subtítulo debajo (el anterior no se queda encimado)
_dk = _mo.draw_karaoke
_mo.draw_karaoke = lambda fr, ph, t, **k: fr if any(x <= t < y for x, y, _ in CFG.get("ganchos", [])) else _dk(fr, ph, t, **k)

T = json.load(open(os.path.join(HERE, "times.json")))   # [(id, inicio)...,("end", fin)]
T[-1][1] = TOTAL


def dur(p):
    return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))


SH = []
for (i, a), (_, b) in zip(T, T[1:]):
    img = [s for s in S if s[0] == i][0][2]
    src = os.path.join(HERE, img[1]) if isinstance(img, tuple) else V(i)
    if not os.path.exists(src):   # plano sin clip: la imagen fija con cámara que se acerca (desde "La vida de Jesús")
        n = len(SH) % 2
        SH.append((a, b, {"img": os.path.join(HERE, "img", f"{i}.png"), "ease": False, "dust": 0.7,
                          "cam": [(1.03, 0.5, 0.5), (1.16, 0.5 + (0.02 if n else -0.02), 0.47)]}))
        continue
    need = b - a + (CFG["suave"] + .06 if CFG.get("suave") else 0.3)
    sp = max(0.7, min(1.6, dur(src) / need)) if dur(src) < need else 1.0
    if i == S[-1][0] and not CFG.get("suave"):
        sp = 0.8
    SH.append((a, b, {"video": src, "speed": sp, "zoom": 1.06}))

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
    col = (90, 90, 96, 255) if subscribed else ((24, 119, 242, 255) if CFG.get("btn") else (225, 30, 40, 255))
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), 75, fill=col)
    # ícono: campana (sin suscribir: triángulo de play)
    cx, cy = 20 + 95, 20 + h // 2
    if subscribed:
        d.line([(cx - 26, cy + 2), (cx - 6, cy + 24), (cx + 30, cy - 22)], fill=(255, 255, 255, 255), width=12, joint="curve")
    elif CFG.get("btn"):   # Facebook: signo +
        d.line([(cx - 30, cy), (cx + 30, cy)], fill=(255, 255, 255, 255), width=14); d.line([(cx, cy - 30), (cx, cy + 30)], fill=(255, 255, 255, 255), width=14)
    else:
        d.rounded_rectangle((cx - 42, cy - 30, cx + 42, cy + 30), 16, fill=(255, 255, 255, 255))
        d.polygon([(cx - 12, cy - 16), (cx - 12, cy + 16), (cx + 16, cy)], fill=col)
    txt = CFG.get("btn", ["SUSCRÍBETE", "SUSCRITO"])[int(subscribed)]   # Facebook: ["SÍGUEME", "SIGUIENDO"]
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
    d.text((190, 20 + h // 2 - 33), CFG.get("bub", "COMENTA"), font=F_SM, fill=(30, 30, 36, 255))
    return im


BTN0, BTN1, BUB = button(False), button(True), bubble()

# ---------- franja "QUÉDATE HASTA EL FINAL" (pedido del usuario, 12 dic 2026)
Q_AT, Q_END = CFG["q_at"], CFG["q_end"]
F_Q = ImageFont.truetype(FONT_B, 60)


def qbanner(t=None):
    t = t or CFG.get("franja", "QUÉDATE HASTA EL FINAL")
    f = ImageFont.truetype(FONT_B, 64)
    w = 940
    tmp = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    if tmp.textlength(t, font=f) <= w - 80:
        lines = [t]
    else:  # dos renglones equilibrados
        ws = t.split(); best = None
        for k in range(1, len(ws)):
            a1, b1 = " ".join(ws[:k]), " ".join(ws[k:])
            m = max(tmp.textlength(a1, font=f), tmp.textlength(b1, font=f))
            if best is None or m < best[0]:
                best = (m, [a1, b1])
        lines = best[1]
    while max(tmp.textlength(x, font=f) for x in lines) > w - 80:
        f = ImageFont.truetype(FONT_B, f.size - 2)
    lh = int(f.size * 1.18)
    h = lh * len(lines) + 56
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((24, 30, 24 + w, 30 + h), 26, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), 26, fill=(225, 30, 40, 255), outline=(255, 205, 40, 255), width=7)
    y = 20 + 28
    for x in lines:
        tw = d.textlength(x, font=f)
        d.text((20 + (w - tw) / 2, y - f.size * 0.08), x, font=f, fill=(255, 255, 255, 255))
        y += lh
    return im


QB = qbanner()
INTR = [(a, b, qbanner(x)) for a, b, x in CFG.get("intrigas", [])]   # preguntas de intriga durante la historia (pedido del usuario, 24 dic 2026)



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


def cartel(txt, _c={}):
    """cartel grande "1 EL PAN" (cfg "carteles": [[inicio, fin, texto]])"""
    if txt not in _c:
        n, r = txt.split(" ", 1); f = ImageFont.truetype(FONT_B, 92)
        w, h = int(f.getlength(r)) + 270, 170
        im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
        d.rounded_rectangle((20, 20, 20 + w, 20 + h), 85, fill=(24, 16, 10, 225), outline=(255, 205, 40, 255), width=7)
        d.ellipse((36, 36, 174, 174), fill=(255, 205, 40, 255))
        d.text((105 - f.getlength(n) / 2, 45), n, font=f, fill=(24, 16, 10, 255))
        d.text((208, 45), r, font=f, fill=(255, 255, 255, 255)); _c[txt] = im
    return _c[txt]


def gancho(txt, _c={}):
    """texto grande de los primeros segundos (cfg "gancho": [inicio, fin, "LINEA1|LINEA2"]); la última línea va en amarillo"""
    if txt not in _c:
        L = txt.split("|"); sz = 118
        while max(ImageFont.truetype(FONT_B, sz).getlength(x) for x in L) > 960: sz -= 2
        f = ImageFont.truetype(FONT_B, sz); lh = int(sz * 1.16)
        im = Image.new("RGBA", (1060, lh * len(L) + 60), (0, 0, 0, 0)); sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
        for d, dy, k in ((ImageDraw.Draw(sh), 10, 0), (None, 0, 1)):
            if k: im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(9))); d = ImageDraw.Draw(im)
            for n, x in enumerate(L):
                d.text(((1060 - f.getlength(x)) / 2, 20 + dy + n * lh), x, font=f, fill=((255, 205, 40, 255) if n == len(L) - 1 else (255, 255, 255, 255)) if k else (0, 0, 0, 200), stroke_width=12, stroke_fill=(24, 16, 10, 255))
        _c[txt] = im
    return _c[txt]


def overlay(frame, t):
    for a, b, txt in CFG.get("ganchos", []):
        if a <= t < b:   # desde el primer cuadro ya se ve; golpe de tamaño y salida rápida
            place_scaled(frame, gancho(txt), W / 2, CFG.get("ganchos_y", {}).get(txt, 400), (1 + 0.16 * max(0, 1 - (t - a) / 0.22)) * min(1, (b - t) / 0.18))
    for a, b, txt in CFG.get("carteles", []):
        if a <= t < b:
            place_scaled(frame, cartel(txt), W / 2, 1480, pop((t - a) / 0.3))
    for a, b, im in INTR:
        if a <= t < b:
            place_scaled(frame, im, W / 2, 1500, pop((t - a) / 0.35) * min(1, (b - t) / 0.25))
    bm = CFG.get("boton_medio")   # llamado a mitad del video: [inicio, "youtube"|"facebook"], dibujado por boton.py de la carpeta
    if bm and 0 <= t - bm[0] < 4.6:
        import boton
        frame.alpha_composite(boton.capa(t - bm[0], bm[1]))
    q = t - Q_AT
    if -0.05 < q < Q_END - Q_AT:
        s = pop(q / 0.4)
        if q > Q_END - Q_AT - 0.35:
            s *= max(0.0, (Q_END - Q_AT - q) / 0.35)
        place_scaled(frame, QB, W / 2, 1500, s * (1 + 0.025 * math.sin(q * 6)))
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


def SUBY(t):   # mientras el botón de mitad del video está arriba, el subtítulo baja
    bm = CFG.get("boton_medio")
    return 1390 if bm and bm[0] - 0.3 <= t <= bm[0] + 5.4 else 250


if __name__ == "__main__":
    out = os.path.join(HERE, "out", "master.mp4")
    os.makedirs(os.path.dirname(out), exist_ok=True)
    audio = os.path.join(HERE, "sound", "mix.wav")
    TR = os.environ.get('TRAMO', 'tramo')   # nombre del tramo (permite varios a la vez)
    if CFG.get("suave"):   # sin pausas ni cortes: todos los tramos usan la misma línea de tiempo
        a, b = (float(sys.argv[1]), float(sys.argv[2])) if len(sys.argv) == 3 else (0.0, TOTAL)
        print(render(SH, words, None, os.path.join(HERE, TR + ".mp4"), TOTAL, xfade=CFG["suave"], sub_y=SUBY, overlay=overlay, crf=17, suave=True, t0=a, t1=b, preset="veryfast"))
    elif len(sys.argv) == 3:   # tramo de prueba
        a, b = float(sys.argv[1]), float(sys.argv[2])
        sh = [(max(0, x - a), y - a, dict(d)) for x, y, d in SH if y > a and x < b]
        ws = [{"w": w["w"], "s": w["s"] - a, "e": w["e"] - a} for w in words if a <= w["s"] < b]
        CTA_AT -= a
        Q_AT -= a; Q_END -= a
        CFG["carteles"] = [[x - a, y - a, z] for x, y, z in CFG.get("carteles", [])]
        INTR = [(x - a, y - a, im) for x, y, im in INTR]
        CFG["ganchos"] = [[x - a, y - a, z] for x, y, z in CFG.get("ganchos", [])]
        os.system(f"ffmpeg -v error -y -ss {a} -t {b - a} -i {audio} {os.path.join(HERE, TR + '.wav')}")
        print(render(sh, ws, os.path.join(HERE, TR + ".wav"), os.path.join(HERE, TR + ".mp4"), b - a, overlay=overlay))
    else:
        print(render(SH, words, audio, out, TOTAL, overlay=overlay, crf=21))
