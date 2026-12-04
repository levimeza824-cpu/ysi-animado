"""Gancho en pantalla (español) + stickers + subtítulos en inglés + imagen + sonido -> mp4 final.
Uso: python make_final.py"""
import json, os, subprocess
from PIL import Image, ImageDraw, ImageFont

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
BLACK = os.path.join(HERE, "fonts", "ArchivoBlack-Regular.ttf")
W = json.load(open(os.path.join(HERE, "voice", "words_raw.json"), encoding="utf-8"))
SUBS = json.load(open(os.path.join(HERE, "subs_es.json"), encoding="utf-8"))
PIC = os.path.join(ROOT, "canal", "centavo", "out", "v1.mp4")
MIX = os.path.join(HERE, "sound", "mix.wav")
HOOK = os.path.join(HERE, "hook.png")
ASS = os.path.join(HERE, "subs_es.ass")
OUT = os.path.join(HERE, "Un_millon_o_un_centavo.mp4")

vw, vh = map(int, subprocess.run(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=width,height",
                                  "-of", "csv=p=0", PIC], capture_output=True, text=True).stdout.strip().split(","))
k = vw / 1080

# gancho: 2 líneas, la última en amarillo
lines, size = ["¿UN MILLÓN", "O UN CENTAVO?"], int(88 * k)
font = ImageFont.truetype(BLACK, size)
lh = int(size * 1.25)
w = int(max(font.getlength(l) for l in lines)) + int(60 * k)
im = Image.new("RGBA", (w, lh * len(lines) + int(40 * k)), (0, 0, 0, 0))
d = ImageDraw.Draw(im)
for i, ln in enumerate(lines):
    d.text(((w - font.getlength(ln)) / 2, 20 * k + i * lh), ln, font=font,
           fill=(255, 214, 64, 255) if i == len(lines) - 1 else (255, 255, 255, 255), stroke_width=int(9 * k), stroke_fill=(39, 25, 37, 255))
im.save(HOOK)

# subtítulos en inglés (ASS): blancos con contorno, en el tercio de abajo
def ts(x):
    return "%d:%02d:%05.2f" % (x // 3600, x % 3600 // 60, x % 60)

ass = [
    "[Script Info]", "ScriptType: v4.00+", f"PlayResX: {vw}", f"PlayResY: {vh}", "WrapStyle: 0", "",
    "[V4+ Styles]",
    "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
    "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
    f"Style: ES,Archivo Black,{int(64 * k)},&H00FFFFFF,&H00FFFFFF,&H00251927,&H80000000,0,0,0,0,100,100,0,0,1,{int(7 * k)},{int(3 * k)},2,"
    f"{int(80 * k)},{int(80 * k)},{int(560 * k)},1",
    "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text",
]
for s in SUBS:
    t = s["t"].upper()
    ass.append(f"Dialogue: 0,{ts(s['s'])},{ts(s['e'])},ES,,0,0,0,,{{\\fad(60,60)}}{t}")
open(ASS, "w", encoding="utf-8").write("\n".join(ass) + "\n")

# stickers: (número de palabra, sticker, segundos)
STICKERS = [(36, "d10", 1.6), (44, "d15", 1.8), (60, "d20", 1.8), (98, "d25", 1.8), (105, "d28", 1.8), (116, "d30", 2.6), (159, "perdio", 2.6)]
items = [(max(0.0, W[i]["s"] - 0.05), os.path.join(HERE, "stickers", n + ".png"), dur) for i, n, dur in STICKERS]

cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", PIC, "-i", MIX, "-loop", "1", "-t", "2.6", "-i", HOOK]
for t, png, dur in items:
    cmd += ["-loop", "1", "-t", f"{dur:.2f}", "-i", png]
f = ["[2:v]format=rgba,fade=t=out:st=2.2:d=0.35:alpha=1[h]", f"[0:v][h]overlay=x=(W-w)/2:y={int(230 * k)}:eof_action=pass[v0]"]
for j, (t, png, dur) in enumerate(items):
    n = j + 3
    f.append(f"[{n}:v]format=rgba,scale=w='iw*{k:.4f}*min(1,0.7+t/0.6)':h=-1:eval=frame,"
             f"fade=t=in:st=0:d=0.12:alpha=1,fade=t=out:st={dur - 0.2:.2f}:d=0.2:alpha=1,setpts=PTS+{t:.2f}/TB[s{j}]")
    f.append(f"[v{j}][s{j}]overlay=x='(W-w)/2':y={int(170 * k)}:eof_action=pass[v{j + 1}]")
fontsdir = os.path.join(HERE, "fonts")
f.append(f"[v{len(items)}]subtitles={ASS}:fontsdir={fontsdir}[vout]")
cmd += ["-filter_complex", ";".join(f), "-map", "[vout]", "-map", "1:a:0",
        "-c:v", "libx264", "-crf", "18", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-shortest", OUT]
subprocess.run(cmd, check=True)
for t, png, dur in items:
    print(f"{t:6.2f}s  {os.path.basename(png)}")
print("->", OUT)
