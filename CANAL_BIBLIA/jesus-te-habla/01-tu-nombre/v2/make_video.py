# "Jesús te habla #1" versión 2 (voz Manuel, música B, opción 1 del usuario):
#  - inicio con labios (clip intone de la imagen intro, usa el audio del clip),
#  - resto en doble exposición: rostro de Jesús (fondo oscuro, mezcla "pantalla") sobre naturaleza en movimiento,
#  - subtítulos pequeños de 2-3 palabras (palabra actual en amarillo).
# Uso: PY make_video.py [segundo_de_prueba]
import os, sys, json, math, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "..", "_motor"))
from motion import VideoSrc, view, W, H, FPS, FONT_B, ease, _vig

TMP = os.path.join(HERE, "tmp"); os.makedirs(TMP, exist_ok=True)
V = lambda n: os.path.join(HERE, "vid", n)
SR = 16000
CUT = 11.97                      # fin del inicio con labios en la voz recortada
INTRO = V("intro.mp4")
MUSICA = os.path.join(HERE, "..", "..", "..", "_motor", "musica", "jesus_te_habla_B.mp3")


def pcm(path):
    out = os.path.join(TMP, os.path.basename(path) + ".wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", path, "-ac", "1", "-ar", str(SR), out], check=True)
    w = wave.open(out); return np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(float) / 32768.0


def dtw_map(clip, part):
    import librosa
    y1, y2 = pcm(part), pcm(clip); hop = SR // 100
    f1 = librosa.feature.mfcc(y=y1, sr=SR, n_mfcc=20, hop_length=hop)
    f2 = librosa.feature.mfcc(y=y2, sr=SR, n_mfcc=20, hop_length=hop)
    _, wp = librosa.sequence.dtw(X=f1, Y=f2, metric="cosine", subseq=True)
    wp = wp[::-1]
    return lambda t: float(np.interp(t, wp[:, 0] / 100.0, wp[:, 1] / 100.0))


def last_speech(x):
    h = SR // 100; n = len(x) // h
    e = np.sqrt((x[:n * h].reshape(n, h) ** 2).mean(1))
    on = np.where(e > e.max() * 0.08)[0]
    return on[0] / 100, on[-1] / 100 + 0.01


# ---------------- tiempos
words = json.load(open(os.path.join(HERE, "words.json"), encoding="utf-8"))
f = dtw_map(INTRO, os.path.join(HERE, "voice", "intro.mp3"))
xi = pcm(INTRO); _, endc = last_speech(xi)
iw = [w for w in words if w["s"] < CUT]
loc = [(w["w"], f(w["s"]), max(f(w["s"]) + 0.1, f(w["e"]))) for w in iw]
LEAD = max(0.0, loc[0][1] - 0.25)
D_IN = max(endc, loc[-1][2]) + 0.35 - LEAD          # duración del inicio en el video final
TL = [{"w": w, "s": s - LEAD, "e": e - LEAD} for w, s, e in loc]
OFF = D_IN - CUT                                      # desplazamiento del resto de la voz
TL += [{"w": w["w"], "s": w["s"] + OFF, "e": w["e"] + OFF} for w in words if w["s"] >= CUT]
VOICE_END = 65.67 + OFF
TOTAL = VOICE_END + 3.0
json.dump(TL, open(os.path.join(TMP, "words_final.json"), "w"), ensure_ascii=False)


def tstart(word, after=0.0):
    for w in TL:
        if w["w"].lower().strip('.,:"¿?') == word and w["s"] >= after - 1e-6:
            return w["s"]
    raise KeyError(word)


# ---------------- planos de doble exposición: (inicio, rostro, arranque_rostro, naturaleza)
S1 = tstart("sé"); S2 = tstart("no", tstart("descanso")); S3 = tstart("tal"); S4 = tstart("te", tstart("fui"))
S5 = tstart("recuerdas")
S6 = tstart("si", tstart("olvidado"))
PLAN = [  # (inicio, fin, rostro, inicio del rostro, naturaleza, inicio naturaleza)
    (D_IN, S2, "cara_oscura.mp4", 0.0, "nat0.mp4", 0.0),
    (S2, S3, "cara_azul.mp4", 0.0, "nat5.mp4", 0.0),
    (S3, S4, "cara_oscura.mp4", 3.0, "nat4.mp4", 0.0),
    (S4, S5, "cara_azul.mp4", 3.5, "nat2.mp4", 0.0),
    (S5, S6, "palmas.mp4", 0.0, "nat6.mp4", 0.0),
    (S6, TOTAL, "cara_oscura.mp4", 0.5, "nat1.mp4", 0.0),
]
XF = 0.6
SRC = {}


def src(name, start, speed):
    k = (name, start, speed)
    if k not in SRC: SRC[k] = VideoSrc(V(name), start, speed)
    return SRC[k]


def double(i, t):
    a, b, face, fs, nat, ns = PLAN[i]
    u = max(0.0, t - a); dur = b - a
    sp_f = min(1.0, 7.8 / max(dur + XF, 1)); sp_n = min(1.0, 7.8 / max(dur + XF, 1))
    sp_f = min(sp_f, (7.8 - fs) / max(dur + XF, 1)) if fs else sp_f
    fr = src(face, fs, max(0.4, sp_f)).get(u)
    nr = src(nat, ns, max(0.4, sp_n)).get(u)
    z = 1.0 + 0.06 * u / max(dur, 1)
    nr, _, _ = view(nr, 1.04 + 0.05 * u / max(dur, 1), 0.5, 0.5)
    fr, _, _ = view(fr, 1.08 + 0.06 * u / max(dur, 1), 0.5, 0.42)
    n = np.asarray(nr, np.float32) / 255 * 0.82
    fa = np.asarray(fr, np.float32) / 255
    fa = np.clip((fa - 0.06) * 1.12, 0, 1) * MASK * 0.92
    o = 1 - (1 - n) * (1 - fa)                       # mezcla "pantalla": el fondo oscuro del rostro desaparece
    o = o * WARM
    return Image.fromarray((np.clip(o, 0, 1) * 255).astype(np.uint8)).convert("RGBA")


yy, xx = np.mgrid[0:H, 0:W]
MASK = np.clip(1.25 - np.sqrt(((xx - W / 2) / (W * 0.62)) ** 2 + ((yy - H * 0.40) / (H * 0.46)) ** 2), 0, 1)[..., None] ** 0.8
WARM = np.array([1.04, 1.0, 0.94], np.float32)
INTRO_SRC = VideoSrc(INTRO, LEAD, 1.0)


def base(t):
    if t < D_IN:
        fr = INTRO_SRC.get(t)
        fr, _, _ = view(fr, 1.04 + 0.05 * t / D_IN, 0.5, 0.45)
        out = fr.convert("RGBA")
        if t > D_IN - XF:
            out = Image.blend(out, double(0, t), (t - (D_IN - XF)) / XF)
        return out
    i = max(k for k, p in enumerate(PLAN) if p[0] <= t + 1e-6)
    out = double(i, t)
    if i + 1 < len(PLAN) and t > PLAN[i][1] - XF:
        out = Image.blend(out, double(i + 1, t), (t - (PLAN[i][1] - XF)) / XF)
    return out


# ---------------- textos
F_SUB = ImageFont.truetype(FONT_B, 66)
F_BAN = ImageFont.truetype(FONT_B, 46)
F_CIT = ImageFont.truetype(FONT_B, 40)
YEL, WHITE = (255, 214, 0, 255), (255, 255, 255, 255)
tw = lambda d, s, f: d.textlength(s, font=f)


def phrases(ws, maxw=3):
    out, cur = [], []
    for w in ws:
        cur.append(w)
        if w["w"][-1] in ".?!,:" or len(cur) >= maxw:
            out.append(cur); cur = []
    if cur: out.append(cur)
    # nada de una palabra sola colgando si se puede juntar
    res = []
    for p in out:
        if res and len(p) == 1 and len(res[-1]) <= 3 and res[-1][-1]["w"][-1] not in ".?!:":
            res[-1] = res[-1] + p
        else:
            res.append(p)
    return res


PH = phrases(TL)


def subs(frame, t):
    ph = None
    for i, p in enumerate(PH):
        nxt = PH[i + 1][0]["s"] if i + 1 < len(PH) else 1e9
        if p[0]["s"] - 0.06 <= t < min(nxt - 0.06, p[-1]["e"] + 0.6):
            ph = p
    if not ph: return frame
    ov = Image.new("RGBA", frame.size, (0, 0, 0, 0)); d = ImageDraw.Draw(ov)
    toks = [w["w"].upper() for w in ph]
    cur = max([i for i, w in enumerate(ph) if w["s"] - 0.06 <= t] or [0])
    sp = tw(d, " ", F_SUB); tot = sum(tw(d, s, F_SUB) for s in toks) + sp * (len(toks) - 1)
    x = (W - tot) / 2; y = 1330
    for i, s in enumerate(toks):
        d.text((x, y), s, font=F_SUB, fill=YEL if i == cur else WHITE, stroke_width=6, stroke_fill=(0, 0, 0, 255))
        x += tw(d, s, F_SUB) + sp
    return Image.alpha_composite(frame, ov)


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


def place(frame, im, cx, cy, s, alpha=1.0):
    if s <= 0.02: return
    w, h = max(1, int(im.size[0] * s)), max(1, int(im.size[1] * s))
    im2 = im.resize((w, h), Image.LANCZOS)
    if alpha < 1:
        im2.putalpha(im2.split()[3].point(lambda v: int(v * alpha)))
    frame.alpha_composite(im2, (int(cx - w / 2), int(cy - h / 2)))


T_FRANJA = (tstart("y"), tstart("visto") + 0.8)
CITAS = [
    ("Mateo 11:28", tstart("ven"), tstart("descanso") + 1.0),
    ("Isaías 41:10", S2, tstart("mano") + 0.8),
    ("Salmo 34:18", tstart("pero"), tstart("fui") + 0.6),
    ("Juan 14:27", S4, tstart("contigo", S4) + 0.5),
    ("Isaías 49:16", tstart("mira"), tstart("olvidado") + 0.6),
]
CTA_AT = S6
T_SUB = tstart("suscríbete")
BANNER = pill("¿DÓNDE ESTÁ ESCRITO TU NOMBRE?", F_BAN, (215, 25, 35, 255), WHITE, pad=(34, 20), r=20)
CIT_IM = {c: pill(c, F_CIT, (255, 255, 255, 230), (40, 30, 20, 255), pad=(28, 12), r=24) for c, _, _ in CITAS}
AMEN = pill("ESCRIBE  AMÉN", ImageFont.truetype(FONT_B, 60), YEL, (20, 20, 20, 255), pad=(42, 22), r=40)
F_BTN = ImageFont.truetype(FONT_B, 62)


def button(subscribed):
    w, h = 660, 140
    im = Image.new("RGBA", (w + 40, h + 40), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle((24, 30, 24 + w, 30 + h), 70, fill=(0, 0, 0, 140))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(10)))
    d = ImageDraw.Draw(im)
    col = (90, 90, 96, 255) if subscribed else (225, 30, 40, 255)
    d.rounded_rectangle((20, 20, 20 + w, 20 + h), 70, fill=col)
    cx, cy = 20 + 90, 20 + h // 2
    if subscribed:
        d.line([(cx - 26, cy + 2), (cx - 6, cy + 24), (cx + 30, cy - 22)], fill=WHITE, width=12, joint="curve")
    else:
        d.rounded_rectangle((cx - 40, cy - 28, cx + 40, cy + 28), 16, fill=WHITE)
        d.polygon([(cx - 12, cy - 15), (cx - 12, cy + 15), (cx + 15, cy)], fill=col)
    txt = "SUSCRITO" if subscribed else "SUSCRÍBETE"
    d.text((20 + 160 + (w - 180 - tw(d, txt, F_BTN)) / 2, cy - 38), txt, font=F_BTN, fill=WHITE)
    return im


BTN0, BTN1 = button(False), button(True)


def hand(frame, x, y, press):
    d = ImageDraw.Draw(frame); r = 36 - 8 * press
    d.ellipse((x - r - 4, y - r - 4, x + r + 4, y + r + 4), fill=(0, 0, 0, 90))
    d.ellipse((x - r, y - r, x + r, y + r), fill=(255, 255, 255, 235))
    if press > 0.2:
        rr = 60 + 50 * press
        d.ellipse((x - rr, y - rr, x + rr, y + rr), outline=(255, 255, 255, int(200 * (1 - press))), width=6)


def overlay(frame, t):
    a, b = T_FRANJA
    if a - 0.1 <= t <= b:
        s = pop((t - a + 0.1) / 0.4) * (1 - ease(max(0, (t - b + 0.35) / 0.35)))
        place(frame, BANNER, W / 2, 1520, s * (1 + 0.02 * math.sin(t * 6)))
    for c, a, b in CITAS:
        if a <= t <= b:
            k = min(1, (t - a) / 0.35) * (1 - ease(max(0, (t - b + 0.4) / 0.4)))
            place(frame, CIT_IM[c], W / 2, 1500 + 24 * (1 - k), 1.0, alpha=k)
    if t >= CTA_AT:
        u = t - CTA_AT
        place(frame, AMEN, W / 2, 1530, pop(u / 0.45) * (1 + 0.03 * math.sin(u * 5)))
    if t >= T_SUB - 0.3:
        u = t - (T_SUB - 0.3); tap = 1.0
        bump = 1 + (0.08 * math.sin(min(1, (u - tap) / 0.25) * math.pi) if 0 < u - tap < 0.25 else 0)
        place(frame, BTN1 if u > tap else BTN0, W / 2, 1720, pop(u / 0.45) * bump)
        if 0.3 < u < tap + 0.55:
            kk = ease(min(1, (u - 0.3) / (tap - 0.3)))
            hand(frame, W / 2 + 200 + (1 - kk) * 260, 1750 + (1 - kk) * 120, max(0.0, min(1, (u - tap + 0.1) / 0.4)))
    return subs(frame, t)


def frame_at(t):
    fr = base(t); fr.alpha_composite(_vig())
    if t < 0.4:   # entrada desde negro
        fr = Image.blend(Image.new("RGBA", fr.size, (0, 0, 0, 255)), fr, t / 0.4)
    if t > TOTAL - 0.8:
        fr = Image.blend(fr, Image.new("RGBA", fr.size, (0, 0, 0, 255)), (t - (TOTAL - 0.8)) / 0.8)
    return overlay(fr, t)


def build_audio():
    vi = os.path.join(TMP, "v_intro.wav"); vr = os.path.join(TMP, "v_resto.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{LEAD:.3f}", "-i", INTRO, "-t", f"{D_IN:.3f}", "-vn", "-ac", "2", "-ar", "48000",
                    "-af", f"loudnorm=I=-16:TP=-2,afade=t=out:st={D_IN - 0.15:.3f}:d=0.15", vi], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{CUT:.3f}", "-i", os.path.join(HERE, "voice", "voice.wav"), "-ac", "2", "-ar", "48000",
                    "-af", "loudnorm=I=-16:TP=-2", vr], check=True)
    lst = os.path.join(TMP, "v.txt"); open(lst, "w").write(f"file '{vi}'\nfile '{vr}'\n")
    voz = os.path.join(TMP, "voz.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, voz], check=True)
    out = os.path.join(TMP, "mix.wav")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", voz, "-i", MUSICA, "-filter_complex",
                    "[0]loudnorm=I=-15:TP=-1.5[v];[1]afade=t=in:d=1.5,loudnorm=I=-26[m];"
                    f"[v][m]amix=inputs=2:duration=longest:normalize=0,atrim=0:{TOTAL:.3f},"
                    f"afade=t=out:st={TOTAL - 2.5:.3f}:d=2.5,loudnorm=I=-15:TP=-1.5,aresample=48000", out], check=True)
    return out


if __name__ == "__main__":
    print("D_IN", round(D_IN, 2), "TOTAL", round(TOTAL, 2), "PLAN", [round(p[0], 2) for p in PLAN])
    if len(sys.argv) == 2:
        for t in map(float, sys.argv[1].split(",")):
            frame_at(t).convert("RGB").save(os.path.join(TMP, f"prueba_{t:.1f}.jpg"), quality=88)
            SRC.clear(); INTRO_SRC.p = None
        print("ok")
    else:
        mix = build_audio()
        out = os.path.join(HERE, "Jesus_te_habla_01_v2.mp4")
        n = int(round(TOTAL * FPS))
        p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", str(FPS),
                              "-i", "-", "-i", mix, "-map", "0:v", "-map", "1:a", "-t", f"{TOTAL:.3f}", "-c:v", "libx264", "-crf", "20",
                              "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out],
                             stdin=subprocess.PIPE)
        for i in range(n):
            p.stdin.write(frame_at(i / FPS).convert("RGB").tobytes())
        p.stdin.close(); p.wait()
        print(out)
