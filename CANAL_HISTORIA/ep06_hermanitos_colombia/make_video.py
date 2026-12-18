# Montaje Historia Chueca ep06 Los 4 hermanitos de Colombia (100 % animado): clips + subtítulo de 1 palabra + textos dramáticos + llamados a la acción.
import os, subprocess, re
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
FONTDIR = os.path.join(H, "..", "_fuentes"); FPS = 30
from plan import B, SC, TOTAL
SRC = [f"clips/c{s:02d}.mp4" for s in SC]
assert len(SRC) == len(B) - 1
os.makedirs("tmp", exist_ok=True)
def run(c): subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
parts = []
for i, src in enumerate(SRC):
    a, b = B[i], B[i + 1]; d = b - a; nf = round(b * FPS) - round(a * FPS); out = f"tmp/s{i:02d}.mp4"
    if os.path.exists(out) and os.environ.get("REUSE"): parts.append(out); continue
    cd = dur(src); ss = 0.0
    k = max(d / max(cd - ss, 0.1), 1.0)
    vf = f"setpts=PTS*{k:.4f},scale=1080:1920:flags=lanczos,fps={FPS},tpad=stop_mode=clone:stop_duration=2"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.2f}", "-i", src, "-vf", vf, "-frames:v", str(nf), "-an", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", out])
    parts.append(out)
with open("tmp/list.txt", "w") as f:
    for p in parts: f.write(f"file '{os.path.basename(p)}'\n")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "tmp/list.txt", "-c", "copy", "tmp/video.mp4"])

AMAR = {"13", "SOLA", "BEBÉ", "JAGUARES", "SERPIENTES", "LESLY", "40", "4", "PALABRA", "RADIO", "2023", "COLOMBIA", "AVIONETA",
        "11", "9", "MOTOR", "MAYDAY", "DESAPARECE", "VIVOS", "SOLOS", "100", "INDÍGENAS", "BIBERÓN", "TIJERAS", "REFUGIO", "PRESIDENTE",
        "VERDAD", "ABUELA", "HUITOTO", "30", "35", "PEOR", "WILSON", "VOLVIÓ", "RINDIÓ", "SECRETOS", "ESTÁN", "HAMBRE", "CLAVE",
        "¡MILAGRO!", "MILAGRO", "NIÑOS", "PERRO", "1", "2", "12", "CUEVA", "AGUA", "SUSCRÍBETE", "CAMPANITA", "CORAZÓN"}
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
top(0.4, 8.0, "13 AÑOS", "40 DÍAS SOLA")
ev.append(f"Dialogue: 1,{ts(18.0)},{ts(23.0)},Franja,,0,0,0,,{{\\fad(100,100)}}LA PALABRA, AL FINAL")
top(23.1, 28.8, "AMAZONÍA,", "1 DE MAYO 2023")
top(52.7, 58.3, "¿DÓNDE ESTÁN", "LOS NIÑOS?")
top(94.94, 97.5, "DÍA 35…", "")
top(117.66, 121.3, "DÍA 40", "")
for k, t in enumerate((138.69, 139.42, 140.15, 140.88)):
    ev.append(f"Dialogue: 2,{ts(t)},{ts(141.85)},Big,,0,0,0,,{{\\pos(540,{480 + 170 * k})\\fscx40\\fscy40\\t(0,120,\\fscx118\\fscy118)\\t(120,220,\\fscx100\\fscy100)\\fad(0,200)}}¡MILAGRO!")
top(157.7, 162.5, "COMENTA 1 o 2", "O ESCRIBE MILAGRO")
top(162.6, 169.9, "PRÓXIMO VIDEO", "LA CUEVA")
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
# botones SUSCRÍBETE: a mitad (59.6–63.0 s, arriba) y al final (170.1–175 s, abajo con pop)
fc = (f"[0:v]ass=tmp/subs.ass:fontsdir={FONTDIR}[v0];"
      "[2:v]format=rgba,fade=in:st=59.6:d=0.25:alpha=1,fade=out:st=62.7:d=0.3:alpha=1[b1];"
      "[3:v]format=rgba,fade=in:st=170.1:d=0.2:alpha=1[b2];"
      "[v0][b1]overlay=0:0:enable='between(t,59.6,63.0)'[v1];[v1][b2]overlay=0:0:enable='gte(t,170.1)'[v]")
run(["ffmpeg", "-v", "error", "-y", "-i", "tmp/video.mp4", "-i", "sound/mix.wav",
     "-loop", "1", "-framerate", str(FPS), "-t", str(TOTAL), "-i", "cta/suscribete_arriba.png",
     "-loop", "1", "-framerate", str(FPS), "-t", str(TOTAL), "-i", "cta/suscribete.png",
     "-filter_complex", fc, "-map", "[v]", "-map", "1:a", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11",
     "-c:v", "libx264", "-crf", "26", "-maxrate", "4M", "-bufsize", "8M", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-t", str(TOTAL), "-movflags", "+faststart", "historia_chueca_ep06_colombia.mp4"])
print("listo")
