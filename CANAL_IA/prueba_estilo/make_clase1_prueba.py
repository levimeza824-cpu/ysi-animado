"""Prueba de ~24 s del inicio de la Clase 1 (muñeco que habla), horizontal 16:9.
Gratis: PIL + numpy + ffmpeg. Sin voz de narrador (ElevenLabs bloqueado): texto + música + la voz del clip de Papá Noel.
Uso: PY make_clase1_prueba.py [stills]  -> salida/clase1_prueba.mp4
"""
import glob, math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import make_prueba as M
from make_prueba import (W, H, FPS, INK, PUR, CYA, RED, GRAY, F, BLACK, BOLD,
                         text_sprite, paste, pop, line, words, ease_out, ease_in, back, clamp,
                         background, LOGO, out_fade)

ROOT = M.ROOT
OUT = M.OUT
DUR = 24.0
N = int(FPS * DUR)
YEL = (255, 204, 0)
CLIP = os.path.join(ROOT, "oficina", "ideas", "papa_noel_habla.mp4")
TMP = os.path.join(OUT, "_clip"); os.makedirs(TMP, exist_ok=True)

# ---------- clip de Papá Noel dentro de un "celular" ----------
PH_H = 820
PH_W = int(PH_H * 1080 / 1920)
if not glob.glob(os.path.join(TMP, "f_*.jpg")):
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", CLIP, "-t", "6", "-vf",
                    f"fps={FPS},scale={PH_W}:{PH_H}", "-q:v", "3", os.path.join(TMP, "f_%04d.jpg")], check=True)
CLIP_FR = sorted(glob.glob(os.path.join(TMP, "f_*.jpg")))

def phone(t):
    i = min(len(CLIP_FR) - 1, max(0, int(t * FPS)))
    fr = Image.open(CLIP_FR[i]).convert("RGBA")
    b = 18
    im = Image.new("RGBA", (PH_W + 2 * b, PH_H + 2 * b), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], 48, fill=INK)
    m = Image.new("L", fr.size, 0)
    ImageDraw.Draw(m).rounded_rectangle([0, 0, fr.width - 1, fr.height - 1], 34, fill=255)
    im.paste(fr, (b, b), m)
    return im

# ---------- piezas ----------
f_big, f_mid, f_sm = F(BLACK, 120), F(BLACK, 84), F(BOLD, 46)

def x_mark(s=90, color=RED):
    im = Image.new("RGBA", (s, s), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.ellipse([0, 0, s - 1, s - 1], fill=color)
    k = s * 0.3
    d.line([k, k, s - k, s - k], fill="white", width=int(s * 0.13))
    d.line([k, s - k, s - k, k], fill="white", width=int(s * 0.13))
    return im
XM = x_mark()

def tag(txt, bg, fg, f):
    return text_sprite(txt, f, hl=(bg, fg))

CLASE_TAG = tag("CLASE 1", INK, (255, 255, 255), F(BLACK, 34))

def load_face(name, h):
    im = Image.open(os.path.join(ROOT, "canal", "puppets", "hero", "faces", name + ".png")).convert("RGBA")
    bb = im.getbbox(); im = im.crop(bb)
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

FACE_NAMES = [f"t{m}{e}" for e in "clrb" for m in "012"]
FACES_S = {n: load_face(n, 130) for n in FACE_NAMES}
FACES_L = {n: load_face(n, 420) for n in ["t0c", "t1c", "t2c", "t0b", "t1l", "t2r"]}

def card_bg(im, pad=26, r=34, fill=(255, 255, 255)):
    o = Image.new("RGBA", (im.width + 2 * pad, im.height + 2 * pad), (0, 0, 0, 0))
    ImageDraw.Draw(o).rounded_rectangle([0, 0, o.width - 1, o.height - 1], r, fill=fill)
    o.alpha_composite(im, (pad, pad)); return o

def full(path, h):
    im = Image.open(path).convert("RGBA"); im = im.crop(im.getbbox())
    return im.resize((int(im.width * h / im.height), h), Image.LANCZOS)

HERO = card_bg(full(os.path.join(ROOT, "canal", "puppets", "hero", "ref_full.png"), 520))
SANTA = card_bg(full(os.path.join(ROOT, "canal", "puppets", "santa", "source.png"), 520))

def arrow(w=200, color=PUR):
    im = Image.new("RGBA", (w, 90), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle([0, 34, w - 60, 56], fill=color)
    d.polygon([(w - 70, 6), (w - 1, 45), (w - 70, 84)], fill=color)
    return im
ARROW = arrow()

def banner():
    f = F(BLACK, 62)
    s = text_sprite("QUÉDATE HASTA EL FINAL", f, INK, pad=0)
    im = Image.new("RGBA", (s.width + 120, s.height + 54), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], 22, fill=YEL)
    im.alpha_composite(s, (60, 27)); return im
BANNER = banner()

def end_card():
    w, h = 1100, 360
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=INK)
    d.text((70, 50), "CLASE 1", font=F(BLACK, 130), fill="white")
    d.text((72, 220), "Hice un muñeco que HABLA con IA", font=F(BOLD, 52), fill=(220, 212, 245))
    d.text((72, 285), "paso a paso, sin saber programar", font=F(BOLD, 40), fill=CYA)
    return im
END = end_card()

def tablet_icon(s=150):
    im = Image.new("RGBA", (s, int(s * 1.3)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, im.height - 1], 22, fill=INK)
    d.rounded_rectangle([12, 14, im.width - 13, im.height - 30], 10, fill=CYA)
    d.ellipse([s / 2 - 7, im.height - 23, s / 2 + 7, im.height - 9], fill=GRAY)
    return im
TABLET = tablet_icon()

# ---------- sonido ----------
E = []
def ev(t, k): E.append((t, k))

# Escena 1 (0–5.2): Papá Noel habla
S1a = [text_sprite("Este muñeco", f_mid)]
S1b = [text_sprite("HABLA", F(BLACK, 150), hl=(PUR, (255, 255, 255)))]
S1c = words("camina · parpadea · mira", f_sm, GRAY)
ev(0.9, "tick"); ev(1.5, "pop"); [ev(2.6 + i * 0.12, "tick") for i in range(5)]
# Escena 2 (5.2–9.4)
S2 = [[text_sprite("No lo dibujé yo.", f_mid)], [text_sprite("No sé animar.", f_mid)], [text_sprite("No sé programar.", f_mid)]]
s2 = [5.5, 6.6, 7.7]
for x in s2: ev(x, "tick"); ev(x + 0.35, "stamp")
# Escena 3 (9.4–13.4)
S3a = words("Lo hice hablando con una", f_mid)
S3b = [text_sprite("inteligencia artificial", f_big, hl=(CYA, INK))]
S3c = [text_sprite("desde mi tableta", f_sm, PUR)]
s3a = [9.6 + i * 0.18 for i in range(5)]
for x in s3a: ev(x, "tick")
ev(10.7, "pop"); ev(11.9, "whoosh")
# Escena 4 (13.4–18.4)
S4a = [text_sprite("12 caras", f_mid, hl=(PUR, (255, 255, 255))), text_sprite("= una boca que habla", f_mid)]
ev(13.6, "tick"); ev(13.9, "tick"); ev(14.3, "swell")
# Escena 5 (18.4–21.6)
S5q = [text_sprite("¿Cuánto costó?", f_mid)]
ev(18.6, "whoosh"); ev(19.5, "pop"); ev(20.2, "error")
# Escena 6 (21.6–24)
ev(21.7, "whoosh"); ev(22.0, "boom")

def frame(t):
    im = background(t)
    # 1
    if t < 5.5:
        al = out_fade(t, 5.0)
        k = ease_out((t - 0.0) / 0.5)
        ph = phone(t)
        paste(im, ph, 600 - (1 - k) * 300, H / 2, 1.0, clamp(t * 4) * al)
        x0 = 1320
        pop(im, S1a[0], x0, 360, 0.9, t, out_t=5.0)
        pop(im, S1b[0], x0, 520, 1.5, t, out_t=5.0)
        line(im, S1c, 690, t, [2.6 + i * 0.12 for i in range(len(S1c))], out_t=5.0, gap=10) if False else None
        widths = sum(p.width for p in S1c) + 10 * (len(S1c) - 1)
        x = x0 - widths / 2
        for i, p in enumerate(S1c):
            pop(im, p, x + p.width / 2, 690, 2.6 + i * 0.12, t, out_t=5.0); x += p.width + 10
    # 2
    if 5.2 <= t < 9.7:
        for i, (p, t0) in enumerate(zip(S2, s2)):
            y = 330 + i * 190
            pop(im, p[0], W / 2 + 60, y, t0, t, out_t=9.2)
            xm_x = W / 2 + 60 - p[0].width / 2 - 70
            if t > t0 + 0.35:
                kk = (t - t0 - 0.35) / 0.22
                paste(im, XM, xm_x, y, 1.8 - 0.8 * ease_out(kk), clamp(kk * 3) * out_fade(t, 9.2))
    # 3
    if 9.4 <= t < 13.7:
        line(im, S3a, 330, t, s3a, out_t=13.2)
        pop(im, S3b[0], W / 2, 500, 10.7, t, out_t=13.2)
        if t > 11.9:
            k = ease_out((t - 11.9) / 0.4)
            al = clamp((t - 11.9) * 4) * out_fade(t, 13.2)
            paste(im, TABLET, W / 2 - 230 + (1 - k) * -300, 760, 0.9, al)
            pop(im, S3c[0], W / 2 + 60, 760, 12.1, t, out_t=13.2)
    # 4
    if 13.4 <= t < 18.7:
        al_o = out_fade(t, 18.2)
        line(im, S4a, 150, t, [13.6, 13.9], out_t=18.2)
        cols, rows = 4, 3
        cw, chh = 170, 170
        gx0, gy0 = 260, 370
        for idx, n in enumerate(FACE_NAMES):
            c, r = idx % cols, idx // cols
            td = 14.3 + idx * 0.08
            kk = (t - td) / 0.3
            if kk <= 0: continue
            spr = card_bg(FACES_S[n], pad=10, r=22)
            paste(im, spr, gx0 + c * cw, gy0 + r * chh, 0.5 + 0.5 * back(kk), clamp(kk * 3) * al_o)
        if t > 15.4:
            seq = ["t0c", "t1c", "t2c", "t1c", "t0c", "t2c", "t1l", "t0b", "t2r", "t1c"]
            n = seq[int((t - 15.4) / 0.12) % len(seq)]
            kk = (t - 15.4) / 0.35
            spr = card_bg(FACES_L[n], pad=24, r=40)
            paste(im, spr, 1420, 620, 0.6 + 0.4 * back(kk), clamp(kk * 3) * al_o)
            ev_t = 15.4
    # 5
    if 18.4 <= t < 21.9:
        al_o = out_fade(t, 21.4)
        k = ease_out((t - 18.5) / 0.4)
        paste(im, HERO, 560 - (1 - k) * 400, 520, 0.9, clamp((t - 18.5) * 4) * al_o)
        if t > 19.0: paste(im, ARROW, W / 2, 520, 1.0, clamp((t - 19.0) * 4) * al_o)
        if t > 19.5:
            kk = (t - 19.5) / 0.35
            paste(im, SANTA, 1360, 520, 0.5 + 0.4 * back(kk), clamp(kk * 3) * al_o)
        pop(im, S5q[0], W / 2, 170, 19.9, t, out_t=21.4)
        if t > 20.2:
            kk = (t - 20.2) / 0.3
            sh = math.sin((t - 20.2) * 40) * 8 * max(0, 1 - (t - 20.2) / 0.5)
            paste(im, BANNER, W / 2 + sh, 940, 0.6 + 0.4 * back(kk), clamp(kk * 3) * al_o)
    # 6
    if t >= 21.6:
        k = ease_out((t - 21.7) / 0.45)
        paste(im, END, W / 2, H / 2 + (1 - k) * 700, 1.0, clamp((t - 21.7) * 4))
        if 22.0 < t < 22.4:
            g = 1 - (t - 22.0) / 0.4
            im.alpha_composite(Image.new("RGBA", (W, H), (255, 255, 255, int(70 * g))))
    # fijos
    paste(im, CLASE_TAG, 40 + CLASE_TAG.width / 2, 40 + CLASE_TAG.height / 2, 1.0, 0.95)
    paste(im, LOGO, W - LOGO.width / 2 - 40, H - LOGO.height / 2 - 30, 1.0, 0.85)
    ImageDraw.Draw(im).rectangle([0, H - 8, int(W * t / DUR), H], fill=PUR)
    return im.convert("RGB")

def make_audio(path):
    SR = M.SR
    n = int(SR * DUR)
    M.DUR = DUR
    mus = M.music() * 0.85
    # voz del clip de Papá Noel en los primeros 5,2 s
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", CLIP, "-t", "5.2", "-ac", "1", "-ar", str(SR),
                          "-f", "s16le", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
    v = v / (np.abs(v).max() + 1e-9) * 0.9
    fl = int(SR * 0.3); v[-fl:] *= np.linspace(1, 0, fl)
    duck = np.ones(n); duck[:len(v)] = 0.35
    mix = mus * duck
    mix[:len(v)] += v
    for t, k in E:
        s = M.sfx(k); i = int(t * SR); e = min(n, i + len(s)); mix[i:e] += s[:e - i]
    fade = int(SR * 0.6); mix[-fade:] *= np.linspace(1, 0, fade)
    mix = mix / (np.abs(mix).max() + 1e-9) * 0.8
    pcm = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

if __name__ == "__main__":
    np.random.seed(5)
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for t in [2.0, 4.0, 8.5, 12.8, 14.9, 16.5, 20.8, 23.0]:
            frame(t).save(os.path.join(OUT, f"still_c1_{t:05.2f}.jpg"), quality=85)
        sys.exit()
    wav = os.path.join(OUT, "audio_c1.wav"); make_audio(wav)
    mp4 = os.path.join(OUT, "clase1_prueba.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                          "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-15:TP=-1.5",
                          "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    print("ok", mp4)
