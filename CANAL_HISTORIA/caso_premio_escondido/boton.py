"""Boton de mitad del video: baja desde arriba, una mano lo toca, cambia de texto y suena la campanita.
capa(t, red) -> imagen RGBA 1080x1920 (t en segundos, dura 4.6). campana() -> audio 48 kHz. python3 boton.py = muestra"""
import math, os, subprocess, wave, sys
import numpy as np
from PIL import Image, ImageDraw, ImageFont
FB = os.path.join(os.path.dirname(os.path.realpath(__file__)), "..", "_fuentes", "Montserrat-Black.ttf")
W, H, Y, TOQUE, DUR = 1080, 1920, 330, 1.7, 4.6
R = {"youtube": ("SUSCRÍBETE", "SUSCRITO", (214, 20, 30)), "facebook": ("+ SÍGUEME", "SIGUIENDO", (24, 104, 242))}
def rebote(x): x = min(1, max(0, x)); return 1 + 2.2 * (x - 1) ** 3 + 1.2 * (x - 1) ** 2
def camp(ang, s=2):
    n = 150 * s; im = Image.new("RGBA", (n, n)); d = ImageDraw.Draw(im); c, o, y = n / 2, (30, 18, 8), (255, 205, 40)
    p = [(c + math.copysign(1, u) * n * (.13 + .2 * abs(u) ** 3), n * (.2 + .5 * abs(u))) for u in np.linspace(-1, -.001, 24)]
    p += [(n - a, b) for a, b in reversed(p)]
    d.ellipse((c - n * .08, n * .7, c + n * .08, n * .86), fill=y, outline=o, width=4 * s)
    d.ellipse((c - n * .05, n * .08, c + n * .05, n * .2), fill=y, outline=o, width=4 * s)
    d.polygon(p, fill=y); d.line(p + [p[0]], fill=o, width=5 * s, joint="curve")
    d.rounded_rectangle((n * .14, n * .66, n * .86, n * .76), n * .05, fill=y, outline=o, width=4 * s)
    return im.rotate(ang, Image.BICUBIC, center=(c, n * .12)).resize((150, 150), Image.LANCZOS)
def mano(s=2):
    im = Image.new("RGBA", (170 * s, 210 * s)); f, o = (255, 219, 172), (30, 18, 8)
    cajas = [(40, 8, 72, 130, 16), (74, 72, 102, 140, 14), (102, 78, 128, 140, 13), (127, 88, 150, 142, 11), (40, 104, 150, 192, 30), (12, 112, 62, 142, 15)]
    d = ImageDraw.Draw(im)
    for a, b, c, e, r in cajas: d.rounded_rectangle([v * s for v in (a - 5, b - 5, c + 5, e + 5)], (r + 5) * s, fill=o)
    for a, b, c, e, r in cajas: d.rounded_rectangle([v * s for v in (a, b, c, e)], r * s, fill=f)
    for x in (73, 102, 127): d.line([(x * s, 92 * s), (x * s, 128 * s)], fill=o, width=4 * s)
    return im.rotate(20, Image.BICUBIC).resize((170, 210), Image.LANCZOS)
MANO = mano()
def capa(t, red):
    a, b, col = R[red]; im = Image.new("RGBA", (W, H)); hecho = t >= TOQUE
    y = -200 + (Y + 200) * rebote(t / .5); y -= max(0, (t - DUR + .4) / .4) ** 2 * 560
    k = 1 - .1 * max(0, 1 - abs(t - TOQUE) / .12) + (.03 * math.sin(t * 7) if not hecho else 0)
    w, h = 690, 170; b1 = Image.new("RGBA", (w + 60, h + 60)); d = ImageDraw.Draw(b1)
    d.rounded_rectangle((36, 42, w + 36, h + 42), 60, fill=(0, 0, 0, 130))
    d.rounded_rectangle((30, 30, w + 30, h + 30), 60, fill=(92, 98, 108) if hecho else col, outline="white", width=9)
    tx = b if hecho else a; n = 84
    while ImageFont.truetype(FB, n).getlength(tx) > w - 210: n -= 2
    d.text((30 + (w - 130) / 2, 30 + h / 2), tx, font=ImageFont.truetype(FB, n), anchor="mm", fill="white")
    q = t - TOQUE; c = camp(26 * math.sin(q * 24) * math.exp(-q * 1.5) if q > 0 else 0); b1.alpha_composite(c, (w - 135, 42))
    b1 = b1.resize((int(b1.width * k), int(b1.height * k)), Image.LANCZOS)
    x0, y0 = (W - b1.width) // 2, int(y - b1.height / 2)
    if 0 < q < .7:
        d = ImageDraw.Draw(im); cx, cy, al = 800, y, int(255 * (1 - q / .7))
        for i in range(10):
            g = i * math.pi / 5; r1, r2 = 130 + q * 130, 165 + q * 190
            d.line((cx + r1 * math.cos(g), cy + r1 * math.sin(g) * .8, cx + r2 * math.cos(g), cy + r2 * math.sin(g) * .8), fill=(255, 220, 80, al), width=9)
    im.alpha_composite(b1, (x0, max(0, y0)), (0, max(0, -y0))) if y0 > -b1.height else None
    if .8 < t < 2.7:
        e = rebote((t - .8) / .7) if t < 1.6 else 1; s = max(0, (t - 2.2) / .5) ** 2
        ab = 22 * max(0, 1 - abs(t - TOQUE) / .15); m = MANO.resize((int(170 * 1.15), int(210 * 1.15)), Image.LANCZOS)
        im.paste(m, (int(470 + 420 * (1 - e) + 700 * s), int(y + 22 + 420 * (1 - e) + 500 * s - ab + 14)), m)
    return im
def campana(sr=48000):
    n = int(DUR * sr); o = np.zeros(n)
    for ti, g in ((TOQUE, 1), (TOQUE + .17, .75), (TOQUE + .34, .5)):
        i = int(ti * sr); t = np.arange(n - i) / sr
        for f, a, c in ((1760, 1, 3.2), (3530, .5, 5), (5290, .28, 8), (7400, .14, 12)): o[i:] += g * a * np.sin(2 * np.pi * f * t) * np.exp(-c * t) * np.minimum(1, t * 900)
    i = int((TOQUE - .02) * sr); t = np.arange(2400) / sr; o[i:i + 2400] += 1.2 * np.sin(2 * np.pi * 190 * t) * np.exp(-90 * t)
    return o / np.abs(o).max() * .5
if __name__ == "__main__":
    S = sys.argv[1]; sr = 48000; a = np.tile(campana(), 2)
    with wave.open(S + "/b.wav", "wb") as w: w.setnchannels(1); w.setsampwidth(2); w.setframerate(sr); w.writeframes((a * 32767).astype("<i2").tobytes())
    F = Image.open("img/mA.png").convert("RGB")
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "720x1280", "-r", "30", "-i", "-", "-i", S + "/b.wav", "-c:v", "libx264", "-crf", "19", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "160k", "-shortest", "-movflags", "+faststart", S + "/muestra_boton.mp4"], stdin=subprocess.PIPE)
    f = ImageFont.truetype(FB, 34)
    for r in ("youtube", "facebook"):
        for i in range(int(DUR * 30)):
            z = 1 + .05 * i / (DUR * 30); g = F.resize((int(720 * z), int(1280 * z)), Image.BILINEAR); g = g.crop(((g.width - 720) // 2, (g.height - 1280) // 2, (g.width - 720) // 2 + 720, (g.height - 1280) // 2 + 1280)).convert("RGBA")
            g.alpha_composite(capa(i / 30, r).resize((720, 1280), Image.BILINEAR)); d = ImageDraw.Draw(g)
            d.text((360, 1215), "VERSIÓN YOUTUBE" if r == "youtube" else "FACEBOOK · TIKTOK · INSTAGRAM", font=f, anchor="mm", fill="white", stroke_width=4, stroke_fill="black")
            p.stdin.write(g.convert("RGB").tobytes())
    p.stdin.close(); p.wait()
