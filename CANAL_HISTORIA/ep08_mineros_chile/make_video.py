# Montaje Historia Chueca ep08 Los 33 mineros de Chile (100 % animado): clips + subtítulo de 1 palabra + textos dramáticos + llamados a la acción.
import os, subprocess, re
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
FONTDIR = os.path.join(H, "..", "_fuentes"); FPS = 30
from plan import B, SC, TOTAL
SRC = [f"clips/c{s:02d}.mp4" for s in SC]
assert len(SRC) == len(B) - 1
os.makedirs("tmp", exist_ok=True)
def run(c): subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
parts = []; seen = {}
for i, src in enumerate(SRC):
    a, b = B[i], B[i + 1]; d = b - a; nf = round(b * FPS) - round(a * FPS); out = f"tmp/s{i:02d}.mp4"
    if os.path.exists(out) and os.environ.get("REUSE"): parts.append(out); continue
    cd = dur(src); occ = seen.get(src, 0); seen[src] = occ + 1; ss = min(1.5 * occ, max(cd - 1.5, 0.0))
    k = max(d / max(cd - ss, 0.1), 1.0)
    vf = f"setpts=PTS*{k:.4f},scale=1080:1920:flags=lanczos,fps={FPS},tpad=stop_mode=clone:stop_duration=2"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.2f}", "-i", src, "-vf", vf, "-frames:v", str(nf), "-an", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", out])
    parts.append(out)
with open("tmp/list.txt", "w") as f:
    for p in parts: f.write(f"file '{os.path.basename(p)}'\n")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "tmp/list.txt", "-c", "copy", "tmp/video.mp4"])

AMAR = {"700", "33", "32", "69", "CHILE", "2010", "ATACAMA", "MINEROS", "REFUGIO", "ATÚN", "LECHE", "GALLETA", "ESPERANZA",
        "TALADRO", "17", "22", "PAPELITO", "7", "FÉNIX", "54", "JEFE", "LUIS", "VIVOS", "HAMBRE", "OSCURIDAD", "155", "AVIÓN",
        "SUSCRÍBETE", "CAMPANITA", "1", "2", "3", "5", "10", "15", "20", "13", "ÚLTIMO", "BIEN", "AGOSTO", "OCTUBRE", "MIL",
        "MILLONES", "DERRUMBE", "ROCA", "CÁPSULA", "TODOS", "DÍAS", "ARIEL", "HIJA", "AGUA", "RÍO", "CUCHARADAS", "METROS"}
def ts(t):
    t = max(0, t); return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
W = [l.split() for l in open("voz/words.txt", encoding="utf-8") if l.strip()]
ev = []
for k, (w, a, b) in enumerate(W):
    a = float(a); nb = float(W[k + 1][1]) if k + 1 < len(W) else float(b) + 0.6
    end = min(nb, float(b) + 0.5)
    txt = re.sub(r"[,…\"]|\.(?!\d)|:(?!\d)", "", w).upper()
    col = "&H0000E1FF&" if txt.strip("¿?") in AMAR else "&H00FFFFFF&"
    ev.append(f"Dialogue: 0,{ts(a)},{ts(end)},Pal,,0,0,0,,{{\\pos(540,1420)\\c{col}\\fscx70\\fscy70\\t(0,90,\\fscx108\\fscy108)\\t(90,160,\\fscx100\\fscy100)}}{txt}")
Y = "{\\c&H0000E1FF&}"
def top(a, b, t1, t2, style="Hook"):
    ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},{style},,0,0,0,,{{\\fad(150,200)}}{t1}\\N{Y}{t2}")
top(0.4, 7.5, "700 METROS", "BAJO TIERRA")
ev.append(f"Dialogue: 1,{ts(19.88)},{ts(22.3)},Franja,,0,0,0,,{{\\fad(100,100)}}EL ÚLTIMO EN SALIR, AL FINAL")
top(22.39, 27.8, "CHILE,", "5 DE AGOSTO 2010")
top(55.55, 60.4, "2 CUCHARADAS", "CADA 2 DÍAS")
top(87.42, 90.7, "DÍA 17…", "")
ev.append(f"Dialogue: 2,{ts(99.99)},{ts(102.55)},Big,,0,0,0,,{{\\pos(540,560)\\fs96\\fscx40\\fscy40\\t(0,120,\\fscx112\\fscy112)\\t(120,220,\\fscx100\\fscy100)\\fad(0,200)}}ESTAMOS BIEN\\NEN EL REFUGIO\\NLOS 33")
ev.append(f"Dialogue: 2,{ts(115.17)},{ts(116.0)},Big,,0,0,0,,{{\\pos(540,560)\\fs130\\fscx40\\fscy40\\t(0,120,\\fscx115\\fscy115)\\t(120,220,\\fscx100\\fscy100)\\fad(0,150)}}ESPERANZA")
top(121.69, 125.7, "54 CM", "DE ANCHO")
ev.append(f"Dialogue: 2,{ts(146.84)},{ts(149.5)},Big,,0,0,0,,{{\\pos(540,560)\\fs170\\fscx40\\fscy40\\t(0,120,\\fscx118\\fscy118)\\t(120,220,\\fscx100\\fscy100)\\fad(0,200)}}33 DE 33")
top(155.12, 160.0, "COMENTA 1 o 2", "O ESCRIBE 33")
top(160.03, 168.8, "PRÓXIMO VIDEO", "EL AVIÓN EN EL RÍO")
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Pal,Montserrat Black,132,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,9,4,5,40,40,0,1
Style: Hook,Montserrat Black,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,7,3,8,50,50,230,1
Style: Franja,Montserrat Black,64,&H00FFFFFF,&H00FFFFFF,&H001E14E6,&H001E14E6,0,0,0,0,100,100,0,0,3,18,0,8,60,60,250,1
Style: Big,Montserrat Black,120,&H0000E1FF,&H0000E1FF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,9,4,5,40,40,0,1
Style: Doc,FreeMono,62,&H00202020,&H00202020,&H00202020,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1
Style: DocBig,FreeMono,92,&H001010A0,&H001010A0,&H001010A0,&H00000000,-1,0,0,0,100,100,2,0,1,1,0,5,30,30,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
open("tmp/subs.ass", "w", encoding="utf-8").write(ass)
# botones SUSCRÍBETE: a mitad (64.1–67.5 s, arriba) y al final (169.2–175 s, abajo con pop)
fc = (f"[0:v]ass=tmp/subs.ass:fontsdir={FONTDIR}[v0];"
      "[2:v]format=rgba,fade=in:st=64.1:d=0.25:alpha=1,fade=out:st=67.2:d=0.3:alpha=1[b1];"
      "[3:v]format=rgba,fade=in:st=169.2:d=0.2:alpha=1[b2];"
      "[v0][b1]overlay=0:0:enable='between(t,64.1,67.5)'[v1];[v1][b2]overlay=0:0:enable='gte(t,169.2)'[v]")
run(["ffmpeg", "-v", "error", "-y", "-i", "tmp/video.mp4", "-i", "sound/mix.wav",
     "-loop", "1", "-framerate", str(FPS), "-t", str(TOTAL), "-i", "cta/suscribete_arriba.png",
     "-loop", "1", "-framerate", str(FPS), "-t", str(TOTAL), "-i", "cta/suscribete.png",
     "-filter_complex", fc, "-map", "[v]", "-map", "1:a", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11",
     "-c:v", "libx264", "-crf", "26", "-maxrate", "4M", "-bufsize", "8M", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-t", str(TOTAL), "-movflags", "+faststart", "historia_chueca_ep08_mineros.mp4"])
print("listo")
