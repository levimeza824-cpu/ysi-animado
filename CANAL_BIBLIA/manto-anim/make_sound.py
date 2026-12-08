# Música emotiva de "La mujer que tocó el manto": arpa (pluck) + cuerdas (pad), murmullo de multitud, brillo al tocar el manto,
# silencio en "¿Quién me ha tocado?", tensión antes de la confesión, resolución en mayor en "Hija", sombra al final (Jairo).
# Uso: PY make_sound.py -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
MANTO = os.path.join(HERE, "..", "..", "HIPERREAL", "manto")
CTA_AT = 133.0
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, pluck, glock, timpani, cymbal, m2f

TOTAL = 138.4
r = rng(5)
N = ns(TOTAL)
voz, sr = read_wav(os.path.join(MANTO, "voice", "voice_sr.wav"))
assert sr == SR
voz = st(voz)
V = np.zeros((2, N)); L = min(N, voz.shape[1], ns(132.9)); V[:, :L] = voz[:, :L]
cta, _ = read_wav(os.path.join(HERE, "voice", "cta.wav")); place(V, st(cta), CTA_AT, 1.0)


def put(buf, x, at, g=1.0):
    place(buf, st(x), at, g)


# acordes (midi) por sección: (inicio, fin, acorde, vel)
Dm, Bb, F, C, Gm, A, D, G, Em = [50, 57, 62, 65], [46, 53, 58, 62], [41, 53, 57, 60], [48, 55, 60, 64], [43, 55, 58, 62], [45, 52, 57, 61], [50, 57, 62, 66], [43, 55, 59, 62], [40, 52, 55, 59]
SECT = []
t0 = 0.0
for ch in [Dm, Bb, F, C] * 2 + [Dm, Bb, Gm, A]:        # 0–41.9 la enfermedad (triste)
    SECT.append((t0, t0 + 3.5, ch, 0.35)); t0 += 3.5
SECT[-1] = (SECT[-1][0], 41.9, A, 0.35)
t0 = 41.9
for ch in [F, C, Dm, Bb, F, C, Gm, A]:                  # 41.9–67.3 esperanza, se acerca
    SECT.append((t0, t0 + 3.18, ch, 0.42)); t0 += 3.18
SECT.append((67.28, 75.8, D, 0.55)); SECT.append((70.0, 75.8, G, 0.0))  # milagro (mayor)
# 75.8–80.0 Jesús se detiene: un solo pedal grave; 80–91.9 diálogo, casi nada
SECT.append((75.8, 81.4, [38, 45], 0.32))
SECT.append((87.2, 91.9, [38, 45, 50], 0.25))
t0 = 91.9                                               # tensión: confesión
for ch in [Dm, Bb, Gm, A, Dm, A]:
    SECT.append((t0, t0 + 2.9, ch, 0.38)); t0 += 2.9
SECT.append((109.76, 113.6, D, 0.6)); SECT.append((113.6, 116.8, G, 0.55)); SECT.append((116.8, 119.9, D, 0.55))  # "Hija"
SECT.append((119.9, 124.0, Bb, 0.45)); SECT.append((124.0, 128.1, Gm, 0.5)); SECT.append((128.1, 132.8, A, 0.45))  # Jairo
SECT.append((132.8, 135.6, D, 0.5)); SECT.append((135.6, TOTAL, G, 0.45))  # llamado a la acción

M = np.zeros((2, N))
for a, b, ch, v in SECT:
    if v <= 0:
        continue
    put(M, pad([m2f(m) for m in ch], b - a + 1.2, vel=v, r=r, att=0.9, rel=1.4, warm=1300, detune=6.0), a)
# arpa: arpegio suave en las secciones con movimiento
def arp(a, b, ch, step, vel):
    notes = [m + 12 for m in ch] + [ch[1] + 24]
    k = 0; t = a
    while t < b - 0.1:
        put(M, pluck(m2f(notes[k % len(notes)]), vel=vel, r=r, dur=1.6, bright=0.35), t, 0.8)
        t += step; k += 1
for a, b, ch, v in SECT:
    if 41.9 <= a < 67.3:
        arp(a, b, ch, 0.53, 0.45)
    elif a < 41.9:
        arp(a, b, ch, 0.88, 0.35)
    elif 109.7 <= a < 119.9 or a >= 132.8:
        arp(a, b, ch, 0.44, 0.5)
# brillo al tocar el manto y al decir "Hija"
for at in (67.4, 109.85, 132.95):
    for k, m in enumerate([74, 78, 81, 86, 90]):
        put(M, glock(m2f(m), vel=0.35, r=r, dur=2.2), at + k * 0.09, 0.6)
    put(M, cymbal(0.25, r, dur=4.0, bright=0.3), at - 1.2, 0.5)
# latidos suaves (tensión) mientras decide confesar
for at in np.arange(91.9, 96.4, 0.85):
    put(M, timpani(m2f(26), vel=0.35, r=r, dur=0.7), at)
    put(M, timpani(m2f(26), vel=0.25, r=r, dur=0.7), at + 0.24)
# golpe grave en "Tu hija ha muerto"
put(M, timpani(m2f(26), vel=0.8, r=r, dur=3.0), 126.5)

# multitud: murmullo (ruido filtrado con modulación de voces) en las escenas de gente
n_ = N
mur = sum(bp(r.standard_normal(n_), f, f * 1.8, 2) * (0.5 + smooth_noise(n_, r, 3.5 + k)) for k, f in enumerate((300, 520, 900)))
crowd_env = curve(N, [(0, 0.5), (3.4, 0.25), (6.4, 0.0), (44.8, 0.0), (45.5, 0.9), (75.8, 0.9), (76.6, 0.0), (81.5, 0.0), (82.2, 0.6),
                      (87.2, 0.6), (88.0, 0.0), (103.2, 0.0), (103.6, 0.4), (105.0, 0.4), (105.6, 0.0), (115.8, 0.0), (116.4, 0.6),
                      (124.0, 0.6), (125.0, 0.0), (TOTAL, 0.0)])
CROWD = widen(mur * crowd_env, r, 13, 0.9)
# viento suave en las escenas de soledad
wind = lp(colored(N, r, slope=-1.0), 700, 2) * (0.4 + 0.6 * smooth_noise(N, r, 0.25))
wind_env = curve(N, [(0, 0.0), (6.0, 0.0), (6.6, 1.0), (32.9, 1.0), (33.5, 0.3), (44.0, 0.3), (44.8, 0.0), (126.0, 0.0), (127.0, 0.8), (132.4, 0.8), (133.2, 0.0), (TOTAL, 0.0)])
WIND = widen(wind * wind_env, r, 15, 0.8)

env_v = np.abs(V).max(0)
k = ns(0.25)
env_v = np.convolve(env_v, np.ones(k) / k, "same")
duck = 1 - 0.4 * np.clip(env_v / (env_v.max() * 0.25), 0, 1)
M = norm_to(M, -27, "integrated")
CROWD = norm_to(CROWD, -36, "integrated")
WIND = norm_to(WIND, -38, "integrated")
mix = V + (M + CROWD + WIND) * duck[None, :]
mix = norm_to(mix, -14, "integrated")
pk = np.abs(mix).max()
if pk > 0.95:
    mix *= 0.95 / pk
fo = ns(1.2); mix[:, -fo:] *= np.linspace(1, 0, fo)[None, :]
os.makedirs(os.path.join(HERE, "sound"), exist_ok=True)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("mix.wav", TOTAL, "s | LUFS", round(integrated(mix), 1), "| pico", round(20 * np.log10(np.abs(mix).max()), 1))
