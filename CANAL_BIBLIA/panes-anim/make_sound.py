# Música de "Los cinco panes y los dos peces": misterio (gancho) -> duelo por Juan -> multitud y compasión -> problema
# -> el niño -> bendición -> milagro en mayor -> rey/oración -> tormenta (adelanto) -> CTA.
# Uso: PY make_sound.py -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, pluck, glock, timpani, cymbal, m2f

TOTAL = 144.8
CTA_AT = 139.84
r = rng(11)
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


run(0.0, 8.9, [Dm, A, Bb, A], 0.38)                # gancho: el único milagro en los 4 evangelios
run(8.9, 19.5, [Dm, Bb, Gm, A], 0.32)              # noticia de Juan el Bautista
run(19.5, 33.0, [F, C, Dm, Bb, F, C], 0.4)         # la gente corre, compasión, sanaciones
run(33.0, 54.5, [Dm, A, Gm, A, Dm, A], 0.36)       # el problema: no hay comida
run(54.5, 73.1, [F, C, Bb, C, F, C], 0.42)         # el niño y sus panes de cebada
run(73.1, 84.9, [Bb, C, Dm, C], 0.48)              # se sientan, bendice y parte
run(84.9, 113.4, [D, G, D, A, D, G, Em, A, D, G], 0.55)   # el pan no se acaba
run(113.4, 126.9, [G, D, Em, A], 0.45)             # quieren hacerlo rey / ora / enseñanza
run(126.9, 139.8, [Dm, Bb, Gm, A], 0.42)           # tormenta (adelanto)
run(139.8, TOTAL, [D, G], 0.5)                     # llamado a la acción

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
    if a < 8.9 or 19.5 <= a < 33.0 or 54.5 <= a < 84.9:
        arp(a, b, ch, 0.6, 0.4)
    elif 84.9 <= a < 113.4 or a >= 139.8:
        arp(a, b, ch, 0.44, 0.48)
    elif 113.4 <= a < 126.9:
        arp(a, b, ch, 0.8, 0.35)
# brillos: gancho, "la merienda de un niño", "Tomó los cinco panes", "el pan no se acababa", "doce canastas", "Porque Dios", CTA
for at in (0.05, 5.15, 79.2, 85.0, 108.75, 120.75, CTA_AT - 0.05):
    for k, m in enumerate([74, 78, 81, 86, 90]):
        put(M, glock(m2f(m), vel=0.35, r=r, dur=2.2), at + k * 0.09, 0.6)
    put(M, cymbal(0.25, r, dur=4.0, bright=0.3), at - 1.2, 0.5)
put(M, timpani(m2f(26), vel=0.7, r=r, dur=3.0), 15.7)       # "lo habían matado"
put(M, timpani(m2f(26), vel=0.5, r=r, dur=2.0), 46.8)       # "Ni con doscientos denarios"
for at in (127.0, 131.9, 132.8):                             # tormenta
    put(M, timpani(m2f(26), vel=0.75, r=r, dur=2.5), at)

# multitud
mur = sum(bp(r.standard_normal(N), f, f * 1.8, 2) * (0.5 + smooth_noise(N, r, 3.5 + k)) for k, f in enumerate((300, 520, 900)))
crowd_env = curve(N, [(0, 0.0), (19.4, 0.0), (20.0, 0.8), (26.4, 0.8), (27.0, 0.3), (33.0, 0.3), (34.0, 0.4), (54.4, 0.4), (55.0, 0.2),
                      (73.0, 0.2), (73.6, 0.6), (79.0, 0.6), (79.6, 0.0), (86.8, 0.0), (87.6, 0.7), (104.0, 0.7), (104.8, 0.2),
                      (113.3, 0.2), (113.8, 1.0), (117.6, 1.0), (118.4, 0.0), (TOTAL, 0.0)])
CROWD = widen(mur * crowd_env, r, 13, 0.9)
wind = lp(colored(N, r, slope=-1.0), 700, 2) * (0.4 + 0.6 * smooth_noise(N, r, 0.25))
wind_env = curve(N, [(0, 0.0), (126.7, 0.0), (127.2, 1.6), (139.6, 1.6), (140.4, 0.0), (TOTAL, 0.0)])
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
fo = ns(1.0); mix[:, -fo:] *= np.linspace(1, 0, fo)[None, :]
os.makedirs(os.path.join(HERE, "sound"), exist_ok=True)
write_wav(os.path.join(HERE, "sound", "mix.wav"), mix)
print("mix.wav", TOTAL, "s | LUFS", round(integrated(mix), 1), "| pico", round(20 * np.log10(np.abs(mix).max()), 1))
