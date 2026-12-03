"""Gancho en pantalla + stickers + imagen + sonido -> mp4 final.
Uso: python make_final.py"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
FONT = "/usr/share/fonts/truetype/liberation/LiberationSans-Bold.ttf"
W = json.load(open(os.path.join(HERE, "voice", "words_raw.json"), encoding="utf-8"))
HOOK = os.path.join(HERE, "hook.png")
OUT = os.path.join(HERE, "Que_pasaria_si_la_Tierra_dejara_de_girar.mp4")

# gancho: 2 lineas, la ultima en amarillo
lines, size = ["LA TIERRA SE FRENA", "Y TÚ NO"], 84
font = ImageFont.truetype(FONT, size)
lh = int(size * 1.18)
w = int(max(font.getlength(l) for l in lines)) + 60
im = Image.new("RGBA", (w, lh * len(lines) + 40), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
for k, ln in enumerate(lines):
    d.text(((w - font.getlength(ln)) / 2, 20 + k * lh), ln, font=font, fill=(255, 214, 64, 255) if k == len(lines) - 1 else (255, 255, 255, 255),
           stroke_width=9, stroke_fill=(39, 25, 37, 255))
im.save(HOOK)

# (numero de palabra, sticker, segundos)
STICKERS = [(24, "viento", 1.8), (72, "avion", 0.9), (95, "anio", 1.9), (116, "sol6", 1.6), (125, "noche6", 1.6), (146, "polos", 1.8), (194, "giro", 2.2)]
items = [(max(0.0, W[i]["s"] - 0.05), os.path.join(HERE, "stickers", n + ".png"), dur) for i, n, dur in STICKERS]
pic = os.path.join(ROOT, "canal", "tierra", "out", "picture.mp4")
mix = os.path.join(HERE, "sound", "mix.wav")
cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", pic, "-i", mix, "-loop", "1", "-t", "2.6", "-i", HOOK]
for t, png, dur in items:
    cmd += ["-loop", "1", "-t", f"{dur:.2f}", "-i", png]
f = ["[2:v]format=rgba,fade=t=out:st=2.2:d=0.35:alpha=1[h]", "[0:v][h]overlay=x=(W-w)/2:y=230:eof_action=pass[v0]"]
for k, (t, png, dur) in enumerate(items):
    n = k + 3
    f.append(f"[{n}:v]format=rgba,scale=w='iw*min(1,0.7+t/0.6)':h=-1:eval=frame,"
             f"fade=t=in:st=0:d=0.12:alpha=1,fade=t=out:st={dur - 0.2:.2f}:d=0.2:alpha=1,setpts=PTS+{t:.2f}/TB[s{k}]")
    f.append(f"[v{k}][s{k}]overlay=x='(W-w)/2':y=150:eof_action=pass[v{k + 1}]")
cmd += ["-filter_complex", ";".join(f), "-map", f"[v{len(items)}]", "-map", "1:a:0",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT]
subprocess.run(cmd, check=True)
for t, png, dur in items:
    print(f"{t:6.2f}s  {os.path.basename(png)}")
print("->", OUT)
