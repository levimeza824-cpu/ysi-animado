"""Memes de Fe Animada (8 s, 2 partes) con escenas de nuestras historias. SIN música: solo efectos
bonitos que llaman la atención (whoosh, brillitos, campana). Uso: python make_meme.py [nombre ...]"""
import os, sys, subprocess, numpy as np, wave
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); BIB = os.path.dirname(HERE)
FONT = os.path.join(BIB, "..", "ESPANOL", "centavo-short", "fonts", "ArchivoBlack-Regular.ttf")
OUT = os.path.join(HERE, "salida"); TMP = os.path.join(HERE, "tmp"); os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
W, H, TOP = 1080, 1920, 520
SR = 48000
# beats: (historia, clip, velocidad, duración, texto, resaltado)
MEMES = {
 "agua": [("agua", 19, 0.8, 3.2, "YO EL DOMINGO\nSALIENDO DE\nLA IGLESIA", None),
          ("agua", 21, 0.8, 4.8, "YO EL LUNES\nA LAS 7 AM", "A LAS 7 AM")],
 "zaqueo": [("zaqueo", 16, 0.8, 3.2, "YO SENTADO ATRÁS\nPARA QUE NADIE\nME VEA", None),
            ("zaqueo", 20, 0.8, 4.8, "EL PASTOR: \"QUE PASE\nA ORAR EL HERMANO\nDE ATRÁS\"", None)],
 "anunciacion": [("anunciacion", 16, 0.8, 3.2, "YO: \"SEÑOR,\nMÁNDAME UNA\nSEÑAL CHIQUITA\"", None),
                 ("anunciacion", 1, 0.8, 4.8, "LA SEÑAL:", "LA SEÑAL:")],
 "jose": [("jose", 23, 0.8, 3.2, "YO ORGANIZANDO\nEL VIAJE DE NAVIDAD\nA ÚLTIMA HORA", None),
          ("jose", 29, 0.8, 4.8, "TODOS\nLOS HOTELES:", "LOS HOTELES:")],
 "panes": [("panes", 15, 0.8, 3.2, "MI MAMÁ CON\nUNA OLLA DE ARROZ", None),
           ("panes", 22, 0.8, 4.8, "CUANDO LLEGAN\n15 PRIMOS\nSIN AVISAR", "15 PRIMOS")],
 "jairo": [("jairo", 1, 0.8, 3.2, "LA GENTE: \"ESO\nYA NO TIENE\nARREGLO\"", None),
           ("jairo", 2, 0.8, 4.8, "LA GENTE CUANDO\nDIOS LO ARREGLA", "DIOS LO ARREGLA")],
}

def caption(text, hi, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, TOP), fill=(255, 255, 255, 255))
    lines = text.split("\n"); px = 96
    while True:
        f = ImageFont.truetype(FONT, px)
        if max(d.textlength(l, font=f) for l in lines) <= 980 and len(lines) * px * 1.18 <= TOP - 70: break
        px -= 2
    lh = px * 1.18; y = (TOP - lh * len(lines)) / 2 + 8
    for l in lines:
        col = (230, 30, 35) if hi and l.strip() == hi else (15, 15, 15)
        d.text((W / 2, y + lh / 2), l, font=f, fill=col, anchor="mm"); y += lh
    d.text((W / 2, H - 70), "Fe Animada", font=ImageFont.truetype(FONT, 40), fill=(255, 255, 255), anchor="mm",
           stroke_width=5, stroke_fill=(0, 0, 0))
    im.save(path)

# ---------- efectos (no música) ----------
rng = np.random.default_rng(7)
def place(buf, x, at):
    i = int(at * SR); n = min(len(x), len(buf) - i)
    if n > 0: buf[i:i + n] += x[:n]
def lowpass(x, a):
    y = np.empty_like(x); s = 0.0
    for i, v in enumerate(x): s += a * (v - s); y[i] = s
    return y
def whoosh(d=0.6, up=True, v=0.5):
    n = int(SR * d); t = np.arange(n) / SR; x = rng.standard_normal(n)
    a = np.linspace(0.02, 0.35, n) if up else np.linspace(0.35, 0.02, n)
    y = np.empty(n); s = 0.0
    for i in range(n): s += a[i] * (x[i] - s); y[i] = s
    env = np.sin(np.pi * t / d) ** 2
    return v * y / (np.abs(y).max() + 1e-9) * env
def bell(f, d=2.5, v=0.3):
    t = np.arange(int(SR * d)) / SR; y = np.zeros_like(t)
    for r, a, k in [(1, 1, 2.2), (2.76, 0.5, 3.5), (5.4, 0.25, 5), (8.93, 0.12, 7)]:
        y += a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * k)
    return v * y * np.minimum(1, t / 0.003)
def sparkle(buf, at, d, dens=14, v=0.08):
    for _ in range(int(d * dens)):
        f = rng.uniform(2500, 6000); place(buf, bell(f, 0.5, v * rng.uniform(0.4, 1)), at + rng.uniform(0, d))
def sub(at, buf, v=0.5):
    t = np.arange(int(SR * 0.9)) / SR
    place(buf, v * np.sin(2 * np.pi * np.cumsum(70 * np.exp(-t * 3)) / SR) * np.exp(-t * 4), at)
def air(d, v=0.05):
    return v * lowpass(rng.standard_normal(int(SR * d)), 0.02) * 6

def audio(d1, total, path):
    buf = np.zeros(int(SR * total))
    place(buf, whoosh(0.5, False, 0.45), 0)                 # entrada
    place(buf, bell(1318, 1.5, 0.18), 0.12)                 # "ding" suave
    sparkle(buf, 0.15, 0.6, 10, 0.05)
    a = air(d1, 0.04); a *= np.minimum(1, np.arange(len(a)) / SR / 0.5); place(buf, a, 0)
    place(buf, whoosh(0.7, True, 0.55), d1 - 0.65)         # subida al chiste
    sub(d1, buf, 0.45)
    place(buf, bell(880, 3.5, 0.3), d1)                     # campana grande
    place(buf, bell(1760, 2.5, 0.12), d1 + 0.01)
    sparkle(buf, d1, 1.6, 18, 0.07)
    place(buf, bell(1175, 2.0, 0.08), total - 1.6)          # brillo final
    sparkle(buf, total - 1.6, 1.0, 8, 0.04)
    fade = np.ones_like(buf); k = int(SR * 0.4); fade[-k:] = np.linspace(1, 0, k); buf *= fade
    buf = buf / max(1e-6, np.abs(buf).max()) * 0.85
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf * 32767).astype(np.int16).tobytes())

def build(name):
    beats = MEMES[name]; parts = []
    for i, (story, clip, sp, dur, txt, hi) in enumerate(beats):
        cap = os.path.join(TMP, f"{name}_{i}.png"); caption(txt, hi, cap)
        vid = os.path.join(BIB, f"{story}-anim/vid/{clip}.mp4"); out = os.path.join(TMP, f"{name}_{i}.mp4")
        zoom = "scale=w='trunc(1080*(1+0.04*t)/2)*2':h=-2:eval=frame,crop=1080:1400," if i else ""
        vf = (f"[0:v]setpts=(PTS-STARTPTS)/{sp},fps=30,tpad=stop_mode=clone:stop_duration=10,trim=0:{dur},"
              f"scale=1080:1920,crop=1080:1400:0:300,{zoom}"
              f"pad=1080:1920:0:{TOP}:white" + (",fade=in:st=0:d=0.18:color=white" if i else "") +
              "[v];[v][1:v]overlay=0:0,format=yuv420p")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", cap, "-filter_complex", vf, "-t", str(dur), "-an",
                        "-c:v", "libx264", "-crf", "18", "-r", "30", out], check=True)
        parts.append(out)
    d1 = beats[0][3]; total = sum(b[3] for b in beats)
    wav = os.path.join(TMP, f"{name}.wav"); audio(d1, total, wav)
    lst = os.path.join(TMP, f"{name}.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    final = os.path.join(OUT, f"meme_{name}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", final], check=True)
    print("OK", final, round(total, 2), "s")

for n in (sys.argv[1:] or MEMES): build(n)
