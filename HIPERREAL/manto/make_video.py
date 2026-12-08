# Montaje ilustrado "La mujer que tocó el manto" (historias de Jesús #1): fotos con movimiento de cámara + 3 clips MAGI-2,
# gancho, stickers de datos, subtítulos en español (sin etiqueta IA en pantalla: se declara con los flags al publicar).
# Uso: PY make_video.py  (necesita sound/mix.wav, img/*.png, vid/A.mp4 [B.mp4 C.mp4 opcionales])
import os, sys, json, re, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "ESPANOL", "_dinero"))
from kit import sub_tokens, es_events, BLACK, LINE, WHITE  # noqa

FPS, VW, VH, TOTAL = 25, 1080, 1920, 134.0
RED = (200, 150, 60, 255)   # borde dorado
YEL = (255, 214, 64, 255)
SEG = os.path.join(HERE, "out", "seg"); os.makedirs(SEG, exist_ok=True)
has = lambda c: os.path.exists(os.path.join(HERE, "vid", c + ".mp4"))

# (inicio, fin, fuente, movimiento)
SHOTS = [(0.00, 3.36, "00", "in"), (3.36, 6.40, "01", "in"), (6.40, 10.24, "02", "in"), (10.24, 14.24, "03", "in"),
         (14.24, 17.52, "02", "out"), (17.52, 20.60, "04", "in"), (20.60, 23.16, "05", "in"), (23.16, 25.28, "03", "down"),
         (25.28, 26.56, "06", "in"), (26.56, 28.48, "07", "in"), (28.48, 32.88, "08", "in"), (32.88, 34.16, "09", "in"),
         (34.16, 36.40, "10", "in"), (36.40, 39.32, "11", "in"), (39.32, 41.92, "12", "in"), (41.92, 45.04, "13", "in"),
         (45.04, 47.60, "14", "in"), (47.60, 50.76, "14", "up"), (50.76, 55.44, "15", "in"), (55.44, 59.76, "16", "in"),
         (59.76, 62.80, "17", "in"), (62.80, 65.88, "18", "in"), (65.88, 69.96, "A", "clip"), (69.96, 72.48, "20", "in"),
         (72.48, 75.84, "21", "in"), (75.84, 79.04, "22", "in"), (79.04, 81.52, "23", "in"), (81.52, 84.48, "24", "in"),
         (84.48, 87.20, "01", "out"), (87.20, 91.92, "25", "in"), (91.92, 96.40, "26", "in"), (96.40, 103.28, "B", "clip"),
         (103.28, 105.12, "28", "in"), (105.12, 109.76, "23", "out"), (109.76, 115.76, "C", "clip"), (115.76, 119.92, "30", "in"),
         (119.92, 126.24, "31", "in"), (126.24, TOTAL, "32", "in")]


def run(cmd):
    subprocess.run(cmd, check=True)


def seg(i, a, b, src, mode):
    out = os.path.join(SEG, f"{i:02d}.mp4")
    d = b - a; n = round(d * FPS)
    if mode == "clip":
        f = f"scale={VW}:{VH}:force_original_aspect_ratio=increase,crop={VW}:{VH},setpts=PTS-STARTPTS,fps={FPS}," \
            f"zoompan=z='1+0.04*on/{n}':x='iw/2-iw/zoom/2':y='ih/2-ih/zoom/2':d=1:s={VW}x{VH}:fps={FPS},tpad=stop_mode=clone:stop_duration={d}"
        run(["ffmpeg", "-y", "-loglevel", "error", "-i", os.path.join(HERE, "vid", src + ".mp4"), "-vf", f, "-frames:v", str(n),
             "-an", "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", out])
        return out
    Z = 0.16
    z = {"in": f"1.04+{Z}*on/{n}", "out": f"1.04+{Z}-{Z}*on/{n}", "up": "1.18", "down": "1.18", "left": "1.18"}[mode]
    x = {"left": f"(iw-iw/zoom)*(1-on/{n})"}.get(mode, "iw/2-iw/zoom/2")
    y = {"up": f"(ih-ih/zoom)*(1-on/{n})", "down": f"(ih-ih/zoom)*(on/{n})"}.get(mode, "ih/2-ih/zoom/2")
    f = f"scale={VW * 2}:{VH * 2}:flags=lanczos,zoompan=z='{z}':x='{x}':y='{y}':d={n}:s={VW}x{VH}:fps={FPS}"
    run(["ffmpeg", "-y", "-loglevel", "error", "-loop", "1", "-i", os.path.join(HERE, "img", src + ".png"), "-vf", f, "-frames:v", str(n),
         "-c:v", "libx264", "-crf", "16", "-preset", "fast", "-pix_fmt", "yuv420p", out])
    return out


def card(path, big, small, w=760):
    fb, fs = ImageFont.truetype(BLACK, 120), ImageFont.truetype(BLACK, 46)
    while fb.getlength(big) > w - 80:
        fb = ImageFont.truetype(BLACK, fb.size - 6)
    while fs.getlength(small) > w - 60:
        fs = ImageFont.truetype(BLACK, fs.size - 2)
    h = fb.size + 46 + 110
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=(12, 18, 26, 215), outline=RED, width=7)
    d.text(((w - fb.getlength(big)) / 2, 30), big, font=fb, fill=YEL)
    d.text(((w - fs.getlength(small)) / 2, 40 + fb.size + 14), small, font=fs, fill=WHITE)
    im.save(path)


def main():
    # 1) planos
    segs = [seg(i, *s) for i, s in enumerate(SHOTS)]
    lst = os.path.join(SEG, "list.txt")
    open(lst, "w").write("".join(f"file '{p}'\n" for p in segs))
    pic = os.path.join(HERE, "out", "pic.mp4")
    run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", lst, "-c", "copy", pic])
    # 2) gancho
    hook = os.path.join(HERE, "out", "hook.png")
    fh = ImageFont.truetype(BLACK, 104)
    lines = ["¿POR QUÉ TOCÓ", "SU MANTO A ESCONDIDAS?"]
    while max(fh.getlength(l) for l in lines) > VW * 0.88:
        fh = ImageFont.truetype(BLACK, fh.size - 4)
    w = int(max(fh.getlength(l) for l in lines)) + 60
    im = Image.new("RGBA", (w, 2 * 130 + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        d.text(((w - fh.getlength(ln)) / 2, 20 + i * 130), ln, font=fh, fill=YEL if i else WHITE, stroke_width=10, stroke_fill=(0, 0, 0, 255))
    im.save(hook)
    # 3) stickers de datos
    ST = [(10.24, 3.6, "12 AÑOS", "ENFERMA Y SOLA"), (17.52, 3.0, "LEVÍTICO 15", "LA LEY DE IMPUREZA"),
          (36.40, 2.9, "MARCOS 5:26", "GASTÓ TODO LO QUE TENÍA"), (50.76, 3.0, "JAIRO", "JEFE DE LA SINAGOGA"),
          (79.04, 2.4, "LUCAS 8:45", "¿QUIÉN ME HA TOCADO?"), (110.2, 3.4, "MARCOS 5:34", "TU FE TE HA SANADO")]
    stk = []
    for j, (t, dur, big, small) in enumerate(ST):
        p = os.path.join(HERE, "out", f"st{j}.png"); card(p, big, small); stk.append((t, dur, p))
    # adelanto del próximo video (tapa los últimos segundos)
    tz = os.path.join(HERE, "out", "teaser.png")
    f1, f2 = ImageFont.truetype(BLACK, 62), ImageFont.truetype(BLACK, 70)
    l2 = ["¿QUÉ HIZO JESÚS", "CON LA HIJA DE JAIRO?"]
    bw, bh = 960, 150 + 92 * len(l2)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], 50, fill=(12, 18, 26, 230), outline=RED, width=8)
    d.text(((bw - f1.getlength("EN EL PRÓXIMO VIDEO:")) / 2, 38), "EN EL PRÓXIMO VIDEO:", font=f1, fill=YEL)
    for i, ln in enumerate(l2):
        d.text(((bw - f2.getlength(ln)) / 2, 130 + i * 92), ln, font=f2, fill=WHITE)
    im.save(tz); stk.append((128.1, TOTAL - 128.1, tz))
    # 4) subtítulos
    raw = json.load(open(os.path.join(HERE, "voice", "words_scribe.json")))["words"]
    W = [{"w": x["text"].replace('"', ""), "s": x["start"], "e": x["end"]} for x in raw if x["type"] == "word" and not x["text"].startswith("[")]
    PH, cur = [], []
    for i, w_ in enumerate(W):
        cur.append(i)
        if re.search(r"[,.:?!…]$", w_["w"]):
            PH.append(cur); cur = []
    if cur:
        PH.append(cur)
    FIX = {}
    ev = []
    for a, b, t in es_events(W, PH):
        for k_, v_ in FIX.items():
            t = re.sub(k_, v_, t, flags=re.I)
        ev.append((a, b, t))
    ts = lambda x: "%d:%02d:%05.2f" % (x // 3600, x % 3600 // 60, x % 60)
    rows = []
    for i, (a, b, t) in enumerate(ev):
        nxt = ev[i + 1][0] if i + 1 < len(ev) else b + 1.2
        rows.append(f"Dialogue: 0,{ts(a)},{ts(min(nxt, b + 0.35))},ES,,0,0,0,,{{\\fad(60,60)}}{t.upper()}")
    ass = os.path.join(HERE, "out", "subs_es.ass")
    hdr = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {VW}", f"PlayResY: {VH}", "WrapStyle: 0", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
           "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: ES,Archivo Black,70,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,7,4,2,80,80,520,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    open(ass, "w", encoding="utf-8").write("\n".join(hdr + rows) + "\n")
    # 5) unir
    out = os.path.join(HERE, "out", "La_mujer_que_toco_el_manto.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", pic, "-i", os.path.join(HERE, "sound", "mix.wav"),
           "-loop", "1", "-t", "2.8", "-i", hook]
    for t, dur, p in stk:
        cmd += ["-loop", "1", "-t", f"{dur:.2f}", "-i", p]
    f = ["[0:v]eq=contrast=1.04:saturation=1.02,vignette=PI/5[g]",
         "[2:v]format=rgba,fade=t=out:st=2.4:d=0.4:alpha=1[h]", "[g][h]overlay=x=(W-w)/2:y=250:eof_action=pass[v0]",
         "[v0]null[v1]"]
    for j, (t, dur, p) in enumerate(stk):
        f.append(f"[{j + 3}:v]format=rgba,scale=w='iw*min(1,0.75+t/0.5)':h=-1:eval=frame,fade=t=in:st=0:d=0.12:alpha=1,"
                 f"fade=t=out:st={dur - 0.25:.2f}:d=0.25:alpha=1,setpts=PTS+{t:.2f}/TB[s{j}]")
        f.append(f"[v{j + 1}][s{j}]overlay=x='(W-w)/2':y=260:eof_action=pass[v{j + 2}]")
    n = len(stk) + 1
    f.append(f"[v{n}]subtitles={ass}:fontsdir={os.path.dirname(BLACK)}[vout]")
    cmd += ["-filter_complex", ";".join(f), "-map", "[vout]", "-map", "1:a:0", "-t", str(TOTAL),
            "-c:v", "libx264", "-crf", "23", "-maxrate", "6M", "-bufsize", "12M", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart", out]
    run(cmd)
    print("->", out)


if __name__ == "__main__":
    main()
