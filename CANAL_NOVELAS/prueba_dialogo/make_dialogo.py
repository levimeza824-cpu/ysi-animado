"""Prueba de diálogo de "Segunda Oportunidad": Ernesto entra caminando, ve la lata vacía y habla con Carmen.
Usa: clip_entra.mp4 (Seedance mini), clip_dialogo.mp4 (Intone, con voces), entra.png
Uso: PY make_dialogo.py
"""
import math, os, subprocess, sys, wave
import numpy as np
from PIL import Image, ImageDraw, ImageFont, ImageFilter

HERE = os.path.dirname(os.path.abspath(__file__))
MARCA = os.path.join(HERE, "..", "marca")
sys.path.insert(0, os.path.join(HERE, "..", "prueba"))
W, H, FPS = 1920, 1080, 30
PF = os.path.join(MARCA, "fonts", "Playfair.ttf")
GOLD = (244, 196, 98); CREAM = (255, 246, 228)
SR = 48000

def font(size, var):
    f = ImageFont.truetype(PF, size); f.set_variation_by_name(var); return f

def clamp(x, a=0.0, b=1.0): return max(a, min(b, x))
def ease(x): x = clamp(x); return x * x * (3 - 2 * x)

def read_clip(path):
    vf = f"fps={FPS},scale={W}:{H}:flags=lanczos,eq=contrast=1.04:saturation=1.05"
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-vf", vf, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"],
                         capture_output=True, check=True).stdout
    n = len(raw) // (W * H * 3)
    return [Image.frombuffer("RGB", (W, H), raw[i * W * H * 3:(i + 1) * W * H * 3]) for i in range(n)]

def read_audio(path):
    raw = subprocess.run(["ffmpeg", "-v", "error", "-i", path, "-ac", "1", "-ar", str(SR), "-f", "s16le", "-"],
                         capture_output=True).stdout
    return np.frombuffer(raw, np.int16).astype(np.float64) / 32768

def kb(img, t, a, b):
    k = ease(t)
    cx = a[0] + (b[0] - a[0]) * k; cy = a[1] + (b[1] - a[1]) * k; cw = a[2] + (b[2] - a[2]) * k
    iw, ih = img.size; w = cw * iw; h = w * H / W
    x0 = clamp(cx * iw - w / 2, 0, iw - w); y0 = clamp(cy * ih - h / 2, 0, ih - h)
    return img.resize((W, H), Image.LANCZOS, box=(x0, y0, x0 + w, y0 + h))

ENTRA = read_clip(os.path.join(HERE, "clip_entra.mp4"))
DIAL = read_clip(os.path.join(HERE, "clip_dialogo.mp4"))
DA = read_audio(os.path.join(HERE, "clip_dialogo.mp4"))
IMG = Image.open(os.path.join(HERE, "entra.png")).convert("RGB")

T_ENTRA = len(ENTRA) / FPS
T_LATA = 2.6
T0_DIAL = T_ENTRA + T_LATA
T_DIAL = len(DIAL) / FPS
T_END = 4.0
DUR = T0_DIAL + T_DIAL + T_END
N = int(DUR * FPS)

# subtítulos: tramos con voz dentro del clip de diálogo
env = np.convolve(np.abs(DA), np.ones(int(SR * 0.05)) / int(SR * 0.05), "same")
on = env > env.max() * 0.08
segs = []; i = 0
while i < len(on):
    if on[i]:
        j = i
        while j < len(on) and (on[j] or (j + int(SR * 0.6) < len(on) and on[j:j + int(SR * 0.6)].any())): j += 1
        if (j - i) / SR > 0.4: segs.append((i / SR, j / SR))
        i = j
    i += 1
LINES = ["—¿Fuiste tú, Julián?", "—Seis años, Julián… seis años."]
SUBS = [(T0_DIAL + a, T0_DIAL + b + 0.3, LINES[k]) for k, (a, b) in enumerate(segs[:2])]
print("tramos de voz:", segs)

F_SUB = font(48, "Medium")
def subtitle(im, t):
    for a, b, txt in SUBS:
        if a <= t < b:
            al = clamp((t - a) / 0.15) * clamp((b - t) / 0.2)
            lay = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(lay)
            d.text((W / 2, 975), txt, font=F_SUB, fill=(0, 0, 0, int(210 * al)), anchor="mm")
            lay = lay.filter(ImageFilter.GaussianBlur(5))
            ImageDraw.Draw(lay).text((W / 2, 972), txt, font=F_SUB, fill=CREAM + (int(255 * al),), anchor="mm")
            im.alpha_composite(lay)

def end_card(t):
    im = Image.new("RGBA", (W, H), (10, 6, 14, 255)); d = ImageDraw.Draw(im)
    a1, a2 = clamp((t - 0.3) / 0.8), clamp((t - 1.1) / 0.8)
    d.text((W / 2, 470), "Segunda", font=font(84, "SemiBold"), fill=CREAM + (int(255 * a1),), anchor="mm")
    d.text((W / 2, 580), "OPORTUNIDAD", font=font(140, "Black"), fill=GOLD + (int(255 * a1),), anchor="mm")
    d.text((W / 2, 720), "Capítulo 1 · Muy pronto", font=font(50, "Medium"), fill=CREAM + (int(255 * a2),), anchor="mm")
    return im

def frame(t):
    if t < T_ENTRA:
        im = ENTRA[min(len(ENTRA) - 1, int(t * FPS))]
    elif t < T0_DIAL:  # primer plano de la lata vacía
        im = kb(IMG, (t - T_ENTRA) / T_LATA, (0.64, 0.76, 0.42), (0.64, 0.77, 0.30))
    elif t < T0_DIAL + T_DIAL:
        im = DIAL[min(len(DIAL) - 1, int((t - T0_DIAL) * FPS))]
    else:
        return end_card(t - T0_DIAL - T_DIAL).convert("RGB")
    im = im.convert("RGBA")
    for c in (T_ENTRA, T0_DIAL):
        if abs(t - c) < 0.15:
            im = Image.blend(im, Image.new("RGBA", (W, H), (0, 0, 0, 255)), 0.5 * (1 - abs(t - c) / 0.15))
    if t > T0_DIAL + T_DIAL - 0.5:
        im = Image.blend(im, Image.new("RGBA", (W, H), (0, 0, 0, 255)), clamp((t - (T0_DIAL + T_DIAL - 0.5)) / 0.5))
    d = ImageDraw.Draw(im); d.rectangle([0, 0, W, 70], fill=(0, 0, 0)); d.rectangle([0, H - 70, W, H], fill=(0, 0, 0))
    subtitle(im, t)
    if t < 0.5: im = Image.blend(Image.new("RGBA", (W, H), (0, 0, 0, 255)), im, t / 0.5)
    return im.convert("RGB")

def make_audio(path):
    n = int(SR * DUR); tt = np.arange(n) / SR; out = np.zeros(n)
    # cuerdas graves de tensión (pad) + golpe en la lata
    for f, ph in ((110, 0), (130.8, 1), (164.8, 2)):
        out += 0.03 * np.sin(2 * np.pi * f * tt + ph) * (0.6 + 0.4 * np.sin(2 * np.pi * 0.25 * tt))
    env = np.clip(tt / 1.5, 0, 1) * np.clip((T0_DIAL + T_DIAL + 0.5 - tt) / 1.0, 0, 1) * np.where(
        (tt > T0_DIAL) & (tt < T0_DIAL + T_DIAL), 0.45, 1.0)
    out *= env
    a = int(T_ENTRA * SR); k = np.arange(int(SR * 1.6)) / SR
    hit = 0.5 * np.sin(2 * np.pi * 55 * k) * np.exp(-k * 3) + 0.08 * np.sin(2 * np.pi * 440 * k) * np.exp(-k * 2)
    out[a:a + len(hit)] += hit[:n - a]
    # pasos suaves en la entrada
    rng = np.random.default_rng(2)
    for s in np.arange(0.4, T_ENTRA - 0.3, 0.55):
        b = int(s * SR); m = int(SR * 0.08)
        out[b:b + m] += 0.12 * rng.standard_normal(m) * np.exp(-np.arange(m) / SR * 60)
    # diálogo
    a = int(T0_DIAL * SR); e = min(n, a + len(DA)); out[a:e] += DA[:e - a] * 1.6
    # acorde del título
    b = int((T0_DIAL + T_DIAL) * SR); k = np.arange(int(SR * 3.5)) / SR
    for f in (130.8, 196, 261.6, 329.6):
        ch = 0.06 * sum((0.6 / h) * np.sin(2 * np.pi * f * h * k) for h in (1, 2, 3)) * np.exp(-k * 1.2)
        e = min(n, b + len(ch)); out[b:e] += ch[:e - b]
    fade = int(SR * 0.6); out[-fade:] *= np.linspace(1, 0, fade)
    out = out / (np.abs(out).max() + 1e-9) * 0.85
    pcm = (np.stack([out, out], 1) * 32767).astype(np.int16)
    with wave.open(path, "wb") as w:
        w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes(pcm.tobytes())

if __name__ == "__main__":
    if len(sys.argv) > 1 and sys.argv[1] == "stills":
        for t in [2.0, T_ENTRA + 1.2, T0_DIAL + 1.0, T0_DIAL + T_DIAL * 0.7, DUR - 1.0]:
            frame(t).save(os.path.join(HERE, f"still_{t:05.2f}.jpg"), quality=85)
        sys.exit()
    wav = os.path.join(HERE, "audio.wav"); make_audio(wav)
    mp4 = os.path.join(HERE, "dialogo_prueba.mp4")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}",
                          "-r", str(FPS), "-i", "-", "-i", wav, "-c:v", "libx264", "-preset", "medium", "-crf", "18",
                          "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-af", "loudnorm=I=-15:TP=-1.5",
                          "-shortest", "-movflags", "+faststart", mp4], stdin=subprocess.PIPE)
    for i in range(N):
        p.stdin.write(frame(i / FPS).tobytes())
    p.stdin.close(); p.wait(); print("ok", mp4, round(DUR, 2))
