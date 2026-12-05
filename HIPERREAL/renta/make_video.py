# Montaje del día 16 hiperrealista "Rentar 30 años" (todo animado): fotos con movimiento de cámara + clips MAGI-2,
# gancho, stickers de datos, subtítulos en español y etiqueta "Recreación con IA".
# Uso: PY make_video.py  (necesita sound/mix.wav, img/*.png, vid/A.mp4 [B.mp4 C.mp4 opcionales])
import os, sys, json, re, subprocess
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", ".."))
sys.path.insert(0, os.path.join(ROOT, "ESPANOL", "_dinero"))
from kit import sub_tokens, es_events, BLACK, LINE, WHITE  # noqa

FPS, VW, VH, TOTAL = 25, 1080, 1920, 62.4
YEL = (255, 214, 64, 255)
SEG = os.path.join(HERE, "out", "seg"); os.makedirs(SEG, exist_ok=True)
has = lambda c: os.path.exists(os.path.join(HERE, "vid", c + ".mp4"))

# (inicio, fin, fuente, movimiento)
SHOTS = [(0.00, 4.48, "A", "clip"), (4.48, 7.44, "B", "clip"), (7.44, 10.05, "C", "clip"), (10.05, 15.36, "D", "clip"),
         (15.36, 18.48, "E", "clip"), (18.48, 21.16, "F", "clip"), (21.16, 26.72, "G", "clip"), (26.72, 31.12, "H", "clip"),
         (31.12, 36.40, "I", "clip"), (36.40, 39.36, "J", "clip"), (39.36, 44.20, "10", "in"), (44.20, 47.92, "K", "clip"),
         (47.92, 49.20, "12", "in"), (49.20, 54.24, "L", "clip"), (54.24, 56.76, "14", "in"), (56.76, TOTAL, "15", "out")]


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
    h = fb.size + 46 + 110
    im = Image.new("RGBA", (w, h), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, w - 1, h - 1], 40, fill=(12, 18, 26, 215), outline=YEL, width=7)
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
    lines = ["¿CUÁNTO LE PAGAS", "AL DUEÑO?"]
    while max(fh.getlength(l) for l in lines) > VW * 0.88:
        fh = ImageFont.truetype(BLACK, fh.size - 4)
    w = int(max(fh.getlength(l) for l in lines)) + 60
    im = Image.new("RGBA", (w, 2 * 130 + 40), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    for i, ln in enumerate(lines):
        d.text(((w - fh.getlength(ln)) / 2, 20 + i * 130), ln, font=fh, fill=YEL if i else WHITE, stroke_width=10, stroke_fill=(0, 0, 0, 255))
    im.save(hook)
    # etiqueta de contenido sintético
    tag = os.path.join(HERE, "out", "tag.png")
    ft = ImageFont.truetype(BLACK, 30); txt = "RECREACIÓN CON IA"
    im = Image.new("RGBA", (int(ft.getlength(txt)) + 36, 54), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, im.width - 1, 53], 14, fill=(0, 0, 0, 140)); d.text((18, 9), txt, font=ft, fill=(255, 255, 255, 220))
    im.save(tag)
    # 3) stickers de datos
    ST = [(8.40, 1.6, "$96.000", "EL PRIMER AÑO"), (13.56, 1.6, "+4 %", "CADA AÑO"), (17.12, 1.3, "$11.386", "AL MES · AÑO 10"),
          (19.92, 1.3, "$16.855", "AL MES · AÑO 20"), (22.56, 2.6, "$24.949", "AL MES · AÑO 30"),
          (33.84, 2.6, "$5.384.154", "EN 30 AÑOS")]
    stk = []
    for j, (t, dur, big, small) in enumerate(ST):
        p = os.path.join(HERE, "out", f"st{j}.png"); card(p, big, small); stk.append((t, dur, p))
    # adelanto del próximo video (tapa los últimos segundos)
    tz = os.path.join(HERE, "out", "teaser.png")
    f1, f2 = ImageFont.truetype(BLACK, 62), ImageFont.truetype(BLACK, 70)
    l2 = ["SI TE DESPIDEN", "MAÑANA, ¿CUÁNTOS", "DÍAS AGUANTAS?"]
    bw, bh = 960, 150 + 92 * len(l2)
    im = Image.new("RGBA", (bw, bh), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([0, 0, bw - 1, bh - 1], 50, fill=(12, 18, 26, 230), outline=YEL, width=8)
    d.text(((bw - f1.getlength("EN EL PRÓXIMO VIDEO:")) / 2, 38), "EN EL PRÓXIMO VIDEO:", font=f1, fill=YEL)
    for i, ln in enumerate(l2):
        d.text(((bw - f2.getlength(ln)) / 2, 130 + i * 92), ln, font=f2, fill=WHITE)
    im.save(tz); stk.append((57.0, TOTAL - 57.0, tz))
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
    FIX = {"1": "UNO"}   # palabra exacta
    toks = []
    for idx in PH:
        toks += sub_tokens([W[i] for i in idx])
    rows = []
    ts = lambda x: "%d:%02d:%05.2f" % (x // 3600, x % 3600 // 60, x % 60)
    for i, tk in enumerate(toks):
        txt = re.sub(r"[,.:;!]+$", "", tk["w"]).upper()
        txt = FIX.get(txt, txt)
        a_ = tk["s"]; b_ = min(toks[i + 1]["s"] if i + 1 < len(toks) else tk["e"] + 0.6, tk["e"] + 0.5)
        num = bool(re.search(r"\d", txt))
        col = "\\c&H40D6FF&" if num else ""
        rows.append(f"Dialogue: 0,{ts(a_)},{ts(b_)},ES,,0,0,0,,{{\\fscx80\\fscy80\\t(0,90,\\fscx{112 if num else 100}\\fscy{112 if num else 100}){col}}}{txt}")
    ass = os.path.join(HERE, "out", "subs_es.ass")
    hdr = ["[Script Info]", "ScriptType: v4.00+", f"PlayResX: {VW}", f"PlayResY: {VH}", "WrapStyle: 0", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, "
           "ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: ES,Archivo Black,96,&H00FFFFFF,&H00FFFFFF,&H00000000,&H90000000,0,0,0,0,100,100,0,0,1,9,5,2,60,60,560,1",
           "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    open(ass, "w", encoding="utf-8").write("\n".join(hdr + rows) + "\n")
    # 5) unir
    out = os.path.join(HERE, "out", "Renta_30_anos.mp4")
    cmd = ["ffmpeg", "-y", "-loglevel", "error", "-i", pic, "-i", os.path.join(HERE, "sound", "mix.wav"),
           "-loop", "1", "-t", "2.8", "-i", hook, "-loop", "1", "-t", str(TOTAL), "-i", tag]
    for t, dur, p in stk:
        cmd += ["-loop", "1", "-t", f"{dur:.2f}", "-i", p]
    f = ["[0:v]eq=contrast=1.06:saturation=0.92,vignette=PI/5,noise=alls=2:allf=t[g]",
         "[2:v]format=rgba,fade=t=out:st=2.4:d=0.4:alpha=1[h]", "[g][h]overlay=x=(W-w)/2:y=250:eof_action=pass[v0]",
         "[v0]null[v1]"]
    for j, (t, dur, p) in enumerate(stk):
        f.append(f"[{j + 4}:v]format=rgba,scale=w='iw*min(1,0.75+t/0.5)':h=-1:eval=frame,fade=t=in:st=0:d=0.12:alpha=1,"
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
