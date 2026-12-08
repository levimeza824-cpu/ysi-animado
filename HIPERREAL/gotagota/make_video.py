# Montaje hiperrealista de terror "Gota a gota": fotos con movimiento de cámara + 3 clips MAGI-2,
# gancho, stickers de datos, subtítulos en español (sin etiqueta IA en pantalla: se declara con los flags al publicar).
# Uso: PY make_video.py  (necesita sound/mix.wav, img/*.png, vid/A.mp4 [B.mp4 C.mp4 opcionales])
import os, sys, json, re, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "ESPANOL", "_dinero"))
from kit import sub_tokens, es_events, BLACK, LINE, WHITE  # noqa

FPS, VW, VH, TOTAL = 25, 1080, 1920, 61.9
RED = (225, 35, 35, 255)
YEL = (255, 214, 64, 255)
SEG = os.path.join(HERE, "out", "seg"); os.makedirs(SEG, exist_ok=True)
has = lambda c: os.path.exists(os.path.join(HERE, "vid", c + ".mp4"))

# (inicio, fin, fuente, movimiento)
SHOTS = [(0.00, 3.36, "00", "in"), (3.36, 5.84, "01", "in"), (5.84, 7.44, "02", "in"), (7.44, 11.52, "A", "clip"),
         (11.52, 15.28, "03", "in"), (15.28, 19.12, "04", "in"), (19.12, 21.36, "05", "out"), (21.36, 24.32, "01", "out"),
         (24.32, 27.76, "B", "clip"), (27.76, 30.00, "07", "in"), (30.00, 32.48, "C", "clip"), (32.48, 35.16, "09", "in"),
         (35.16, 37.36, "10", "in"), (37.36, 39.36, "03", "out"), (39.36, 44.00, "11", "in"), (44.00, 48.28, "04", "down"),
         (48.28, 53.28, "12", "in"), (53.28, 56.44, "06", "in"), (56.44, TOTAL, "00", "out")]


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
    lines = ["¿Y SI PIDES PLATA", "A UN GOTA A GOTA?"]
    while max(fh.getlength(l) for l in lines) > VW * 0.88:
        fh = ImageFont.truetype(BLACK, fh.size - 4)
    w = int(max(fh.getlength(l) for l in lines)) + 60
    im = Image.new("RGBA", (w, 2 * 130 + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        d.text(((w - fh.getlength(ln)) / 2, 20 + i * 130), ln, font=fh, fill=YEL if i else WHITE, stroke_width=10, stroke_fill=(0, 0, 0, 255))
    im.save(hook)
    # 3) stickers de datos
    ST = [(4.04, 1.75, "S/ 500", "PARA MAÑANA"), (12.12, 3.0, "S/ 25 × 24", "CUOTA DIARIA"),
          (17.68, 1.4, "S/ 600", "LO QUE DEVUELVES"), (19.12, 2.2, "+S/ 100", "EN MENOS DE UN MES"),
          (22.72, 1.6, "+200 %", "DE INTERÉS AL AÑO"), (41.76, 2.2, "SBS", "CAJA O COOPERATIVA SUPERVISADA"),
          (45.20, 3.0, "TCEA", "EL COSTO REAL DEL PRÉSTAMO"), (50.20, 2.0, "DENÚNCIALO", "EN LA COMISARÍA")]
    stk = []
    for j, (t, dur, big, small) in enumerate(ST):
        p = os.path.join(HERE, "out", f"st{j}.png"); card(p, big, small); stk.append((t, dur, p))
    # adelanto del próximo video (tapa los últimos segundos)
    tz = os.path.join(HERE, "out", "teaser.png")
    f1, f2 = ImageFont.truetype(BLACK, 62), ImageFont.truetype(BLACK, 70)
    l2 = ["¿QUÉ PASARÍA SI USAS", "TU CTS PARA PAGAR", "TUS DEUDAS?"]
    bw, bh = 960, 150 + 92 * len(l2)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], 50, fill=(12, 18, 26, 230), outline=RED, width=8)
    d.text(((bw - f1.getlength("EN EL PRÓXIMO VIDEO:")) / 2, 38), "EN EL PRÓXIMO VIDEO:", font=f1, fill=YEL)
    for i, ln in enumerate(l2):
        d.text(((bw - f2.getlength(ln)) / 2, 130 + i * 92), ln, font=f2, fill=WHITE)
    im.save(tz); stk.append((56.5, TOTAL - 56.5, tz))
    # 4) subtítulos
    raw = json.load(open(os.path.join(HERE, "voice", "words_scribe.json")))["words"]
    W = [{"w": x["text"], "s": x["start"], "e": x["end"]} for x in raw if x["type"] == "word"]
    PH, cur = [], []
    for i, w_ in enumerate(W):
        cur.append(i)
        if re.search(r"[,.:?!]$", w_["w"]):
            PH.append(cur); cur = []
    if cur:
        PH.append(cur)
    FIX = {r"(\d+) soles": r"S/ \1", r"^100 de": "S/ 100 de", r"200%": "200 %", r"^([123])$": r"\1)"}
    ev = []
    for a, b, t in es_events(W, PH):
        for k_, v_ in FIX.items():
            t = re.sub(k_, v_, t, flags=re.I)
        if t.lower() == "mes" and ev:      # no dejar "mes" solo
            pa, pb, pt = ev.pop(); ev.append((pa, b, pt + " mes")); continue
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
    out = os.path.join(HERE, "out", "Gota_a_gota.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", pic, "-i", os.path.join(HERE, "sound", "mix.wav"),
           "-loop", "1", "-t", "2.8", "-i", hook]
    for t, dur, p in stk:
        cmd += ["-loop", "1", "-t", f"{dur:.2f}", "-i", p]
    f = ["[0:v]eq=contrast=1.08:saturation=0.82:gamma=1.06,vignette=PI/4.5,noise=alls=3:allf=t[g]",
         "[2:v]format=rgba,fade=t=out:st=2.4:d=0.4:alpha=1[h]", "[g][h]overlay=x=(W-w)/2:y=250:eof_action=pass[v0]",
         "[v0]null[v1]"]
    for j, (t, dur, p) in enumerate(stk):
        f.append(f"[{j + 3}:v]format=rgba,scale=w='iw*min(1,0.75+t/0.5)':h=-1:eval=frame,fade=t=in:st=0:d=0.12:alpha=1,"
                 f"fade=t=out:st={dur - 0.25:.2f}:d=0.25:alpha=1,setpts=PTS+{t:.2f}/TB[s{j}]")
        f.append(f"[v{j + 1}][s{j}]overlay=x='(W-w)/2':y=260:eof_action=pass[v{j + 2}]")
    n = len(stk) + 1
    f.append(f"[v{n}]subtitles={ass}:fontsdir={os.path.dirname(BLACK)}[vout]")
    cmd += ["-filter_complex", ";".join(f), "-map", "[vout]", "-map", "1:a:0", "-t", str(TOTAL),
            "-c:v", "libx264", "-crf", "20", "-maxrate", "9M", "-bufsize", "18M", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k",
            "-movflags", "+faststart", out]
    run(cmd)
    print("->", out)


if __name__ == "__main__":
    main()
