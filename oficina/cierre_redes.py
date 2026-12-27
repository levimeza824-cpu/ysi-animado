"""Pone el cierre de cada red a un short YA terminado de Dinero en 1 Minuto, sin volver a renderizar ni gastar créditos.
Uso: python3 oficina/cierre_redes.py <nombre> [base.mp4]
  publicados/<n>.mp4 → publicados/<n>_youtube.mp4  (voz y botón rojo SUSCRÍBETE)
                     → publicados/<n>_facebook.mp4 (voz y botón azul + SÍGUEME, con la miniatura en los primeros 0,2 s)
                     → publicados/<n>_tiktok.mp4 y _instagram.mp4 (también SÍGUEME; TikTok lleva su miniatura al inicio)
  REDES=tiktok,instagram python3 … saca solo esas redes.
La frase (voz Fernando) entra al terminar la voz del short, sobre el adelanto del próximo video. La duración no cambia."""
import json, os, subprocess, sys, tempfile
import numpy as np
from PIL import Image, ImageDraw, ImageFont
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); os.chdir(R)
n = sys.argv[1]; base = sys.argv[2] if len(sys.argv) > 2 else f"publicados/{n}.mp4"
sys.path.insert(0, R + "/ESPANOL/_dinero"); sys.path.insert(0, R + "/_kit/motor_sonido")
import kit
from dsp import write_wav
SR = 48000
raw = lambda p, ch: np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-ac", str(ch), "-ar", str(SR), "-f", "f32le", "-"]), np.float32).astype(float).reshape(-1, ch).T
F = json.load(open("oficina/cierres/frases.json"))
W = json.load(open(f"ESPANOL/{n}-short/voice/words_raw.json")); W = W if isinstance(W, list) else W["words"]
g = lambda w, *k: next(w[x] for x in k if x in w)
END = g(W[-1], "end", "e"); m = raw(base, 2); D = m.shape[1] / SR
db = lambda z: np.sqrt((z ** 2).mean())
ref = m.mean(0)[int((END - 12) * SR):int(END * SR)]; loud = lambda z: np.sqrt((z[np.abs(z) > .02] ** 2).mean())
AB = lambda s: ImageFont.truetype(kit.BLACK, s)
T = tempfile.mkdtemp()


def boton(txt, col, icono, path):
    f = AB(74); w, h = int(f.getlength(txt)) + 250, 160
    im = Image.new("RGBA", (w + 20, h + 20), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rounded_rectangle([10, 14, w + 10, h + 16], 80, fill=(0, 0, 0, 130)); d.rounded_rectangle([4, 4, w + 4, h + 4], 80, fill=col, outline=(255, 255, 255, 255), width=8)
    x, y = 100, h // 2 + 4; B = (255, 255, 255, 255)
    if icono == "+": d.line([x - 32, y, x + 32, y], fill=B, width=16); d.line([x, y - 32, x, y + 32], fill=B, width=16)
    elif icono == "ok": d.line([x - 30, y, x - 8, y + 24, x + 32, y - 26], fill=B, width=16, joint="curve")
    else: d.rounded_rectangle([x - 48, y - 34, x + 48, y + 34], 18, fill=B); d.polygon([(x - 14, y - 20), (x - 14, y + 20), (x + 22, y)], fill=col)
    d.text((175, y), txt, font=f, fill=B, anchor="lm"); im.save(path)


def adelanto(path):
    """Si adelantos.json trae el nombre, dibuja la tarjeta con el texto correcto (tapa a la vieja, mismo tamaño y lugar)."""
    A = json.load(open("oficina/cierres/adelantos.json")).get(n)
    if not A: return None
    im = Image.new("RGBA", Image.open(f"ESPANOL/{n}-short/teaser.png").size, (0, 0, 0, 0)); d = ImageDraw.Draw(im); w, h = im.size
    d.rounded_rectangle([0, 0, w - 1, h - 1], 50, fill=(39, 25, 37, 255), outline=(255, 214, 64, 255), width=8)
    d.text((w / 2, 40), "EN EL PRÓXIMO VIDEO:", font=AB(62), fill=(255, 214, 64, 255), anchor="ma"); s = 76
    while max(AB(s).getlength(l) for l in A) > w * .92: s -= 2
    for i, l in enumerate(A): d.text((w / 2, 150 + i * s * 1.25), l, font=AB(s), fill="white", anchor="ma")
    im.save(path); return path


ts = lambda x: "%d:%02d:%05.2f" % (x // 3600, x % 3600 // 60, x % 60)
AZ = (24, 119, 242, 255); REDES = os.environ.get("REDES", "youtube,facebook,tiktok,instagram").split(",")
for red, fr, b0, b1, col, ic in [x for x in (("youtube", "suscribete", "SUSCRÍBETE", "SUSCRITO", (225, 30, 40, 255), ">"), ("facebook", "sigueme", "SÍGUEME", "SIGUIENDO", AZ, "+"), ("tiktok", "sigueme", "SÍGUEME", "SIGUIENDO", AZ, "+"), ("instagram", "sigueme", "SÍGUEME", "SIGUIENDO", AZ, "+")) if x[0] in REDES]:
    s0 = raw(f"oficina/cierres/{fr}.mp3", 1)[0]; P = F[fr]
    ini = END + .10; hueco = D - ini - .12; fin = P[-1][2] + .06
    v = max(1.0, fin / hueco); assert v < 1.16, f"no cabe: {fin:.2f} s en {hueco:.2f} s"
    if v > 1.0:
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", f"oficina/cierres/{fr}.mp3", "-af", f"atempo={v:.4f}", f"{T}/{fr}.wav"], check=True); s0 = raw(f"{T}/{fr}.wav", 1)[0]
    s = s0 * loud(ref) / loud(s0); o = m.copy(); i = int(ini * SR); s = s[:o.shape[1] - i]
    e = np.ones(o.shape[1]); e[i:] = .75; r = int(.15 * SR); e[i:i + r] = np.linspace(1, .75, r); o *= e; o[:, i:i + len(s)] += s
    o *= min(1, .97 / np.abs(o[:, i:]).max()) if np.abs(o[:, i:]).max() > .97 and False else 1
    write_wav(f"{T}/{red}.wav", np.clip(o, -.97, .97))
    boton(b0, col, ic, f"{T}/{red}0.png"); boton(b1, (90, 90, 96, 255), "ok", f"{T}/{red}1.png")
    w = [(t, ini + a / v, ini + b / v) for t, a, b in P]
    ass = ["[Script Info]", "ScriptType: v4.00+", "PlayResX: 1080", "PlayResY: 1920", "", "[V4+ Styles]",
           "Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding",
           "Style: ES,Archivo Black,92,&H00FFFFFF,&H00FFFFFF,&H00251927,&H90000000,0,0,0,0,100,100,0,0,1,9,5,2,60,60,260,1", "", "[Events]", "Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text"]
    for k, (t, a, b) in enumerate(w):
        ass.append(f"Dialogue: 0,{ts(a)},{ts(w[k+1][1] if k + 1 < len(w) else D)},ES,,0,0,0,,{{\\fscx80\\fscy80\\t(0,90,\\fscx100\\fscy100)}}{t.upper()}")
    open(f"{T}/{red}.ass", "w").write("\n".join(ass) + "\n")
    t0, t1 = ini, ini + 1.25   # aparece con pop; al segundo "lo tocan" y cambia
    esc = lambda c: f"scale=w='iw*{c}':h=-1:eval=frame"
    pop0 = f"min(1,0.55+(t-{t0:.3f})*3)"; pop1 = f"(1+0.10*max(0,1-(t-{t1:.3f})/0.22))"
    fps = subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", base], text=True).strip().strip(",")
    vf = (f"[0:v]setsar=1,format=yuv420p[b];[2:v]format=rgba,fps={fps},{esc(pop0.replace('t-', 'max(t,'+format(t0,'.3f')+')-'))}[p];[3:v]format=rgba,fps={fps},{esc(pop1.replace('t-', 'max(t,'+format(t1,'.3f')+')-'))}[q];"
          f"[b][p]overlay=x=(W-w)/2:y=1392-h/2:enable='between(t,{t0:.3f},{t1:.3f})'[x];[x][q]overlay=x=(W-w)/2:y=1392-h/2:enable='gt(t,{t1:.3f})',ass={T}/{red}.ass:fontsdir={os.path.dirname(kit.BLACK)}[v0]")
    cmd = ["ffmpeg", "-v", "error", "-y", "-i", base, "-i", f"{T}/{red}.wav", "-loop", "1", "-t", f"{D:.3f}", "-i", f"{T}/{red}0.png", "-loop", "1", "-t", f"{D:.3f}", "-i", f"{T}/{red}1.png"]
    if adelanto(f"{T}/ad.png"):
        tz = END - .28; cmd += ["-loop", "1", "-t", f"{D:.3f}", "-i", f"{T}/ad.png"]
        vf = vf.replace("[0:v]setsar=1,format=yuv420p[b]", f"[0:v]setsar=1,format=yuv420p[b0];[4:v]format=rgba,fps={fps}[ad];[b0][ad]overlay=x=(W-w)/2:y=(H-h)/2-120:enable='gte(t,{tz:.3f})'[b]")
    if red in ("facebook", "tiktok"):
        k4 = cmd.count("-i"); cmd += ["-loop", "1", "-framerate", fps, "-t", "0.2", "-i", f"publicados/miniaturas/{red}/{n}_{red}.jpg"]
        vf += f";[{k4}:v]scale=1080:1920,setsar=1,format=yuv420p[m];[m][v0]concat=n=2:v=1:a=0[v];[1:a]adelay=200:all=1[a]"
    else: vf += ";[v0]null[v];[1:a]anull[a]"
    cmd += ["-filter_complex", vf, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "19", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", f"{T}/{red}.mp4"]
    subprocess.run(cmd, check=True); os.replace(f"{T}/{red}.mp4", f"publicados/{n}_{red}.mp4") if os.stat(T).st_dev == os.stat("publicados").st_dev else subprocess.run(["mv", f"{T}/{red}.mp4", f"publicados/{n}_{red}.mp4"], check=True)
    print(n, red, "voz x%.3f" % v, "de %.2f a %.2f de %.2f s" % (ini, w[-1][2], D), "pico %.2f" % np.abs(o[:, i:]).max())
