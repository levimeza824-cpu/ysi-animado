# "José, parte 2" HORIZONTAL 1920x1080: clips + fotos con cámara, subtítulos karaoke abajo y tarjetas de interacción.
# Uso: HORIZ=1 PY make_video.py <inicio> <fin> <salida.mp4>   (tramo sin audio; luego se unen y se pone mix.wav)
import os, sys, json, math, subprocess
os.environ["HORIZ"] = "1"
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "_motor")); sys.path.insert(0, HERE)
from PIL import Image, ImageDraw, ImageFont, ImageFilter
import motion
from motion import W, H, FPS, FONT_B, FONT_M, ease, render_shot, phrases_from_words, draw_karaoke, Dust
from plan import S, STILL
import cues

assert (W, H) == (1920, 1080)
TOTAL = cues.TOTAL
T = json.load(open(os.path.join(HERE, "times.json"))); T[-1][1] = TOTAL
dur = lambda p: float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", p]))
SH = []
for n, ((i, a), (_, b)) in enumerate(zip(T, T[1:])):
    img = [s for s in S if s[0] == i][0][2]
    need = b - a + 0.3
    if isinstance(img, tuple) and img[0] == "still":
        SH.append((a, b, {"img": os.path.join(HERE, img[1]), "cam": [(1.0, 0.5, 0.42), (1.12, 0.5, 0.38)], "dust": 0.8}))
    elif i in STILL or (isinstance(img, tuple) and not os.path.exists(os.path.join(HERE, img[1]))):
        if isinstance(img, tuple): i = int(os.path.basename(img[1]).split(".")[0])
        cams = [[(1.0, 0.5, 0.5), (1.14, 0.52, 0.48)], [(1.14, 0.45, 0.5), (1.02, 0.55, 0.5)], [(1.06, 0.4, 0.5), (1.06, 0.6, 0.5)]]
        SH.append((a, b, {"img": os.path.join(HERE, "img", f"{i}.png"), "cam": cams[n % 3], "dust": 0.7}))
    else:
        src = os.path.join(HERE, img[1]) if isinstance(img, tuple) else os.path.join(HERE, "vid", f"{i}.mp4")
        d = dur(src)
        sp = max(0.62, d / need) if d < need else 1.0
        SH.append((a, b, {"video": src, "speed": sp, "zoom": 1.05}))
for _, _, sh in SH:
    if sh.get("dust"):
        sh["_dust"] = Dust(n=60, seed=hash(sh["img"]) % 1000)
words = [{"w": w["w"].strip('"'), "s": w["s"], "e": w["e"]} for w in json.load(open(os.path.join(HERE, "voice", "words_final.json")))]
PHR = phrases_from_words(words, maxw=7)

# ---------------- tarjetas
RED, YEL, WHITE, DARK = (225, 30, 40, 255), (255, 205, 40, 255), (255, 255, 255, 255), (22, 20, 30, 235)
F = lambda s, b=True: ImageFont.truetype(FONT_B if b else FONT_M, s)


def shadowed(w, h, r, fill, outline=None, ow=0):
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((24, 28, 24 + w, 28 + h), r, fill=(0, 0, 0, 150))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    ImageDraw.Draw(im).rounded_rectangle((20, 20, 20 + w, 20 + h), r, fill=fill, outline=outline, width=ow)
    return im


def wrap(d, text, font, maxw):
    lines, cur = [], ""
    for wd in text.split():
        t = (cur + " " + wd).strip()
        if d.textlength(t, font=font) <= maxw:
            cur = t
        else:
            lines.append(cur); cur = wd
    return lines + [cur]


def franja(text):
    f = F(46); tmp = ImageDraw.Draw(Image.new("RGBA", (5, 5)))
    w = int(tmp.textlength(text, font=f)) + 90
    im = shadowed(w, 92, 24, RED, YEL, 6); d = ImageDraw.Draw(im)
    d.text((20 + 45, 20 + 18), text, font=f, fill=WHITE)
    return im


def card(title, body, w=760, accent=YEL):
    ft, fb = F(40), F(38, False)
    tmp = ImageDraw.Draw(Image.new("RGBA", (5, 5)))
    w = max(w, int(tmp.textlength(title, font=ft)) + 140)
    lines = wrap(tmp, body, fb, w - 80)
    h = 40 + 56 + len(lines) * 50 + 34
    im = shadowed(w, h, 26, DARK, accent, 4); d = ImageDraw.Draw(im)
    d.rounded_rectangle((20 + 30, 20 + 30, 20 + 30 + d.textlength(title, font=ft) + 36, 20 + 30 + 54), 14, fill=accent)
    d.text((20 + 48, 20 + 34), title, font=ft, fill=(20, 20, 20, 255))
    y = 20 + 30 + 74
    for ln in lines:
        d.text((20 + 40, y), ln, font=fb, fill=WHITE); y += 50
    return im


def pais():
    w, h = 1000, 190
    im = shadowed(w, h, 30, (255, 255, 255, 245), RED, 5); d = ImageDraw.Draw(im)
    cx, cy = 20 + 95, 20 + h // 2                         # globito de comentario
    d.rounded_rectangle((cx - 52, cy - 42, cx + 52, cy + 30), 18, fill=RED)
    d.polygon([(cx - 26, cy + 28), (cx - 34, cy + 56), (cx + 2, cy + 28)], fill=RED)
    for k in range(3):
        d.ellipse((cx - 30 + k * 24, cy - 14, cx - 16 + k * 24, cy), fill=WHITE)
    d.text((20 + 175, 20 + 34), "¿DESDE QUÉ PAÍS NOS VES?", font=F(50), fill=(25, 25, 30, 255))
    d.text((20 + 175, 20 + 104), "Escríbelo en los comentarios", font=F(40, False), fill=(70, 70, 80, 255))
    return im


def ab(mark_b=False):
    f, fl = F(44), F(64)
    opts = [("A", "Esperar a que amanezca"), ("B", "Salir en ese mismo momento")]
    w, h = 1060, 400
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    top = shadowed(w, 86, 22, RED, YEL, 5); ImageDraw.Draw(top).text((20 + 40, 20 + 16), "¿QUÉ HABRÍAS HECHO TÚ?", font=F(48), fill=WHITE)
    im.alpha_composite(top, (0, 0))
    for k, (L, txt) in enumerate(opts):
        on = mark_b and L == "B"
        off = mark_b and L == "A"
        box = shadowed(w, 120, 22, (40, 170, 80, 250) if on else ((60, 60, 66, 220) if off else DARK), WHITE if on else None, 4 if on else 0)
        bd = ImageDraw.Draw(box)
        bd.ellipse((20 + 24, 20 + 16, 20 + 112, 20 + 104), fill=YEL if not off else (150, 150, 150, 255))
        bd.text((20 + 68 - bd.textlength(L, font=fl) / 2, 20 + 22), L, font=fl, fill=(20, 20, 20, 255))
        bd.text((20 + 140, 20 + 34), txt, font=f, fill=WHITE)
        if on:
            bd.text((20 + w - 40 - bd.textlength("ELIGIÓ LA B", font=F(40)), 20 + 36), "ELIGIÓ LA B", font=F(40), fill=YEL)
        im.alpha_composite(box, (0, 110 + k * 140))
    if not mark_b:
        d.text((40, 110 + 2 * 140 + 6), "Escribe A o B en los comentarios", font=F(40), fill=YEL, stroke_width=3, stroke_fill=(0, 0, 0, 220))
    return im


def chip(text):
    f = F(36); tmp = ImageDraw.Draw(Image.new("RGBA", (5, 5)))
    w = int(tmp.textlength(text, font=f)) + 70
    im = shadowed(w, 70, 35, (20, 18, 28, 225), YEL, 3); d = ImageDraw.Draw(im)
    d.ellipse((20 + 22, 20 + 27, 20 + 38, 20 + 43), fill=YEL)
    d.text((20 + 50, 20 + 13), text, font=f, fill=WHITE)
    return im


def button(sub):
    w, h = 620, 130
    im = shadowed(w, h, 65, (90, 90, 96, 255) if sub else RED); d = ImageDraw.Draw(im)
    cx, cy = 20 + 85, 20 + h // 2
    if sub:
        d.line([(cx - 24, cy + 2), (cx - 6, cy + 22), (cx + 28, cy - 20)], fill=WHITE, width=11, joint="curve")
    else:
        d.rounded_rectangle((cx - 38, cy - 27, cx + 38, cy + 27), 14, fill=WHITE)
        d.polygon([(cx - 11, cy - 15), (cx - 11, cy + 15), (cx + 15, cy)], fill=RED)
    t = "SUSCRITO" if sub else "SUSCRÍBETE"
    d.text((20 + 150 + (w - 170 - d.textlength(t, font=F(58))) / 2, cy - 36), t, font=F(58), fill=WHITE)
    return im


def amen():
    im = shadowed(620, 110, 30, (255, 255, 255, 245), YEL, 5); d = ImageDraw.Draw(im)
    t = 'Comenta "AMÉN"'
    d.text((20 + (620 - d.textlength(t, font=F(52))) / 2, 20 + 24), t, font=F(52), fill=(25, 25, 30, 255))
    return im


IM = {"fr": [franja(t) for t, _, _ in cues.FRANJAS], "pais": pais(), "sab": [card(a, b) for a, b, _, _ in cues.SABIAS],
      "ab0": ab(False), "ab1": ab(True), "caps": [chip(c) for c, _ in cues.CAPS], "rev": card(cues.REVELA[0], cues.REVELA[1], 880),
      "prox": card(cues.PROXIMO[0], cues.PROXIMO[1], 520, RED), "b0": button(False), "b1": button(True), "amen": amen()}


def pop(x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2


def place(frame, im, cx, cy, s, anchor="c"):
    if s <= 0.02: return
    w, h = max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))
    x = cx - w / 2 if anchor == "c" else cx
    frame.alpha_composite(im.resize((w, h), Image.LANCZOS), (int(x), int(cy - h / 2)))


def win(t, a, b, fade=0.3):
    if t < a - 0.02 or t > b: return 0.0
    s = pop((t - a) / 0.4)
    if t > b - fade: s *= max(0.0, (b - t) / fade)
    return s


def overlay(fr, t):
    for im, (_, a, b) in zip(IM["fr"], cues.FRANJAS):
        place(fr, im, W / 2, 110, win(t, a, b) * (1 + 0.02 * math.sin(t * 6)))
    place(fr, IM["pais"], W / 2, 150, win(t, *cues.PAIS))
    for im, (_, _, a, b) in zip(IM["sab"], cues.SABIAS):
        place(fr, im, 60, 230, win(t, a, b), "l")
    a, b = cues.AB
    place(fr, IM["ab0"], W / 2, 330, win(t, a, b))
    place(fr, IM["ab1"], W / 2, 330, win(t, cues.AB_B, cues.AB_B_END))
    for im, (_, a) in zip(IM["caps"], cues.CAPS):
        s = win(t, a, a + 4.0, 0.4)
        place(fr, im, 50, 80, s, "l")
    _, _, a, b = cues.REVELA; place(fr, IM["rev"], W / 2, 190, win(t, a, b))
    _, _, a, b = cues.PROXIMO; place(fr, IM["prox"], W - 600, 160, win(t, a, b), "l")
    u = t - cues.CTA
    if u > -0.1:
        s = pop((u + 0.1) / 0.45)
        tap = 1.1
        place(fr, IM["b1"] if u > tap else IM["b0"], W / 2, 430, s)
        if 0.35 < u < tap + 0.5:
            k = ease(min(1, (u - 0.35) / (tap - 0.35)))
            hx, hy = W / 2 + 190 + (1 - k) * 260, 460 + (1 - k) * 220
            d = ImageDraw.Draw(fr); rr = 34
            d.ellipse((hx - rr - 4, hy - rr - 4, hx + rr + 4, hy + rr + 4), fill=(0, 0, 0, 90))
            d.ellipse((hx - rr, hy - rr, hx + rr, hy + rr), fill=(255, 255, 255, 235))
        place(fr, IM["amen"], W / 2, 600, pop((u - 0.8) / 0.45) * (1 + 0.03 * math.sin(u * 5)))
    return fr


def frame(t):
    j = max([k for k, (a, b, _) in enumerate(SH) if a <= t + 1e-6] or [0])
    a, b, sh = SH[j]
    for k in range(max(0, j - 3), j):
        src = SH[k][2].pop("_src", None)
        if src is not None:
            try: src.p.kill(); src.p.wait()
            except Exception: pass
    fr = render_shot(sh, t - a, b - a)
    XF = 0.3
    if j + 1 < len(SH) and t > b - XF:
        a2, b2, sh2 = SH[j + 1]
        fr = Image.blend(fr, render_shot(sh2, 0.0, b2 - a2), (t - (b - XF)) / XF)
    fr = overlay(fr, t)
    if t < cues.CTA + 1.5:
        fr = draw_karaoke(fr, PHR, t, y=900, size=56)
    return fr


if __name__ == "__main__":
    a, b, out = float(sys.argv[1]), float(sys.argv[2]), sys.argv[3]
    b = min(b, TOTAL)
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                          "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", out], stdin=subprocess.PIPE)
    i0, i1 = int(round(a * FPS)), int(round(b * FPS))
    for i in range(i0, i1):
        p.stdin.write(frame(i / FPS).convert("RGB").tobytes())
    p.stdin.close(); p.wait()
    print("ok", out, a, b)
