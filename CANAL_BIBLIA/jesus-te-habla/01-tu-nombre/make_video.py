# "Jesús te habla #1: Tu nombre está escrito": montaje de los clips con movimiento de labios (intone).
# El clip alarga las pausas de la voz, así que se usa el audio de cada clip y los tiempos de las palabras
# se trasladan frase por frase. Uso: PY make_video.py [segundo_de_prueba]
import os, sys, json, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_motor"))
import motion
from motion import render, W, H, FONT_B, ease

CUTS = [0.0, 2.15, 15.0, 31.2, 49.8, 66.8, 81.17]   # cortes de la voz original (parte 0..5)
TAIL = 0.55                                        # aire tras la última palabra de cada clip
SR = 16000
TMP = os.path.join(HERE, "tmp"); os.makedirs(TMP, exist_ok=True)


def pcm(path):
    out = os.path.join(TMP, os.path.basename(path) + ".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", str(SR), out], check=True)
    w = wave.open(out); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float)


def segments(x, gap=0.35):
    """inicios y fin de frases (habla separada por >= gap s de silencio)"""
    h = SR // 100; n = len(x) // h
    e = np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1)); on = e > e.max() * 0.1
    st, sil, last = [], 999, 0
    for k, v in enumerate(on):
        if v:
            if sil >= gap * 100: st.append(k / 100)
            sil, last = 0, k / 100
        else:
            sil += 1
    return st, last + 0.01


def dtw_map(clip, part):
    """alinea la voz original (parte) con el audio del clip: devuelve f(t_parte) -> t_clip"""
    import librosa
    y1 = pcm(part) / 32768.0; y2 = pcm(clip) / 32768.0
    hop = SR // 100
    f1 = librosa.feature.mfcc(y=y1, sr=SR, n_mfcc=20, hop_length=hop)
    f2 = librosa.feature.mfcc(y=y2, sr=SR, n_mfcc=20, hop_length=hop)
    _, wp = librosa.sequence.dtw(X=f1, Y=f2, metric="cosine", subseq=True)
    wp = wp[::-1]
    a = wp[:, 0] / 100.0; b = wp[:, 1] / 100.0
    return lambda t: float(np.interp(t, a, b))


words = json.load(open(os.path.join(HERE, "words.json")))
CLIPS, timeline, t0 = [], [], 0.0
for k in range(6):
    clip = os.path.join(HERE, "vid", f"{k}.mp4")
    _, endc = segments(pcm(clip))
    if k == 0:   # clip corto: el DTW falla; anclas medidas a mano en la energía del clip
        A = [(0.0, 1.3), (0.12, 1.42), (0.52, 2.3), (0.56, 2.5), (1.14, 3.4), (2.15, 3.5)]
        f = lambda t: float(np.interp(t, [a for a, _ in A], [b for _, b in A]))
    else:
        f = dtw_map(clip, os.path.join(HERE, "voice", f"parte_{k}.mp3"))
    ws = [w for w in words if CUTS[k] <= w["s"] < CUTS[k + 1]]
    loc = []
    for w in ws:
        s = f(w["s"] - CUTS[k]); e = max(s + 0.1, f(w["e"] - CUTS[k]))
        loc.append((w["w"], s, e))
    lead = max(0.0, loc[0][1] - (0.08 if k == 0 else 0.3))     # quitar silencio inicial del clip
    endc = max(endc, loc[-1][2])
    for w, s, e in loc:
        timeline.append({"w": w, "s": t0 + s - lead, "e": t0 + e - lead, "part": k})
    dur = endc + TAIL - lead
    CLIPS.append((t0, t0 + dur, clip, lead))
    t0 += dur
TOTAL = t0 + 3.2            # cierre con el botón y la música
json.dump(timeline, open(os.path.join(TMP, "words_final.json"), "w"), ensure_ascii=False)

# ---------------- voz: audio de cada clip recortado y unido
def build_voice():
    parts = []
    for i, (a, b, clip, lead) in enumerate(CLIPS):
        o = os.path.join(TMP, f"v{i}.wav")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{lead:.3f}", "-i", clip, "-t", f"{b - a:.3f}", "-ac", "2", "-ar", "48000",
                        "-af", f"afade=t=out:st={b - a - 0.3:.3f}:d=0.3", o], check=True)
        parts.append(o)
    lst = os.path.join(TMP, "v.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, os.path.join(TMP, "voz.wav")], check=True)


def build_mix():
    mus = os.path.join(TMP, "musica.wav")
    subprocess.run([sys.executable, os.path.join(HERE, "..", "..", "_motor", "musica_paz.py"), f"{TOTAL + 1:.1f}", mus], check=True)
    out = os.path.join(TMP, "mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(TMP, "voz.wav"), "-i", mus, "-filter_complex",
                    "[0]loudnorm=I=-15:TP=-1.5[v];[1]loudnorm=I=-29,volume=1.0[m];"
                    f"[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{TOTAL:.3f},"
                    f"afade=t=out:st={TOTAL - 2.5:.3f}:d=2.5,loudnorm=I=-15:TP=-1.5,aresample=48000", out], check=True)
    return out


# ---------------- textos en pantalla
F_SUB = ImageFont.truetype(FONT_B, 78)
F_BAN = ImageFont.truetype(FONT_B, 48)
F_CIT = ImageFont.truetype(FONT_B, 44)
YEL, WHITE = (255, 214, 0, 255), (255, 255, 255, 255)


def tw(d, s, f): return d.textlength(s, font=f)


def phrases(ws, maxw=4):
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if w["w"][-1] in ".?!…,:\"" or len(cur) >= maxw:
            out.append(cur); cur = []
    if cur: out.append(cur)
    return out


PH = phrases(timeline)


def subs(frame, t):
    ph = None
    for p in PH:
        if p[0]["s"] - 0.08 <= t <= p[-1]["e"] + 0.35:
            ph = p
    if not ph: return frame
    ov = Image.new("RGBA", frame.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    toks = [w["w"].upper() for w in ph]
    cur = max([i for i, w in enumerate(ph) if w["s"] - 0.08 <= t] or [0])
    space = tw(d, " ", F_SUB)
    lines, line, lw = [], [], 0
    for i, s in enumerate(toks):
        wl = tw(d, s, F_SUB)
        if line and lw + space + wl > W * 0.84:
            lines.append((line, lw)); line, lw = [], 0
        line.append((i, s, wl)); lw += (space if len(line) > 1 else 0) + wl
    lines.append((line, lw))
    y0 = 1300
    for li, (line, lw) in enumerate(lines):
        x = (W - lw) / 2; y = y0 + li * 96
        for i, s, wl in line:
            col = YEL if i == cur else WHITE
            d.text((x, y), s, font=F_SUB, fill=col, stroke_width=7, stroke_fill=(0, 0, 0, 255))
            x += wl + space
    frame = Image.alpha_composite(frame, ov)
    return frame


def tstart(word, part=None, after=0.0):
    for w in timeline:
        if w["w"].lower().strip('.,…:"¿?') == word and w["s"] >= after and (part is None or w["part"] == part):
            return w["s"]
    raise KeyError(word)


T_FRANJA = (tstart("y", 1), tstart("visto", 1) + 0.6)
CITAS = [  # (texto, inicio, fin)
    ("Mateo 11:28", tstart("ven", 2), tstart("descanso", 2) + 1.0),
    ("Isaías 41:10", tstart("no", 3), tstart("mano", 3) + 0.9),
    ("Salmo 34:18", tstart("pero", 3), tstart("fui", 3) + 0.6),
    ("Juan 14:27", tstart("te", 4), tstart("contigo", 4) + 0.5),
    ("Isaías 49:16", tstart("mira", 4), tstart("olvidado", 5) + 0.6),
]
CTA_AT = tstart("si", 5, tstart("olvidado", 5))


def pop(x):
    if x <= 0: return 0.0
    if x >= 1: return 1.0
    return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2


def pill(text, font, bg, fg, pad=(34, 18), r=28):
    d0 = ImageDraw.Draw(Image.new("RGBA", (10, 10)))
    w = int(tw(d0, text, font)) + pad[0] * 2; h = font.size + pad[1] * 2 + 8
    im = Image.new("RGBA", (w + 30, h + 30), (0, 0, 0, 0))
    s = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(s).rounded_rectangle((15, 19, 15 + w, 19 + h), r, fill=(0, 0, 0, 150))
    im.alpha_composite(s.filter(ImageFilter.GaussianBlur(8)))
    d = ImageDraw.Draw(im); d.rounded_rectangle((15, 15, 15 + w, 15 + h), r, fill=bg)
    d.text((15 + pad[0], 15 + pad[1]), text, font=font, fill=fg)
    return im


BANNER = pill("¿DÓNDE ESTÁ ESCRITO TU NOMBRE?", F_BAN, (215, 25, 35, 255), WHITE, pad=(36, 22), r=20)
CIT_IM = {c: pill(c, F_CIT, (255, 255, 255, 235), (40, 30, 20, 255), pad=(30, 14), r=26) for c, _, _ in CITAS}
AMEN = pill("ESCRIBE  AMÉN", ImageFont.truetype(FONT_B, 64), YEL, (20, 20, 20, 255), pad=(44, 24), r=40)



def place(frame, im, cx, cy, s, alpha=1.0):
    if s <= 0.02: return
    w, h = max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))
    im2 = im.resize((w, h), Image.LANCZOS)
    if alpha < 1:
        a = im2.split()[3].point(lambda v: int(v * alpha)); im2.putalpha(a)
    frame.alpha_composite(im2, (int(cx - w / 2), int(cy - h / 2)))


# botón SUSCRÍBETE y mano (mismo diseño que los videos de Fe Animada)
F_BTN = ImageFont.truetype(FONT_B, 66)


def button(subscribed):
    w, h = 700, 150
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((24, 30, 24 + w, 30 + h), 75, fill=(0, 0, 0, 140))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    col = (90, 90, 96, 255) if subscribed else (225, 30, 40, 255)
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), 75, fill=col)
    cx, cy = 20 + 95, 20 + h // 2
    if subscribed:
        d.line([(cx - 26, cy + 2), (cx - 6, cy + 24), (cx + 30, cy - 22)], fill=WHITE, width=12, joint="curve")
    else:
        d.rounded_rectangle((cx - 42, cy - 30, cx + 42, cy + 30), 16, fill=WHITE)
        d.polygon([(cx - 12, cy - 16), (cx - 12, cy + 16), (cx + 16, cy)], fill=col)
    txt = "SUSCRITO" if subscribed else "SUSCRÍBETE"
    d.text((20 + 165 + (w - 185 - tw(d, txt, F_BTN)) / 2, cy - 40), txt, font=F_BTN, fill=WHITE)
    return im


BTN0, BTN1 = button(False), button(True)


def hand(frame, x, y, press):
    d = ImageDraw.Draw(frame); r = 38 - 8 * press
    d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=(0, 0, 0, 90))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 235))
    if press > 0.2:
        rr = 60 + 50 * press
        d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(255, 255, 255, int(200 * (1 - press))), width=6)


T_SUB = tstart("suscríbete", 5)


def overlay(frame, t):
    # franja roja del gancho
    a, b = T_FRANJA
    if a - 0.1 <= t <= b:
        s = pop((t - a + 0.1) / 0.4) * (1 - ease(max(0, (t - b + 0.35) / 0.35)))
        place(frame, BANNER, W / 2, 1130, s * (1 + 0.025 * math.sin(t * 6)))
    # citas bíblicas
    for c, a, b in CITAS:
        if a <= t <= b:
            k = min(1, (t - a) / 0.35) * (1 - ease(max(0, (t - b + 0.4) / 0.4)))
            place(frame, CIT_IM[c], W / 2, 1720 + 30 * (1 - k), 1.0, alpha=k)
    # cierre: Escribe AMÉN + botón SUSCRÍBETE
    if t >= CTA_AT:
        u = t - CTA_AT
        place(frame, AMEN, W / 2, 1540, pop(u / 0.45) * (1 + 0.03 * math.sin(u * 5)))
    if t >= T_SUB - 0.3:
        u = t - (T_SUB - 0.3); tap = 1.0
        sub = u > tap
        bump = 1 + (0.08 * math.sin(min(1, (u - tap) / 0.25) * math.pi) if 0 < u - tap < 0.25 else 0)
        place(frame, BTN1 if sub else BTN0, W / 2, 1730, pop(u / 0.45) * bump)
        if 0.3 < u < tap + 0.55:
            kk = ease(min(1, (u - 0.3) / (tap - 0.3)))
            hand(frame, W / 2 + 210 + (1 - kk) * 260, 1760 + (1 - kk) * 120, max(0.0, min(1, (u - tap + 0.1) / 0.4)))
    return subs(frame, t)


SH = [(a, b, {"video": c, "start": lead, "speed": 1.0, "zoom": 1.04, "cy": 0.45}) for a, b, c, lead in CLIPS]
SH[-1] = (SH[-1][0], TOTAL, SH[-1][2])
SH[0][2].update({"z0": 1.62, "zoom": 1.7, "cy": 0.5})   # el clip 0 muestra focos de estudio arriba: se acerca la cámara

if __name__ == "__main__":
    if len(sys.argv) == 2:     # un cuadro de prueba
        t = float(sys.argv[1])
        j = max(i for i, (a, b, _) in enumerate(SH) if a <= t)
        a, b, sh = SH[j]
        fr = motion.render_shot(sh, t - a, b - a)
        overlay(fr, t).convert("RGB").save(os.path.join(TMP, f"prueba_{t:.1f}.jpg"), quality=88)
        print(os.path.join(TMP, f"prueba_{t:.1f}.jpg"), "TOTAL", TOTAL)
    else:
        build_voice(); mix = build_mix()
        out = os.path.join(HERE, "Jesus_te_habla_01.mp4")
        print(render(SH, [], mix, out, TOTAL, xfade=0.2, overlay=overlay, crf=20), "TOTAL", TOTAL)
