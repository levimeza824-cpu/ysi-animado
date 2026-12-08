# Música de "Zaqueo": gancho -> el cobrador odiado -> Jesús en Jericó -> corre y trepa (gracioso) -> suspenso -> "Zaqueo, baja" -> murmuran -> alegría y devolución -> salvación -> enseñanza -> adelanto Anunciación -> CTA.
# Uso: PY make_sound.py -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, pluck, glock, timpani, cymbal, m2f

TOTAL = 154.2
CTA_AT = 148.88
r = rng(13)
N = ns(TOTAL)
voz, sr = read_wav(os.path.join(HERE, "voice", "voice_full48.wav"))
assert sr == SR
voz = st(voz)
V = np.zeros((2, N)); L = min(N, voz.shape[1]); V[:, :L] = voz[:, :L]


def put(buf, x, at, g=1.0):
    place(buf, st(x), at, g)


Dm, Bb, F, C, Gm, A, D, G, Em, Bm = ([50, 57, 62, 65], [46, 53, 58, 62], [41, 53, 57, 60], [48, 55, 60, 64], [43, 55, 58, 62],
                                     [45, 52, 57, 61], [50, 57, 62, 66], [43, 55, 59, 62], [40, 52, 55, 59], [47, 54, 59, 62])
SECT = []


def run(a, b, chords, vel):
    step = (b - a) / len(chords)
    for k, ch in enumerate(chords):
        SECT.append((a + k * step, a + (k + 1) * step, ch, vel))


run(0.0, 8.0, [Dm, Bb, F, A], 0.38)                  # gancho: el más odiado se subió a un árbol
run(8.0, 31.0, [Dm, Gm, A, Dm, Bb, Gm, A, Dm], 0.34)  # Zaqueo, cobrador, Roma, rico y solo
run(31.0, 42.9, [F, C, Bb, C], 0.42)                 # Jesús entra a Jericó, la multitud
run(42.9, 62.9, [D, G, D, A, D, G, D, A], 0.48)      # corre y se sube al árbol (gracioso)
SECT.append((62.9, 67.3, [38, 45], 0.26))            # Jesús llega y se detiene (suspenso)
run(67.3, 74.8, [F, C, Bb, F], 0.46)                 # "Zaqueo, baja rápido"
run(74.8, 85.7, [Dm, A, Gm, A], 0.38)                # la gente murmura
run(85.7, 99.2, [D, G, Em, A, D, G], 0.52)           # baja con alegría, devuelve cuatro veces
run(99.2, 116.8, [F, C, Dm, Bb, F, C], 0.42)         # dato de la ley y la mirada de Jesús
run(116.8, 131.1, [D, G, Em, A, D, G], 0.52)         # "Hoy ha llegado la salvación"
run(131.1, 141.5, [G, D, Em, A], 0.46)               # enseñanza
run(141.5, 148.9, [Bm, G, Em, A], 0.42)              # adelanto: la Anunciación
run(148.9, TOTAL, [D, G], 0.5)                       # llamado a la acción


M = np.zeros((2, N))
for a, b, ch, v in SECT:
    put(M, pad([m2f(m) for m in ch], b - a + 1.2, vel=v, r=r, att=0.9, rel=1.4, warm=1300, detune=6.0), a)


def arp(a, b, ch, step, vel):
    notes = [m + 12 for m in ch] + [ch[1] + 24]
    k = 0; t = a
    while t < b - 0.1:
        put(M, pluck(m2f(notes[k % len(notes)]), vel=vel, r=r, dur=1.6, bright=0.35), t, 0.8)
        t += step; k += 1


for a, b, ch, v in SECT:
    if 42.9 <= a < 62.9 or 85.7 <= a < 99.2:
        arp(a, b, ch, 0.36, 0.5)          # saltitos: corre, trepa, baja feliz
    elif 31.0 <= a < 42.9 or 116.8 <= a < 131.1 or a >= 148.9:
        arp(a, b, ch, 0.5, 0.44)
    elif a < 31.0 or 99.2 <= a < 116.8 or 131.1 <= a:
        arp(a, b, ch, 0.8, 0.34)
# brillos: "Zaqueo, baja", "lleno de alegría", "cuatro veces", "Hoy ha llegado la salvación", "Jesús sabe tu nombre", ángel, CTA
for at in (70.4, 87.9, 97.6, 118.4, 137.24, 143.28, CTA_AT - 0.05):
    for k, m in enumerate([74, 78, 81, 86, 90]):
        put(M, glock(m2f(m), vel=0.35, r=r, dur=2.2), at + k * 0.09, 0.6)
    put(M, cymbal(0.25, r, dur=4.0, bright=0.3), at - 1.2, 0.5)
for at, v in ((8.08, 0.6), (19.12, 0.7), (39.2, 0.5), (66.24, 0.75), (74.8, 0.6), (83.2, 0.55)):
    put(M, timpani(m2f(26), vel=v, r=r, dur=2.5), at)

# multitud de Jericó
mur = sum(bp(r.standard_normal(N), f, f * 1.8, 2) * (0.5 + smooth_noise(N, r, 3.5 + k)) for k, f in enumerate((300, 520, 900)))
crowd_env = curve(N, [(0, 0.5), (4.6, 0.5), (5.4, 0.0), (33.3, 0.0), (34.0, 0.8), (42.8, 0.8), (43.5, 0.3), (49.5, 0.3), (50.5, 0.0),
                      (62.9, 0.0), (63.6, 0.6), (66.2, 0.6), (66.9, 0.0), (74.7, 0.0), (75.3, 0.9), (85.6, 0.9), (86.3, 0.2),
                      (99.0, 0.2), (99.6, 0.0), (TOTAL, 0.0)])
CROWD = widen(mur * crowd_env, r, 13, 0.9)

env_v = np.abs(V).max(0)
k = ns(0.25)
env_v = np.convolve(env_v, np.ones(k) / k, "same")
duck = 1 - 0.4 * np.clip(env_v / (env_v.max() * 0.25), 0, 1)
M = norm_to(M, -27, "integrated")
CROWD = norm_to(CROWD, -36, "integrated")
mix = V + (M + CROWD) * duck[None, :]
mix = norm_to(mix, -14, "integrated")
pk = np.abs(mix).max()
if pk > 0.95:
    mix *= 0.95 / pk
fo = ns(1.0); mix[:, -fo:] *= np.linspace(1, 0, fo)[None, :]
os.makedirs(os.path.join(HERE, "sound"), exist_ok=True)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("mix.wav", TOTAL, "s | LUFS", round(integrated(mix), 1), "| pico", round(20 * np.log10(np.abs(mix).max()), 1))
