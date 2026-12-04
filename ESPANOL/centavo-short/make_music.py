"""Música del short del centavo (hecha por código, sin derechos de terceros).
Uso: python make_music.py  -> sound/musica.wav (solo música) y sound/prueba_con_voz.mp3 (música + voz)
Los tiempos de las secciones son aproximados (pausas de la voz); en la edición final se atan a las palabras."""
import os, sys, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import SR, rng, place, write_wav, lp, hp, norm_to, integrated, dbg
from instruments import m2f, pluck, glock, pad, snare, snare_roll, cymbal, brass, timpani, triangle
import sfx_gen as fx

P = lambda *a: os.path.join(HERE, *a)
os.makedirs(P("sound"), exist_ok=True)
VOZ = 58.64
TOTAL = 61.2
# momentos (s) de la voz, medidos con el alineador (voice/words_raw.json)
T_ELIGE, T_DIAS, T_VEINTE, T_RARO, T_25, T_28, T_30, T_IDEA, T_FINAL = 8.13, 12.48, 22.34, 27.04, 34.96, 37.88, 41.88, 45.79, 55.37
BPM = 100.0
B = 60 / BPM
r = rng(11)
mus = np.zeros((2, int(TOTAL * SR) + SR))

def beats(t0, t1):
    k = int(np.ceil(t0 / B))
    while k * B < t1:
        yield k, k * B
        k += 1

# acordes (midi): I - vi - IV - V en Do, y en Re para el clímax
DO = [[48, 55, 64], [45, 52, 60], [41, 48, 57], [43, 50, 59]]
RE = [[c + 2 for c in ch] for ch in DO]

# --- A (0 - 8,1 s): concurso de TV, tensión: bajo pulsado + tic-tac del reloj al final
for k, t in beats(0, T_ELIGE):
    ch = DO[(k // 4) % 4]
    place(mus, pluck(m2f(ch[0] - 12), 0.8, r, 0.5), t, 0.9)
    if k % 2: place(mus, pluck(m2f(ch[2] + 12), 0.4, r, 0.4), t, 0.5)
for i, t in enumerate(np.arange(5.2, T_ELIGE, 0.5)):            # "tienes tres segundos": reloj
    place(mus, fx.clink(r, 2400 if i % 2 else 1800, 0.06), t, 0.6)
place(mus, timpani(m2f(43), 0.8, r), T_ELIGE - 0.05, 0.8)

# --- B (8,1 - 19,8 s): días 1 a 15, juguetón y chiquito: pizzicato + glock suelto
mel = [72, 76, 79, 76, 74, 77, 81, 77, 72, 76, 79, 84, 83, 79, 74, 71]
for k, t in beats(T_ELIGE, T_VEINTE):
    ch = DO[(k // 4) % 4]
    place(mus, pluck(m2f(ch[0] - 12), 0.75, r, 0.6), t, 0.9)
    place(mus, pluck(m2f(ch[1]), 0.35, r, 0.4), t + B / 2, 0.5)
    place(mus, pluck(m2f(ch[2]), 0.35, r, 0.4), t + B / 2, 0.5)
    if k % 2 == 0: place(mus, glock(m2f(mel[(k // 2) % len(mel)]), 0.35, r, 1.0), t, 0.35)
for t in (T_DIAS, 14.37, 16.98):                                      # cada "día" un tilín
    place(mus, triangle(0.4, r, 1.0), t, 0.5)

# --- C (19,8 - 35 s): empieza a crecer: pad + caja + bajo más firme
for i, (k, t) in enumerate(beats(T_VEINTE, T_25)):
    ch = DO[(k // 4) % 4]
    place(mus, pluck(m2f(ch[0] - 12), 0.85, r, 0.6), t, 1.0)
    if k % 4 == 0:
        place(mus, pad([m2f(n) for n in ch], 4 * B, 0.5 + 0.3 * (t - T_VEINTE) / (T_25 - T_VEINTE), r, 0.4, 0.5), t, 0.7)
    if k % 2 == 1: place(mus, snare(0.35 + 0.3 * (t - T_VEINTE) / (T_25 - T_VEINTE), r, 0.2), t, 0.5)
    if t >= T_RARO and k % 2 == 0: place(mus, glock(m2f(mel[(k // 2) % len(mel)] + 12), 0.4, r, 0.8), t, 0.3)
place(mus, fx.whoosh(1.2, r, peak=0.8), T_RARO - 1.0, 0.6)       # "algo raro"

# --- D (35 - 40,75 s): días 25 y 28: redoble que sube
for t, v in snare_roll(T_25, T_30 - 0.05, 0.15, 0.9, r):
    place(mus, snare(v, r, 0.12, buzz=True), t, 0.5)
for k, t in beats(T_25, T_30):
    ch = DO[3]
    place(mus, brass(m2f(ch[0] - 12 + (k % 4)), B * 0.8, 0.5 + 0.4 * (t - T_25) / (T_30 - T_25), r, "tuba"), t, 0.45)
place(mus, timpani(m2f(43), 0.9, r), T_28, 0.8)

# --- E (40,75 - 45,8 s): día treinta: platillo + metales en Re (sube un tono)
place(mus, cymbal(0.9, r, 3.0), T_30, 0.8)
place(mus, timpani(m2f(38), 1.0, r), T_30, 1.0)
for i, n in enumerate([62, 66, 69, 74]):
    place(mus, brass(m2f(n), 1.6, 0.9, r, "horn"), T_30 + i * 0.03, 0.35)
for k, t in beats(T_30 + B * 2, T_IDEA):
    ch = RE[(k // 4) % 4]
    place(mus, pluck(m2f(ch[0] - 12), 0.85, r, 0.5), t, 0.9)
    if k % 2 == 1: place(mus, snare(0.6, r, 0.2), t, 0.5)
    if k % 4 == 0: place(mus, pad([m2f(n) for n in ch], 4 * B, 0.7, r, 0.2, 0.4), t, 0.7)
    place(mus, glock(m2f(74 + [0, 4, 7, 12][k % 4]), 0.4, r, 0.8), t, 0.3)

# --- F (45,8 - 55,4 s): la lección: tranquilo, pad + glock lento
for k, t in beats(T_IDEA, T_FINAL):
    ch = RE[(k // 4) % 4]
    if k % 4 == 0: place(mus, pad([m2f(n) for n in ch], 4 * B, 0.45, r, 0.6, 0.8), t, 0.8)
    place(mus, pluck(m2f(ch[0] - 12), 0.55, r, 0.6), t, 0.7)
    if k % 2 == 0: place(mus, glock(m2f(ch[2] + 12), 0.25, r, 1.2), t, 0.3)

# --- G (55,4 - final): golpe final y cola de 2 s (cierre visual)
for k, t in beats(T_FINAL, VOZ + 0.4):
    place(mus, pluck(m2f(RE[0][0] - 12), 0.7, r, 0.5), t, 0.8)
    if k % 2 == 1: place(mus, snare(0.5, r, 0.2), t, 0.4)
END = VOZ + 0.45
place(mus, cymbal(0.8, r, 2.6), END, 0.7)
place(mus, timpani(m2f(38), 1.0, r), END, 1.0)
for n in (50, 57, 62, 66):
    place(mus, brass(m2f(n), 1.2, 0.85, r, "stab"), END, 0.3)
place(mus, glock(m2f(86), 0.5, r, 2.0), END + 0.3, 0.4)

mus = mus[:, :int(TOTAL * SR)]
fade = np.ones(mus.shape[1]); n = int(0.8 * SR); fade[-n:] = np.linspace(1, 0, n)
mus *= fade
mus = lp(mus, 9000)
mus = norm_to(mus, -16.0, "integrated")
mus *= min(1.0, 0.89 / np.max(np.abs(mus)))
write_wav(P("sound", "musica.wav"), mus)

# prueba con la voz: música 15 dB debajo de la voz
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", P("voice", "original.mp3"), "-ar", str(SR), "-ac", "2", P("sound", "_voz.wav")], check=True)
from dsp import read_wav
v, _ = read_wav(P("sound", "_voz.wav"))
mix = np.zeros_like(mus); mix[:, :min(v.shape[1], mix.shape[1])] = v[:, :mix.shape[1]]
lv, lm = integrated(mix), integrated(mus)
mix = mix + mus * dbg((lv - 15) - lm)
mix *= 0.95 / np.max(np.abs(mix))
write_wav(P("sound", "_prueba.wav"), mix)
for src, dst in (("musica.wav", "musica.mp3"), ("_prueba.wav", "prueba_con_voz.mp3")):
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", P("sound", src), "-af", "loudnorm=I=-14:TP=-1",
                    "-ar", "44100", "-b:a", "192k", P("sound", dst)], check=True)
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", P("sound", "_prueba.wav"), "-af", "loudnorm=I=-14:TP=-1",
                "-ar", "48000", P("sound", "mix.wav")], check=True)
os.remove(P("sound", "_voz.wav")); os.remove(P("sound", "_prueba.wav"))
print("listo: sound/musica.mp3 y sound/prueba_con_voz.mp3")
