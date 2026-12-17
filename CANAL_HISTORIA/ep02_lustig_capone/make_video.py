# Montaje Historia Chueca ep02 (100 % animado): clips + subtítulo de 1 palabra + textos dramáticos + llamados a la acción.
import os, subprocess, re
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
FONTDIR = os.path.join(H, "..", "_fuentes"); EP1 = os.path.join(H, "..", "ep01_torre_eiffel", "clips")
TOTAL = 175.0; FPS = 30
B = [0.0, 4.1, 7.1, 10.3, 15.7, 20.8, 25.3, 31.7, 36.3, 38.0, 39.8, 42.4, 45.9, 49.0, 54.7, 60.2, 66.5, 72.0, 75.5, 82.9,
     86.3, 93.5, 101.9, 106.1, 108.5, 116.4, 119.2, 121.7, 125.2, 131.5, 134.0, 139.5, 143.6, 151.2, 157.0, 160.0, 163.0, 169.0, TOTAL]
SRC = [f"clips/c{i:02d}.mp4" for i in range(1, 35)] + [f"{EP1}/c01.mp4", "clips/c21.mp4", "clips/c35.mp4", "clips/c36.mp4"]
assert len(SRC) == len(B) - 1
os.makedirs("tmp", exist_ok=True)
def run(c): subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f]))
parts = []
for i, src in enumerate(SRC):
    a, b = B[i], B[i + 1]; d = b - a; nf = round(b * FPS) - round(a * FPS); out = f"tmp/s{i:02d}.mp4"
    cd = dur(src); ss = 0.0
    if src.endswith("clips/c21.mp4") and i == 35: ss = max(0.0, cd - d - 0.1)          # 2.º uso: el final (guiño)
    k = max(d / max(cd - ss, 0.1), 1.0)
    vf = f"setpts=PTS*{k:.4f},scale=1080:1920:flags=lanczos,fps={FPS},tpad=stop_mode=clone:stop_duration=2"
    run(["ffmpeg", "-v", "error", "-y", "-ss", f"{ss:.2f}", "-i", src, "-vf", vf, "-frames:v", str(nf), "-an", "-c:v", "libx264", "-crf", "17", "-pix_fmt", "yuv420p", out])
    parts.append(out)
with open("tmp/list.txt", "w") as f:
    for p in parts: f.write(f"file '{os.path.basename(p)}'\n")
run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", "tmp/list.txt", "-c", "copy", "tmp/video.mp4"])

AMAR = {"TORRE", "EIFFEL", "2", "MAFIOSO", "PELIGROSO", "FINAL", "CREER", "MAL", "POLICÍA", "BARCO", "VÍCTIMA", "CAPONE", "50", "MIL",
        "DUPLICADOS", "SILENCIO", "VIVO", "NADA", "TEMBLANDO", "COMPLETO", "HELADO", "HONESTO", "5", "PLAN", "MÁGICA", "100", "30",
        "BLANCO", "FALSOS", "PÁNICO", "1935", "ATRAPARON", "VACÍA", "SÁBANAS", "27", "ESCAPE", "20", "ALCATRAZ", "12", "NEUMONÍA",
        "SOLO", "SORPRESA", "APRENDIZ", "1", "BOMBAS", "ATÓMICAS", "3", "SUSCRÍBETE", "CAMPANITA", "VECES", "AMÉRICA", "DÓLARES"}
def ts(t):
    t = max(0, t); return f"{int(t // 3600)}:{int(t % 3600 // 60):02d}:{t % 60:05.2f}"
W = [l.split() for l in open("voz/words.txt", encoding="utf-8") if l.strip()]
ev = []
for k, (w, a, b) in enumerate(W):
    a = float(a); nb = float(W[k + 1][1]) if k + 1 < len(W) else float(b) + 0.6
    end = min(nb, float(b) + 0.5)
    if 149.3 <= a < 151.2: continue                       # "vendedor aprendiz" sale escrito en el certificado
    txt = re.sub(r"[.,…:]", "", w).upper()
    col = "&H0000E1FF&" if txt.strip("¿?") in AMAR else "&H00FFFFFF&"
    ev.append(f"Dialogue: 0,{ts(a)},{ts(end)},Pal,,0,0,0,,{{\\pos(540,1420)\\c{col}\\fscx70\\fscy70\\t(0,90,\\fscx108\\fscy108)\\t(90,160,\\fscx100\\fscy100)}}{txt}")
Y = "{\\c&H0000E1FF&}"
def top(a, b, t1, t2, style="Hook"):
    ev.append(f"Dialogue: 1,{ts(a)},{ts(b)},{style},,0,0,0,,{{\\fad(150,200)}}{t1}\\N{Y}{t2}")
top(0.0, 7.0, "¿CÓMO TERMINA", "SU VIDA?")
ev.append(f"Dialogue: 1,{ts(7.1)},{ts(10.3)},Franja,,0,0,0,,{{\\fad(100,100)}}LA RESPUESTA, AL FINAL")
top(10.3, 15.6, "PARTE 2", "LA TORRE… OTRA VEZ")
top(45.9, 49.0, "CHICAGO,", "1927")
top(157.0, 163.0, "COMENTA", "1 = TORRE   2 = CAPONE")
top(163.0, 169.0, "PRÓXIMO VIDEO", "2 BOMBAS ATÓMICAS")
# certificado: "OCUPACIÓN:" y luego "VENDEDOR APRENDIZ" a máquina, letra por letra
ev.append(f"Dialogue: 2,{ts(147.5)},{ts(151.2)},Doc,,0,0,0,,{{\\pos(540,880)\\fad(200,150)}}OCUPACIÓN:")
txt = "VENDEDOR APRENDIZ"
for i in range(1, len(txt) + 1):
    a = 149.4 + i * 0.045; b = 149.4 + (i + 1) * 0.045 if i < len(txt) else 151.2
    ev.append(f"Dialogue: 2,{ts(a)},{ts(b)},DocBig,,0,0,0,,{{\\pos(540,1000)}}{txt[:i]}")
ass = """[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Pal,Montserrat Black,132,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,9,4,5,40,40,0,1
Style: Hook,Montserrat Black,88,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,7,3,8,50,50,230,1
Style: Franja,Montserrat Black,64,&H00FFFFFF,&H00FFFFFF,&H001E14E6,&H001E14E6,0,0,0,0,100,100,0,0,3,18,0,8,60,60,250,1
Style: Doc,FreeMono,62,&H00202020,&H00202020,&H00202020,&H00000000,-1,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1
Style: DocBig,FreeMono,92,&H001010A0,&H001010A0,&H001010A0,&H00000000,-1,0,0,0,100,100,2,0,1,1,0,5,30,30,0,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
open("tmp/subs.ass", "w", encoding="utf-8").write(ass)
# botones SUSCRÍBETE: a mitad (92–95 s, arriba) y al final (169.4–175 s, abajo con pop)
fc = (f"[0:v]ass=tmp/subs.ass:fontsdir={FONTDIR}[v0];"
      "[2:v]format=rgba,fade=in:st=92:d=0.25:alpha=1,fade=out:st=95.2:d=0.3:alpha=1[b1];"
      "[3:v]format=rgba,fade=in:st=169.4:d=0.2:alpha=1[b2];"
      "[v0][b1]overlay=0:0:enable='between(t,92,95.5)'[v1];[v1][b2]overlay=0:0:enable='gte(t,169.4)'[v]")
run(["ffmpeg", "-v", "error", "-y", "-i", "tmp/video.mp4", "-i", "sound/mix.wav",
     "-loop", "1", "-framerate", str(FPS), "-t", str(TOTAL), "-i", "cta/suscribete_arriba.png",
     "-loop", "1", "-framerate", str(FPS), "-t", str(TOTAL), "-i", "cta/suscribete.png",
     "-filter_complex", fc, "-map", "[v]", "-map", "1:a", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11",
     "-c:v", "libx264", "-crf", "20", "-preset", "medium", "-pix_fmt", "yuv420p", "-c:a", "aac", "-b:a", "192k", "-ar", "48000",
     "-t", str(TOTAL), "-movflags", "+faststart", "historia_chueca_ep02_lustig_capone.mp4"])
print("listo")
