# Montaje Historia Chueca ep01: clips + fotos con zoom, subtítulo de 1 palabra, gancho arriba, mezcla.
import os, subprocess, re
H = os.path.dirname(os.path.abspath(__file__)); os.chdir(H)
FONTDIR = os.path.join(H, "..", "_fuentes")
TOTAL = 51.6; FPS = 30
# (inicio, fin, fuente, tipo, efecto)
SEG = [  # TODO animado (pedido del usuario 17 dic 2026): solo clips, nada de fotos
 (0.0, 4.04, "clips/c01.mp4", "clip", None),
 (4.04, 8.96, "clips/c02.mp4", "clip", None),
 (8.96, 12.88, "clips/c03.mp4", "clip", None),
 (12.88, 15.4, "clips/c04.mp4", "clip", None),
 (15.4, 19.68, "clips/c05.mp4", "clip", None),
 (19.68, 25.08, "clips/c06.mp4", "clip", None),
 (25.08, 27.84, "clips/c07.mp4", "clip", None),
 (27.84, 32.08, "clips/c08.mp4", "clip", None),
 (32.08, 38.84, "clips/c13.mp4", "clip", None),
 (38.84, 40.68, "clips/c10.mp4", "clip", "fast"),
 (40.68, 43.387, "clips/c11.mp4", "clip", None),
 (43.387, 47.547, "clips/c12.mp4", "clip", None),
 (47.547, TOTAL, "clips/c01.mp4", "clip", None),
]
os.makedirs("tmp", exist_ok=True)
def run(c): subprocess.run(c, check=True)
def dur(f): return float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
parts = []
for i, (a, b, src, kind, fx) in enumerate(SEG):
    d = b - a; nf = round(b * FPS) - round(a * FPS); out = f"tmp/s{i:02d}.mp4"
    if kind == "clip":
        cd = dur(src)
        if fx == "trim": vf = f"trim=0:{d},setpts=PTS-STARTPTS"
        elif fx == "fast": vf = f"setpts=PTS*{d/cd:.4f}"
        else: vf = f"setpts=PTS*{max(d/cd,1.0):.4f}"
        vf += f",scale=1080:1920:flags=lanczos,fps={FPS},tpad=stop_mode=clone:stop_duration=1"
        run(["ffmpeg","-v","error","-y","-i",src,"-vf",vf,"-frames:v",str(nf),"-an","-c:v","libx264","-crf","16","-pix_fmt","yuv420p",out])
    else:
        z = {"in": ("1.0+0.10*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
             "in_fast": ("1.0+0.22*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
             "out": ("1.14-0.12*on/{n}", "iw/2-(iw/zoom/2)", "ih/2-(ih/zoom/2)"),
             "face": ("1.25+0.15*on/{n}", "iw*0.30-(iw/zoom/2)", "ih*0.40-(ih/zoom/2)")}[fx]
        zz = z[0].format(n=nf)
        vf = (f"scale=2160:3840:flags=lanczos,zoompan=z='{zz}':x='max(0,{z[1]})':y='max(0,{z[2]})':d={nf}:s=1080x1920:fps={FPS}")
        run(["ffmpeg","-v","error","-y","-loop","1","-i",src,"-vf",vf,"-frames:v",str(nf),"-c:v","libx264","-crf","16","-pix_fmt","yuv420p",out])
    parts.append(out)
with open("tmp/list.txt","w") as f:
    for p in parts: f.write(f"file '{os.path.basename(p)}'\n")
run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i","tmp/list.txt","-c","copy","tmp/video.mp4"])

# subtítulos ASS: 1 palabra, centro, pop
AMAR = {"1925","TORRE","EIFFEL","ESTAFADOR","FORTUNA","FUNCIONARIO","5","DESARMAR","METAL","SOSPECHÓ","SOBORNO","TRUCO","COIMA","PAGÓ","DINERO","VERGÜENZA","OTRA","VEZ","SÍ","NO"}
def ts(t):
    t = max(0, t); h = int(t // 3600); m = int(t % 3600 // 60); s = t % 60
    return f"{h}:{m:02d}:{s:05.2f}"
W = [l.split() for l in open("voz/words.txt", encoding="utf-8") if l.strip()]
ev = []
for k, (w, a, b) in enumerate(W):
    a = float(a); nb = float(W[k+1][1]) if k + 1 < len(W) else float(b) + 0.6
    end = min(nb, float(b) + 0.5)
    txt = re.sub(r"[.,…:]", "", w).upper()
    col = "&H0000E1FF&" if txt.strip("¿?") in AMAR else "&H00FFFFFF&"
    ev.append(f"Dialogue: 0,{ts(a)},{ts(end)},Pal,,0,0,0,,{{\\c{col}\\fscx70\\fscy70\\t(0,90,\\fscx108\\fscy108)\\t(90,160,\\fscx100\\fscy100)}}{txt}")
# gancho arriba (primeros 3,2 s) y pregunta final
ev.append(f"Dialogue: 1,{ts(0)},{ts(3.6)},Hook,,0,0,0,,{{\\fad(0,250)}}EL HOMBRE QUE\\N{{\\c&H0000E1FF&}}VENDIÓ LA TORRE EIFFEL")
ev.append(f"Dialogue: 1,{ts(47.6)},{ts(TOTAL)},Hook,,0,0,0,,{{\\fad(150,0)}}COMENTA\\N{{\\c&H0000E1FF&}}SÍ o NO")
ass = f"""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Pal,Montserrat Black,132,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,9,4,5,40,40,0,1
Style: Hook,Montserrat Black,92,&H00FFFFFF,&H00FFFFFF,&H00000000,&H64000000,0,0,0,0,100,100,0,0,1,7,3,8,60,60,230,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
""" + "\n".join(ev) + "\n"
open("tmp/subs.ass", "w", encoding="utf-8").write(ass)
# Pal: centrado algo abajo del medio
ass = ass.replace("\\c&H00", "\\c&H00")
open("tmp/subs.ass", "w", encoding="utf-8").write(ass.replace(",Pal,,0,0,0,,{", ",Pal,,0,0,0,,{\\pos(540,1420)"))
run(["ffmpeg","-v","error","-y","-i","tmp/video.mp4","-i","sound/mix.wav",
     "-vf",f"ass=tmp/subs.ass:fontsdir={FONTDIR}",
     "-af","loudnorm=I=-15:TP=-1.5:LRA=11",
     "-c:v","libx264","-crf","18","-preset","medium","-pix_fmt","yuv420p","-c:a","aac","-b:a","192k","-ar","48000",
     "-t",str(TOTAL),"-movflags","+faststart","historia_chueca_ep01_torre_eiffel.mp4"])
print("listo")
