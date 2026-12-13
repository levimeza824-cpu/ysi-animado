"""Prueba de 20 s, estilo explicativo con gráficos animados, para "Anima con IA".
Gratis: todo con PIL + numpy + ffmpeg. Sin voz (ElevenLabs bloqueado): texto + música + efectos.
Uso: PY make_prueba.py  -> salida/prueba_20s.mp4
"""
import math, os, subprocess, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
OUT = os.path.join(HERE, "salida"); os.makedirs(OUT, exist_ok=True)
BLACK = os.path.join(ROOT, "ESPANOL", "centavo-short", "fonts", "ArchivoBlack-Regular.ttf")
BOLD = "/usr/share/fonts/opentype/inter/Inter-Bold.otf"
SEMI = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"
if not os.path.exists(SEMI): SEMI = BOLD

W, H, FPS, DUR = 1920, 1080, 30, 20.0
N = int(FPS * DUR)
BG = (245, 242, 252)
INK = (30, 22, 54)
PUR = (108, 60, 224)
CYA = (24, 200, 224)
RED = (232, 64, 80)
GRAY = (150, 144, 170)

def F(path, size): return ImageFont.truetype(path, size)

# ---------- easings ----------
def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease_out(x): x = clamp(x); return 1 - (1 - x) ** 3
def ease_in(x): x = clamp(x); return x ** 3
def back(x, s=1.9):
    x = clamp(x); x -= 1
    return 1 + (s + 1) * x ** 3 + s * x ** 2

# ---------- sprites ----------
_cache = {}
def text_sprite(txt, font, fill=INK, hl=None, pad=18):
    """Texto en RGBA. hl=(color_fondo, color_texto) dibuja una caja de resaltado."""
    key = (txt, font.path, font.size, fill, hl)
    if key in _cache: return _cache[key]
    l, _, r, _ = font.getbbox(txt)
    asc, desc = font.getmetrics()
    t = int(asc * 0.22)  # recorte arriba igual para todas las palabras (misma línea base)
    w, h = r - l + pad * 2, asc + desc - t + pad * 2 - int(desc * 0.5)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    if hl:
        d.rounded_rectangle([0, 0, w - 1, h - 1], radius=int(h * 0.22), fill=hl[0])
        fill = hl[1]
    d.text((pad - l, pad - t), txt, font=font, fill=fill)
    _cache[key] = im
    return im

def paste(canvas, spr, cx, cy, scale=1.0, alpha=1.0, rot=0.0):
    if alpha <= 0.01 or scale <= 0.01: return
    s = spr
    if abs(scale - 1) > 1e-3:
        s = s.resize((max(1, int(s.width * scale)), max(1, int(s.height * scale))), Image.BICUBIC)
    if rot: s = s.rotate(rot, resample=Image.BICUBIC, expand=True)
    if alpha < 0.999:
        a = s.getchannel("A").point(lambda v: int(v * alpha)); s = s.copy(); s.putalpha(a)
    canvas.alpha_composite(s, (int(cx - s.width / 2), int(cy - s.height / 2)))

def pop(canvas, spr, cx, cy, t0, t, dur=0.35, out_t=None):
    """Aparece con rebote en t0; se va (escala y fundido) en out_t."""
    k = (t - t0) / dur
    if k <= 0: return
    sc, al = 0.55 + 0.45 * back(k), clamp(k * 2.5)
    if out_t is not None and t > out_t:
        q = ease_in((t - out_t) / 0.25); sc *= 1 - 0.15 * q; al *= 1 - q
    paste(canvas, spr, cx, cy, sc, al)

def line(canvas, parts, cy, t, starts, out_t=None, gap=14):
    """Frase centrada, palabra por palabra. parts=[(sprite)], starts=[t]."""
    widths = [p.width for p in parts]
    total = sum(widths) + gap * (len(parts) - 1)
    x = W / 2 - total / 2
    for p, t0 in zip(parts, starts):
        pop(canvas, p, x + p.width / 2, cy, t0, t, out_t=out_t)
        x += p.width + gap

def words(txt, font, fill=INK):
    return [text_sprite(w, font, fill) for w in txt.split()]

# ---------- piezas fijas ----------
f_big = F(BLACK, 110)
f_mid = F(BLACK, 78)
f_sm = F(BOLD, 44)
f_xs = F(SEMI, 34)

def make_notif():
    w, h = 1060, 300
    im = Image.new("RGBA", (w + 60, h + 60), (0, 0, 0, 0))
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(sh).rounded_rectangle([30, 42, w + 30, h + 42], 36, fill=(60, 30, 120, 70))
    im.alpha_composite(sh.filter(ImageFilter.GaussianBlur(16)))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([30, 30, w + 30, h + 30], 36, fill=(255, 255, 255))
    d.rounded_rectangle([30, 30, 44, h + 30], 7, fill=RED)
    cx, cy = 150, 30 + h // 2
    d.ellipse([cx - 62, cy - 62, cx + 62, cy + 62], fill=RED)
    d.line([cx - 26, cy - 26, cx + 26, cy + 26], fill="white", width=16)
    d.line([cx - 26, cy + 26, cx + 26, cy - 26], fill="white", width=16)
    d.text((250, 85), "Tu canal ya no puede", font=F(BLACK, 54), fill=INK)
    d.text((250, 150), "ganar dinero", font=F(BLACK, 54), fill=RED)
    d.text((250, 235), "Motivo: contenido repetitivo", font=F(SEMI, 38), fill=GRAY)
    return im

def make_card(color, icon=(255, 255, 255), s=1.0):
    w, h = int(120 * s), int(68 * s)
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], int(12 * s), fill=color)
    cx, cy, r = w / 2, h / 2, 15 * s
    d.polygon([(cx - r * 0.6, cy - r), (cx - r * 0.6, cy + r), (cx + r, cy)], fill=icon)
    return im

def make_stamp(txt, color):
    f = F(BLACK, 230)
    l, t, r, b = f.getbbox(txt)
    w, h = r - l + 120, b - t + 90
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([8, 8, w - 8, h - 8], 40, outline=color, width=16)
    d.text((60 - l, 45 - t), txt, font=f, fill=color)
    return im

def make_chapter():
    w, h = 820, 300
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 34, fill=INK)
    d.text((60, 52), "PARTE 1", font=F(BLACK, 120), fill="white")
    pw = F(BLACK, 120).getbbox("PARTE 1")[2]
    d.text((60 + pw + 24, 112), "de 3", font=F(BOLD, 46), fill=CYA)
    d.text((62, 210), "Lo que dice la regla", font=F(BOLD, 46), fill=(220, 212, 245))
    return im

def make_logo():
    f = F(BLACK, 34)
    a = text_sprite("ANIMA CON ", f, INK, pad=0)
    b = text_sprite("IA", f, PUR, pad=0)
    im = Image.new("RGBA", (a.width + b.width + 60, max(a.height, b.height) + 24), (0, 0, 0, 0))
    d = ImageDraw.Draw(im)
    d.ellipse([0, im.height / 2 - 14, 28, im.height / 2 + 14], fill=CYA)
    im.alpha_composite(a, (44, 12)); im.alpha_composite(b, (44 + a.width, 12))
    return im

NOTIF = make_notif()
STAMP_NO = make_stamp("NO", CYA)
CHAPTER = make_chapter()
LOGO = make_logo()
CARD = make_card((206, 198, 228))
CARD_RED = make_card((240, 170, 178))
CARD_HERO = make_card(PUR, s=2.3)

# ---------- fondo ----------
def background(t):
    im = Image.new("RGBA", (W, H), BG + (255,))
    d = ImageDraw.Draw(im)
    # puntitos que se mueven lento (textura sutil)
    off = (t * 18) % 60
    for y in range(-60, H + 60, 60):
        for x in range(-60, W + 60, 60):
            d.ellipse([x + off - 2, y + off * 0.5 - 2, x + off + 2, y + off * 0.5 + 2], fill=(226, 220, 242))
    return im

# ---------- escenas ----------
E = []  # eventos de sonido (t, tipo)
def ev(t, k): E.append((t, k))

# Escena 1: 0.2–4.0
S1a = words("En noviembre,", f_mid)
S1b = words("muchos canales con IA", f_mid)
S1c = [text_sprite("perdieron", f_big), text_sprite("su", f_big),
       text_sprite("dinero", f_big, hl=(PUR, (255, 255, 255)))]
s1a = [0.25, 0.5]; s1b = [1.0, 1.2, 1.4, 1.6]; s1c = [2.1, 2.35, 2.6]
for x in s1a + s1b + s1c: ev(x, "tick")
ev(2.6, "pop")

# Escena 2: 4.0–8.0
ev(4.15, "whoosh"); ev(5.1, "error")
S2t = words("Y casi todos tenían algo en común…", f_sm, GRAY)
ev(6.3, "tick")

# Escena 3: 8.0–11.6
S3 = [text_sprite("¿YouTube", f_big), text_sprite("castiga", f_big), text_sprite("la", f_big),
      text_sprite("IA?", f_big, hl=(CYA, INK))]
s3 = [8.2, 8.45, 8.7, 8.95]
for x in s3: ev(x, "tick")
ev(10.0, "stamp")

# Escena 4: 11.6–16.0
S4a = words("Castiga los videos", f_mid)
S4b = [text_sprite("hechos", f_mid), text_sprite("en serie", f_mid, hl=(RED, (255, 255, 255)))]
s4a = [11.75, 11.95, 12.15]; s4b = [12.4, 12.65]
for x in s4a + s4b: ev(x, "tick")
ev(12.9, "swell"); ev(14.6, "pop")
S4c = text_sprite("El tuyo tiene que ser distinto", f_sm, PUR)
GCOLS, GROWS = 12, 5

# Escena 5: 16.0–20.0
ev(16.1, "whoosh"); ev(16.5, "boom")
S5 = text_sprite("Quédate: al final te cuento mi error", f_sm, GRAY)

def out_fade(t, t_out):  # factor de salida de escena
    return 1 - ease_in((t - t_out) / 0.3) if t > t_out else 1.0

def frame(t):
    im = background(t)
    # ---- 1
    if t < 4.3:
        line(im, S1a, 330, t, s1a, out_t=3.85)
        line(im, S1b, 470, t, s1b, out_t=3.85)
        line(im, S1c, 660, t, s1c, out_t=3.85)
    # ---- 2
    if 4.0 <= t < 8.3:
        k = ease_out((t - 4.1) / 0.5)
        x = W / 2 + (1 - k) * 1300
        shake = 0
        if 5.1 < t < 5.5: shake = math.sin((t - 5.1) * 70) * 14 * (1 - (t - 5.1) / 0.4)
        al = out_fade(t, 7.75)
        paste(im, NOTIF, x + shake, 470, 1.0, al)
        pop(im, S2t[0], 0, 0, 99, t)  # no-op (mantiene lista)
        line(im, S2t, 820, t, [6.3 + i * 0.08 for i in range(len(S2t))], out_t=7.75)
    # ---- 3
    if 8.0 <= t < 11.9:
        dy = -120 * ease_out((t - 9.85) / 0.3) if t > 9.85 else 0
        line(im, S3, 470 + dy, t, s3, out_t=11.4)
        if t > 10.0:
            k = (t - 10.0) / 0.28
            sc = 2.2 - 1.2 * ease_out(k)
            al = clamp(k * 3) * out_fade(t, 11.4)
            paste(im, STAMP_NO, W / 2, 700, sc, al, rot=-8)
    # ---- 4
    if 11.6 <= t < 16.3:
        al_out = out_fade(t, 15.75)
        line(im, S4a, 150, t, s4a, out_t=15.75)
        line(im, S4b, 270, t, s4b, out_t=15.75)
        cw, ch, gx, gy = CARD.width, CARD.height, 22, 20
        tot_w = GCOLS * cw + (GCOLS - 1) * gx
        x0 = W / 2 - tot_w / 2 + cw / 2
        y0 = 430
        for r in range(GROWS):
            for c in range(GCOLS):
                if (r, c) == (2, 5) and t > 14.6: continue
                td = 12.9 + (c + r) * 0.045
                spr = CARD_RED if t > 13.9 + (c * 0.02 + r * 0.03) else CARD
                k = (t - td) / 0.3
                if k <= 0: continue
                paste(im, spr, x0 + c * (cw + gx), y0 + r * (ch + gy),
                      (0.5 + 0.5 * back(k)), clamp(k * 3) * al_out)
        if t > 14.6:
            k = (t - 14.6) / 0.4
            cx, cy = x0 + 5 * (cw + gx) + (cw + gx) / 2, y0 + 2 * (ch + gy)
            paste(im, CARD_HERO, cx, cy, 0.4 + 0.6 * back(k), clamp(k * 3) * al_out)
            pop(im, S4c, W / 2, 985, 14.85, t, out_t=15.75)
    # ---- 5
    if t >= 16.0:
        k = ease_out((t - 16.1) / 0.45)
        paste(im, CHAPTER, W / 2, 470 + (1 - k) * 600, 1.0, clamp((t - 16.1) * 4))
        if t > 16.5 and t < 16.9:  # destello
            g = 1 - (t - 16.5) / 0.4
            ov = Image.new("RGBA", (W, H), (255, 255, 255, int(70 * g)))
            im.alpha_composite(ov)
        pop(im, S5, W / 2, 800, 17.3, t)
    # logo fijo
    paste(im, LOGO, W - LOGO.width / 2 - 40, H - LOGO.height / 2 - 30, 1.0, 0.85)
    # barra de progreso fina
    d = ImageDraw.Draw(im)
    d.rectangle([0, H - 8, int(W * t / DUR), H], fill=PUR)
    return im.convert("RGB")

# ---------- sonido ----------
SR = 48000
def tone(f, d, amp=0.3, decay=8.0):
    n = int(SR * d); tt = np.arange(n) / SR
    return amp * np.sin(2 * np.pi * f * tt) * np.exp(-decay * tt)

def noise(d, amp, lo=0.0):
    n = int(SR * d); x = np.random.randn(n)
    x = np.convolve(x, np.ones(8) / 8, "same") if lo else x
    return amp * x

def sfx(k):
    if k == "tick": return tone(1800, 0.06, 0.12, 60) + tone(900, 0.06, 0.08, 50)
    if k == "pop":
        n = int(SR * 0.18); tt = np.arange(n) / SR
        f = 500 + 900 * np.exp(-tt * 30)
        return 0.35 * np.sin(2 * np.pi * np.cumsum(f) / SR) * np.exp(-tt * 18)
    if k == "whoosh":
        n = int(SR * 0.5); tt = np.arange(n) / SR
        env = np.sin(np.pi * tt / 0.5) ** 2
        x = np.random.randn(n); x = np.convolve(x, np.ones(30) / 30, "same")
        return 0.5 * x * env
    if k == "error":
        return np.concatenate([tone(330, 0.16, 0.3, 6), tone(247, 0.3, 0.3, 5)])
    if k == "stamp":
        n = int(SR * 0.35); tt = np.arange(n) / SR
        return 0.6 * np.sin(2 * np.pi * 70 * tt) * np.exp(-tt * 14) + noise(0.35, 0.18, 1) * np.exp(-tt * 25)
    if k == "swell":
        n = int(SR * 1.6); tt = np.arange(n) / SR
        x = np.random.randn(n); x = np.convolve(x, np.ones(60) / 60, "same")
        return 0.35 * x * (tt / 1.6) ** 2
    if k == "boom":
        n = int(SR * 0.9); tt = np.arange(n) / SR
        return 0.7 * np.sin(2 * np.pi * (55 + 40 * np.exp(-tt * 10)) * tt) * np.exp(-tt * 5)
    return np.zeros(1)

def music():
    n = int(SR * DUR); tt = np.arange(n) / SR
    out = np.zeros(n)
    beat = 60 / 100
    chords = [(220.0, 261.6, 329.6), (174.6, 220.0, 261.6), (196.0, 246.9, 293.7), (164.8, 207.7, 246.9)]
    for i, ch in enumerate(chords * 3):
        t0 = i * beat * 4
        if t0 >= DUR: break
        s = int(t0 * SR); e = min(n, int((t0 + beat * 4) * SR))
        seg = tt[s:e] - t0
        env = np.minimum(1, seg / 0.3) * np.minimum(1, (beat * 4 - seg) / 0.3)
        for f in ch:
            out[s:e] += 0.05 * np.sin(2 * np.pi * f * seg) * env
            out[s:e] += 0.02 * np.sin(2 * np.pi * f * 2 * seg) * env
    # pulso suave (bombo + hi-hat)
    for b in np.arange(0, DUR, beat):
        s = int(b * SR); k = tone(60, 0.25, 0.25, 18); e = min(n, s + len(k)); out[s:e] += k[:e - s]
        hs = int((b + beat / 2) * SR)
        h = noise(0.04, 0.03) * np.exp(-np.arange(int(SR * 0.04)) / SR * 90)
        e = min(n, hs + len(h)); out[hs:e] += h[:e - hs]
    return out

def make_audio(path):
    n = int(SR * DUR); mix = music()
    for t, k in E:
        s = sfx(k); i = int(t * SR); e = min(n, i + len(s)); mix[i:e] += s[:e - i]
    fade = int(SR * 0.6); mix[-fade:] *= np.linspace(1, 0, fade)
    mix = mix / (np.abs(mix).max() + 1e-9) * 0.8
    pcm = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

if __name__ == "__main__":
    import sys
    np.random.seed(3)
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for t in [1.5, 3.0, 5.5, 7.0, 9.2, 10.6, 13.0, 15.2, 18.5]:
            frame(t).save(os.path.join(OUT, f"still_{t:05.2f}.jpg"), quality=85)
        sys.exit()
    wav = os.path.join(OUT, "audio.wav"); make_audio(wav)
    mp4 = os.path.join(OUT, "prueba_20s.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24",
                          "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-i", wav,
                          "-c:v", "libx264", "-preset", "medium", "-crf", "20", "-pix_fmt", "yuv420p",
                          "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-15:TP=-1.5",
                          "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait()
    print("ok", mp4)
