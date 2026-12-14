"""Memes de 8-10 s con el muñeco del canal. Uso: python make_meme.py [nombre ...]"""
import os, sys, subprocess, numpy as np, wave
from PIL import Image, ImageDraw, ImageFont
HERE = os.path.dirname(os.path.abspath(__file__)); ROOT = os.path.dirname(os.path.dirname(HERE))
FONT = os.path.join(ROOT, "ESPANOL/centavo-short/fonts/ArchivoBlack-Regular.ttf")
OUT = os.path.join(HERE, "salida"); TMP = os.path.join(HERE, "tmp"); os.makedirs(OUT, exist_ok=True); os.makedirs(TMP, exist_ok=True)
W, H, TOP, SY = 1080, 1920, 520, 440        # caja blanca arriba; recorte de la escena desde y=440
SR = 44100
# beats: (render, t0, t1, velocidad, duración final, texto, resaltado)
MEMES = {
 "pago": dict(sfx="trombon", beats=[
   ("aguinaldo", 37.85, 40.30, 0.85, 2.9, "YO EL DÍA\nDE PAGO", None),
   ("aguinaldo", 49.10, 54.60, 1.0, 5.0, "YO 3 DÍAS\nDESPUÉS", None)]),
 "cafecito": dict(sfx="caja", beats=[
   ("cafe", 0.15, 1.95, 0.7, 3.0, "YO: \"SOLO ES UN\nCAFECITO DE $50\"", None),
   ("cafe", 5.05, 6.30, 0.6, 5.0, "EL CAFECITO\nEN UN AÑO:\n$18.250", "$18.250")]),
 "tarjeta": dict(sfx="dundun", nozoom=1, beats=[
   ("tarjeta", 28.15, 29.50, 0.6, 3.4, "YO PAGANDO TODO\nCON TARJETA", None),
   ("tarjeta", 29.85, 30.75, 0.5, 5.0, "YO CUANDO LLEGA\nEL ESTADO DE CUENTA", None)]),
 "suscripcion": dict(sfx="dundun", beats=[
   ("suscripciones", 0.3, 2.6, 0.8, 3.0, "YO: \"SOLO ES UNA\nSUSCRIPCIÓN MÁS\"", None),
   ("despido", 0.3, 1.9, 0.5, 5.0, "YO VIENDO QUE YA\nPAGO 5 SUSCRIPCIONES", None)]),
 "boleto": dict(sfx="trombon", beats=[
   ("loteria", 0.2, 2.4, 0.8, 2.9, "YO COMPRANDO MI\nBOLETO: \"ESTA VEZ SÍ\"", None),
   ("loteria", 33.5, 35.1, 0.5, 5.0, "YO DESPUÉS\nDEL SORTEO", None)]),
 "enero": dict(sfx="caja", beats=[
   ("cien", 0.4, 2.7, 0.8, 2.9, "YO EN DICIEMBRE\nGASTANDO EL\nAGUINALDO", None),
   ("despido", 58.4, 60.2, 0.5, 5.0, "YO EN ENERO", None)]),
 "credito": dict(sfx="trombon", nozoom=1, beats=[
   ("auto", 0.2, 3.0, 0.9, 3.0, "YO ESTRENANDO MI\nAUTO A CRÉDITO", None),
   ("auto", 29.1, 31.5, 0.6, 5.0, "MI AUTO CUANDO VE\nQUE FALTAN 59\nMENSUALIDADES", None)]),
 "semanal": dict(sfx="dundun", beats=[
   ("celular", 0.2, 1.7, 0.6, 2.9, "YO: \"SOLO $400 A LA\nSEMANA, QUÉ BARATO\"", None),
   ("celular", 53.4, 57.8, 1.0, 5.0, "YO CUANDO SUMO\nLAS 52 SEMANAS", None)]),
 "porhora": dict(sfx="caja", beats=[
   ("hora", 3.2, 4.6, 0.55, 2.9, "YO CUANDO ME\nPAGAN $12.000", None),
   ("hora", 55.9, 58.6, 0.6, 5.0, "YO CUANDO LO DIVIDO\nENTRE LAS HORAS\nQUE TRABAJÉ", None)]),
 "prestamo": dict(sfx="dundun", beats=[
   ("app", 0.0, 2.4, 0.8, 3.0, "YO PIDIENDO $3.000\nEN UNA APP:\n\"ES POQUITO\"", None),
   ("app", 38.0, 38.9, 0.3, 5.0, "YO 6 MESES DESPUÉS:\nDEBO $34.000", "DEBO $34.000")]),
 "aumento": dict(sfx="trombon", beats=[
   ("sueldo", 13.5, 14.9, 0.6, 2.9, "YO CUANDO ME SUBEN\nEL SUELDO 5 %", None),
   ("sueldo", 15.0, 16.4, 0.5, 5.0, "YO CUANDO VEO QUE\nTODO SUBIÓ 6 %", None)]),
 "casa": dict(sfx="dundun", beats=[
   ("hipoteca", 15.5, 16.6, 0.5, 2.9, "YO FIRMANDO MI\nCRÉDITO DE CASA", None),
   ("hipoteca", 17.0, 17.9, 0.4, 5.0, "YO CUANDO VEO QUE\nDE $20.644 CASI TODO\nES INTERÉS", None)]),
 "lunes": dict(sfx="trombon", beats=[
   ("empezar", 9.5, 12.0, 0.9, 3.0, "YO: \"EMPIEZO A\nAHORRAR EL LUNES\"", None),
   ("empezar", 37.4, 38.7, 0.45, 5.0, "YO 10 AÑOS DESPUÉS\nVIENDO LO QUE\nPERDÍ POR ESPERAR", None)]),
 "colchon": dict(sfx="caja", beats=[
   ("inflacion", 18.0, 20.0, 0.7, 2.9, "YO GUARDANDO MIS\n$100 EN EL COLCHÓN", None),
   ("inflacion", 22.0, 24.0, 0.6, 5.0, "YO UN AÑO DESPUÉS:\nYA NO ALCANZAN", None)]),
 "pagoluego": dict(sfx="dundun", beats=[
   ("deuda", 8.0, 8.9, 0.4, 2.9, "YO: \"ESA DEUDA\nLA PAGO LUEGO\"", None),
   ("deuda", 29.0, 30.5, 0.5, 5.0, "MI DEUDA 5 AÑOS\nDESPUÉS:\n$105.196", "$105.196")]),
 "billete20": dict(sfx="caja", beats=[
   ("billetes", 16.5, 17.8, 0.5, 2.9, "YO GUARDANDO $20\nCADA DÍA PARA\nJUNTAR UN MILLÓN", None),
   ("billetes", 27.0, 28.9, 0.6, 5.0, "YO CUANDO CALCULO\nQUE LLEGO EN\n137 AÑOS", "137 AÑOS")]),
 "diciembre": dict(sfx="trombon", beats=[
   ("reto52", 17.0, 17.9, 0.4, 2.9, "YO EN ENERO:\n\"ESTE AÑO\nSÍ AHORRO\"", None),
   ("reto52", 39.0, 39.9, 0.4, 5.0, "YO EN DICIEMBRE\nCUANDO TOCA\nGUARDAR $10.100", "GUARDAR $10.100")]),
 "cuenta": dict(sfx="trombon", beats=[
   ("invito", 3.1, 4.6, 0.5, 2.9, "YO: \"TRANQUILOS,\nINVITO YO\"", None),
   ("invito", 53.1, 55.5, 0.48, 5.0, "YO CUANDO LLEGA\nLA CUENTA:\nS/ 300", "S/ 300")]),
 "amigo": dict(sfx="dundun", beats=[
   ("billetera", 37.1, 38.8, 0.6, 2.9, "MI AMIGO: \"UY,\nME OLVIDÉ\nLA BILLETERA\"", None),
   ("billetera", 53.3, 54.9, 0.4, 5.0, "YO CUANDO VEO QUE\nESE AMIGO ME COSTÓ\nCASI S/ 8.000", "CASI S/ 8.000")]),
 "barato": dict(sfx="caja", beats=[
   ("dosxuno", 16.45, 18.1, 0.6, 2.9, "YO COMPRANDO EL 2X1:\n\"ESTÁ BARATÍSIMO\"", None),
   ("dosxuno", 50.3, 52.9, 0.6, 5.0, "YO EN CASA CON\n12 LATAS DE SOPA\nQUE NO NECESITABA", None)]),
 "app30": dict(sfx="caja", beats=[
   ("delivery", 6.1, 7.5, 0.48, 2.9, "YO: \"SOLO SON S/ 30,\nPIDO DELIVERY\"", None),
   ("delivery", 55.0, 56.8, 0.4, 5.0, "YO CUANDO SUMO\nTODO EL AÑO:\nS/ 4.680", "S/ 4.680")]),
 "descuento": dict(sfx="dundun", beats=[
   ("tarjetacaja", 16.3, 18.7, 0.8, 2.9, "YO SACANDO LA TARJETA\nPOR 10 % DE\nDESCUENTO", None),
   ("tarjetacaja", 25.0, 27.9, 0.6, 5.0, "YO UN AÑO DESPUÉS:\nDEBO S/ 400", "DEBO S/ 400")]),
 "estreno": dict(sfx="trombon", nozoom=1, beats=[
   ("vecino", 4.3, 6.0, 0.6, 2.9, "MI VECINO ESTRENANDO\nAUTO DE S/ 80.000", None),
   ("vecino", 29.0, 31.9, 0.6, 5.0, "SU AUTO 5 AÑOS\nDESPUÉS: VALE\nLA MITAD", "LA MITAD")]),
 "horas": dict(sfx="trombon", beats=[
   ("horasextra", 4.2, 5.9, 0.6, 2.9, "YO HACIENDO HORAS\nEXTRA TODA\nLA SEMANA", None),
   ("horasextra", 56.0, 57.9, 0.4, 5.0, "YO CUANDO ME LAS\nPAGAN COMO\nHORA NORMAL", None)]),
}

def caption(text, hi, path):
    im = Image.new("RGBA", (W, H), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    d.rectangle((0, 0, W, TOP), fill=(255, 255, 255, 255))
    lines = text.split("\n"); px = 96
    while True:
        f = ImageFont.truetype(FONT, px)
        if max(d.textlength(l, font=f) for l in lines) <= 980 and len(lines) * px * 1.18 <= TOP - 70: break
        px -= 2
    lh = px * 1.18; y = (TOP - lh * len(lines)) / 2 + 8
    for l in lines:
        col = (230, 30, 35) if hi and l.strip() == hi else (15, 15, 15)
        d.text((W / 2, y + lh / 2), l, font=f, fill=col, anchor="mm"); y += lh
    f2 = ImageFont.truetype(FONT, 34)
    d.text((W / 2, H - 70), "@Dinero_En_1_Minuto", font=f2, fill=(255, 255, 255), anchor="mm", stroke_width=5, stroke_fill=(0, 0, 0))
    im.save(path)

# ---------- sonido sintetizado ----------
def tone(f, d, kind="sq", v=0.3, vib=0):
    t = np.arange(int(SR * d)) / SR; ph = 2 * np.pi * np.cumsum(f * (1 + vib * np.sin(2 * np.pi * 5.5 * t))) / SR
    w = np.sign(np.sin(ph)) if kind == "sq" else (2 * ((ph / (2 * np.pi)) % 1) - 1 if kind == "saw" else np.sin(ph))
    env = np.minimum(1, t / 0.01) * np.minimum(1, (d - t) / 0.04).clip(0)
    return v * w * env
def place(buf, x, at):
    i = int(at * SR); n = min(len(x), len(buf) - i); buf[i:i + n] += x[:n]
def happy(buf, dur):
    notes = [523, 659, 784, 1047, 784, 659]; step = 60 / 132 / 2
    k = 0; t = 0
    while t < dur - step:
        place(buf, tone(notes[k % 6], step * 0.9, "sq", 0.10), t)
        if k % 2 == 0: place(buf, tone(notes[0] / 4, step * 0.9, "sin", 0.25), t)
        k += 1; t += step
def scratch(buf, at):
    n = int(SR * 0.35); t = np.arange(n) / SR; noise = np.random.default_rng(1).standard_normal(n)
    f = 2500 * np.exp(-t * 6); s = np.sin(2 * np.pi * np.cumsum(f) / SR) * noise * np.exp(-t * 5) * 0.35
    place(buf, s, at)
def boom(buf, at):
    t = np.arange(int(SR * 0.8)) / SR; place(buf, 0.8 * np.sin(2 * np.pi * np.cumsum(90 * np.exp(-t * 4)) / SR) * np.exp(-t * 4), at)
def trombone(buf, at):
    for i, (f, d) in enumerate([(466, .45), (440, .45), (415, .45), (392, 1.4)]):
        place(buf, tone(f / 2, d, "saw", 0.22, vib=0.02 if i == 3 else 0), at); at += d
def caja(buf, at):
    place(buf, tone(2637, 0.08, "sin", 0.4), at); place(buf, tone(3136, 0.6, "sin", 0.35) * np.exp(-np.arange(int(SR * .6)) / SR * 6), at + 0.08)
    rng = np.random.default_rng(2); place(buf, rng.standard_normal(int(SR * .12)) * 0.15, at)
def dundun(buf, at):
    for i, (f, d) in enumerate([(110, .35), (104, .35), (98, 1.6)]):
        x = tone(f, d, "saw", 0.3) + tone(f * 1.5, d, "saw", 0.15); place(buf, x, at); boom(buf, at); at += d + 0.08

def audio(name, cfg, d1, total, path):
    buf = np.zeros(int(SR * total)); happy(buf, d1)
    s = cfg["sfx"]
    if s == "trombon": scratch(buf, d1 - 0.1); boom(buf, d1); trombone(buf, d1 + 0.5)
    if s == "caja": caja(buf, d1); boom(buf, d1 + 0.7); trombone(buf, d1 + 1.0)
    if s == "dundun": scratch(buf, d1 - 0.1); dundun(buf, d1 + 0.05)
    buf = buf / max(1e-6, np.abs(buf).max()) * 0.85
    with wave.open(path, "wb") as w:
        w.setnchannels(1); w.setsampwidth(2); w.setframerate(SR); w.writeframes((buf * 32767).astype(np.int16).tobytes())

def build(name):
    cfg = MEMES[name]; parts = []
    for i, (src, t0, t1, sp, dur, txt, hi) in enumerate(cfg["beats"]):
        cap = os.path.join(TMP, f"{name}_{i}.png"); caption(txt, hi, cap)
        vid = os.path.join(ROOT, f"canal/{src}/out/v1.mp4"); out = os.path.join(TMP, f"{name}_{i}.mp4")
        zoom = "scale=w='trunc(1080*(1+0.05*t)/2)*2':h=-2:eval=frame," if i and not cfg.get("nozoom") else ""
        vf = (f"[0:v]trim={t0}:{t1},setpts=(PTS-STARTPTS)/{sp},fps=30,tpad=stop_mode=clone:stop_duration=10,trim=0:{dur},"
              f"crop=1080:{H - TOP}:0:{SY},{zoom}crop=1080:{H - TOP},"
              f"pad=1080:1920:0:{TOP}:white" + (",fade=in:st=0:d=0.18:color=white" if i else "") + "[v];[v][1:v]overlay=0:0,format=yuv420p")
        subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", vid, "-i", cap, "-filter_complex", vf, "-t", str(dur), "-an",
                        "-c:v", "libx264", "-crf", "18", "-r", "30", out], check=True)
        parts.append(out)
    d1 = cfg["beats"][0][4]; total = sum(b[4] for b in cfg["beats"])
    wav = os.path.join(TMP, f"{name}.wav"); audio(name, cfg, d1, total, wav)
    lst = os.path.join(TMP, f"{name}.txt"); open(lst, "w").write("".join(f"file '{p}'\n" for p in parts))
    final = os.path.join(OUT, f"meme_{name}.mp4")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "concat", "-safe", "0", "-i", lst, "-i", wav, "-c:v", "copy",
                    "-af", "loudnorm=I=-14:TP=-1.5", "-c:a", "aac", "-b:a", "192k", "-ar", "48000", "-shortest", final], check=True)
    print("OK", final, round(total, 2), "s")

for n in (sys.argv[1:] or MEMES): build(n)
