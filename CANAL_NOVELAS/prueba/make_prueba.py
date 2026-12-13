"""Prueba de ~26 s de "Segunda Oportunidad", cap. 1. Horizontal 1920x1080.
Usa: estacion.png, clip_estacion.mp4, clip_abrazo.mp4, ../marca/escena.png, voz.mp3
Uso: PY make_prueba.py [stills]
"""
import math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter, ImageEnhance

HERE = os.path.dirname(os.path.abspath(__file__))
MARCA = os.path.join(HERE, "..", "marca")
W, H, FPS = 1920, 1080, 30
DUR = 26.0
N = int(DUR * FPS)
PF = os.path.join(MARCA, "fonts", "Playfair.ttf")
GOLD = (244, 196, 98)
CREAM = (255, 246, 228)
INTER = "/usr/share/fonts/opentype/inter/Inter-SemiBold.otf"

def font(path, size, var=None):
    f = ImageFont.truetype(path, size)
    if var: f.set_variation_by_name(var)
    return f

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)

def read_clip(path, speed=1.0):
    """Devuelve lista de cuadros RGB 1920x1080 a 30 fps (speed<1 = más lento)."""
    vf = f"setpts={1/speed:.4f}*PTS,fps={FPS},scale={W}:{H}:flags=lanczos,eq=contrast=1.04:saturation=1.05"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    n = len(raw) // (W * H * 3)
    return [Image.frombuffer("RGB", (W, H), raw[i * W * H * 3:(i + 1) * W * H * 3]) for i in range(n)]

def kb(img, t, a, b):
    """Ken Burns: interpola el recorte a=(cx,cy,w) -> b en t∈[0,1] (coordenadas relativas)."""
    k = ease(t)
    cx = a[0] + (b[0] - a[0]) * k; cy = a[1] + (b[1] - a[1]) * k; cw = a[2] + (b[2] - a[2]) * k
    iw, ih = img.size
    w = cw * iw; h = w * H / W
    x0 = clamp(cx * iw - w / 2, 0, iw - w); y0 = clamp(cy * ih - h / 2, 0, ih - h)
    return img.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))

EST = Image.open(os.path.join(HERE, "estacion.png")).convert("RGB")
ESC = Image.open(os.path.join(MARCA, "escena.png")).convert("RGB")
C_EST = read_clip(os.path.join(HERE, "clip_estacion.mp4"))
C_ABR = read_clip(os.path.join(HERE, "clip_abrazo.mp4"), speed=0.82)

# subtítulos (tiempos de la voz)
SUBS = [(0.08, 3.6, "Esa noche, Julián tenía diecisiete años,"),
        (3.68, 7.2, "una mochila mojada… y cero soles en el celular."),
        (7.84, 12.8, "Seis años de sacrificio de su madre, perdidos en una sola tarde."),
        (13.3, 16.1, "Pero esa misma noche… una mariposa dorada"),
        (16.1, 19.3, "le iba a dar algo que creía perdido para siempre:"),
        (19.4, 21.5, "una segunda oportunidad.")]
F_SUB = font(PF, 46, "Medium")

def subtitle(im, t):
    for a, b, txt in SUBS:
        if a <= t < b:
            al = clamp((t - a) / 0.2) * clamp((b - t) / 0.2)
            lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            d.text((W / 2, 975), txt, font=F_SUB, fill=(0, 0, 0, int(200 * al)), anchor="mm")
            lay = lay.filter(ImageFilter.GaussianBlur(5))
            ImageDraw.Draw(lay).text((W / 2, 972), txt, font=F_SUB, fill=CREAM + (int(255 * al),), anchor="mm")
            im.alpha_composite(lay)

def letterbox(im):
    d = ImageDraw.Draw(im)
    bar = 70
    d.rectangle([0, 0, W, bar], fill=(0, 0, 0)); d.rectangle([0, H - bar, W, H], fill=(0, 0, 0))

def title_card(t):
    im = Image.new("RGBA", (W, H), (10, 6, 14, 255))
    # brillo dorado que respira
    glow = Image.new("RGBA", (W, H), (0, 0, 0, 0))
    r = 260 + 30 * math.sin(t * 2.2)
    ImageDraw.Draw(glow).ellipse([W / 2 - r, 330 - r * 0.6, W / 2 + r, 330 + r * 0.6], fill=(244, 180, 70, 70))
    im.alpha_composite(glow.filter(ImageFilter.GaussianBlur(90)))
    # mariposa recortada de la escena
    bf = np.asarray(ESC.crop((1805, 150, 1995, 340)).resize((240, 240), Image.LANCZOS), dtype=np.float32)
    yy, xx = np.mgrid[0:240, 0:240]
    rad = np.clip(1 - np.hypot(xx - 120, yy - 120) / 115, 0, 1) ** 1.5
    lum = bf.mean(axis=2, keepdims=True)
    bf = bf * np.clip((lum - 60) / 120, 0, 1) * rad[..., None] * clamp(t / 0.8)  # solo lo brillante (la mariposa)
    arr = np.asarray(im.convert("RGB"), dtype=np.float32)
    y0 = int(215 + 8 * math.sin(t * 3)); x0 = W // 2 - 120
    arr[y0:y0 + 240, x0:x0 + 240] = np.clip(arr[y0:y0 + 240, x0:x0 + 240] + bf, 0, 255)
    im = Image.fromarray(arr.astype(np.uint8)).convert("RGBA")
    lay = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
    a1, a2 = clamp((t - 0.5) / 0.8), clamp((t - 1.4) / 0.8)
    d.text((W / 2, 545), "Segunda", font=font(PF, 92, "SemiBold"), fill=CREAM + (int(255 * a1),), anchor="mm")
    d.text((W / 2, 660), "OPORTUNIDAD", font=font(PF, 150, "Black"), fill=GOLD + (int(255 * a1),), anchor="mm")
    d.line([W / 2 - 330, 765, W / 2 + 330, 765], fill=GOLD + (int(200 * a2),), width=3)
    d.text((W / 2, 820), "Capítulo 1  ·  El dinero de mamá", font=font(PF, 52, "Medium"), fill=CREAM + (int(255 * a2),), anchor="mm")
    im.alpha_composite(lay)
    return im

def frame(t):
    # 0–5 clip estación · 5–8.6 cara · 8.6–13.1 mariposa · 13.1–19.2 abrazo (lento) · 19.2–21.8 escena amplia · 21.8–26 título
    if t < 5.0:
        im = C_EST[min(len(C_EST) - 1, int(t * FPS))]
    elif t < 8.6:
        im = kb(EST, (t - 5.0) / 3.6, (0.60, 0.30, 0.42), (0.61, 0.29, 0.34))
    elif t < 13.1:
        im = kb(EST, (t - 8.6) / 4.5, (0.78, 0.78, 0.30), (0.81, 0.82, 0.18))
    elif t < 19.2:
        im = C_ABR[min(len(C_ABR) - 1, int((t - 13.1) * FPS))]
    elif t < 21.8:
        im = kb(ESC, (t - 19.2) / 2.6, (0.6, 0.45, 0.62), (0.55, 0.5, 0.95))
    else:
        im = None
    if im is not None:
        im = im.convert("RGBA")
        # fundidos cortos en los cambios de plano
        for c in (5.0, 8.6, 13.1, 19.2):
            if abs(t - c) < 0.25:
                k = 1 - abs(t - c) / 0.25
                im = Image.blend(im, Image.new("RGBA", (W, H), (0, 0, 0, 255)), 0.55 * k)
        if t > 21.3:  # a negro antes del título
            im = Image.blend(im, Image.new("RGBA", (W, H), (0, 0, 0, 255)), clamp((t - 21.3) / 0.5))
        letterbox(im)
        subtitle(im, t)
    else:
        im = title_card(t - 21.8)
    if t < 0.6:
        im = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), im, t / 0.6)
    if t > DUR - 0.6:
        im = Image.blend(im, Image.new("RGBA", (W, H), (0, 0, 0, 255)), (t - (DUR - 0.6)) / 0.6)
    return im.convert("RGB")

# ---------- sonido ----------
SR = 48000
def piano(f, d, amp):
    n = int(SR * d); tt = np.arange(n) / SR
    x = sum((0.6 / k) * np.sin(2 * np.pi * f * k * tt) for k in (1, 2, 3, 4))
    env = np.minimum(1, tt / 0.01) * np.exp(-tt * 1.6)
    return amp * x * env

def music():
    n = int(SR * DUR); out = np.zeros(n)
    A3, C4, E4, F3, A4, G3, B3, D4, G4, C5, E5, F4 = 220, 261.6, 329.6, 174.6, 440, 196, 246.9, 293.7, 392, 523.3, 659.3, 349.2
    prog = [(A3, [A3, C4, E4, A4]), (F3, [F3, A3, C4, F4]), (130.8, [C4, E4, G4, C5]), (G3, [G3, B3, D4, G4])]
    beat = 0.5; t = 0.3; i = 0
    while t < 21.5:
        root, arp = prog[(i // 8) % 4]
        if i % 8 == 0:
            s = piano(root / 2, 4.0, 0.22); a = int(t * SR); e = min(n, a + len(s)); out[a:e] += s[:e - a]
        note = arp[i % 4]
        s = piano(note, 2.0, 0.09); a = int(t * SR); e = min(n, a + len(s)); out[a:e] += s[:e - a]
        t += beat; i += 1
    # cuerdas suaves (pad) desde el abrazo
    tt = np.arange(n) / SR
    pad = sum(np.sin(2 * np.pi * f * tt + k) for k, f in enumerate([220, 261.6, 329.6, 440]))
    env = np.clip((tt - 12.5) / 2.5, 0, 1) * np.clip((22.5 - tt) / 1.0, 0, 1)
    out += 0.025 * pad * env
    # golpe + acorde final del título
    for f in (130.8, 196, 261.6, 329.6, 392):
        s = piano(f, 4.5, 0.12); a = int(21.9 * SR); e = min(n, a + len(s)); out[a:e] += s[:e - a]
    boom = 0.5 * np.sin(2 * np.pi * 50 * tt[:int(SR * 1.5)]) * np.exp(-tt[:int(SR * 1.5)] * 3)
    a = int(21.85 * SR); out[a:a + len(boom)] += boom[:n - a]
    # lluvia en la estación
    rng = np.random.default_rng(1)
    rain = rng.standard_normal(n); rain = np.convolve(rain, np.ones(6) / 6, "same")
    renv = np.clip((13.3 - tt) / 0.8, 0, 1)
    out += 0.06 * rain * renv
    return out

def make_audio(path):
    n = int(SR * DUR)
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", os.path.join(HERE, "voz.mp3"), "-ac", "1", "-ar", str(SR),
                          "-f", "s16le", "-"], capture_output=True, check=True).stdout
    v = np.frombuffer(raw, np.int16).astype(np.float64) / 32768
    mix = music() * 0.55
    off = int(0.3 * SR); e = min(n, off + len(v)); mix[off:e] += v[:e - off] * 1.0
    fade = int(SR * 0.6); mix[-fade:] *= np.linspace(1, 0, fade)
    mix = mix / (np.abs(mix).max() + 1e-9) * 0.85
    pcm = (np.stack([mix, mix], 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for t in [2.5, 6.5, 11.0, 15.0, 20.5, 24.5]:
            frame(t).save(os.path.join(HERE, f"still_{t:05.2f}.jpg"), quality=85)
        sys.exit()
    wav = os.path.join(HERE, "audio.wav"); make_audio(wav)
    mp4 = os.path.join(HERE, "segunda_oportunidad_prueba.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-15:TP=-1.5",
                          "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print("ok", mp4)
