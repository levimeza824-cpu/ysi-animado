# Música de "La hija de Jairo": burla (gancho) -> súplica triste -> golpe "Tu hija ha muerto" -> esperanza "Solo cree"
# -> escándalo de plañideras (multitud) -> silencio en el cuarto -> "Talita cumi" en mayor -> alegría -> adelanto -> CTA.
# Uso: PY make_sound.py -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, pluck, glock, timpani, cymbal, m2f

TOTAL = 162.4
CTA_AT = 157.36
r = rng(7)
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


run(0.0, 3.9, [Dm, A], 0.38)                      # gancho: burla
run(3.9, 7.1, [Bb, A], 0.42)                      # "nadie se reía"
run(7.1, 35.9, [Dm, Bb, F, C, Dm, Bb, Gm, A], 0.36)   # Jairo suplica
SECT.append((35.9, 43.3, [38, 45], 0.30))        # "Tu hija ha muerto": pedal grave
run(43.3, 58.2, [F, C, Dm, Bb, F, C], 0.42)      # "Solo cree": esperanza
run(58.2, 85.9, [Dm, A, Dm, A, Gm, A, Dm, A], 0.32)   # escándalo
SECT.append((85.9, 104.3, [38, 45, 50], 0.24))   # silencio del cuarto
run(104.3, 119.1, [D, G, Em, A], 0.5)            # "Talita cumi"
run(119.1, 142.0, [D, G, D, A, D, G, Em, A], 0.55)    # se levanta, alegría, curiosidad
run(142.0, 147.1, [G, D], 0.58)                  # "para Dios no lo es"
run(147.1, 157.3, [Bm, G, Em, A], 0.42)          # adelanto
run(157.3, TOTAL, [D, G], 0.5)                   # llamado a la acción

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
    if a < 35.9:
        arp(a, b, ch, 0.8, 0.33)
    elif 43.3 <= a < 58.2:
        arp(a, b, ch, 0.55, 0.42)
    elif 104.3 <= a:
        arp(a, b, ch, 0.44, 0.48)
# brillos: "Poco después", "Talita cumi", "se levantó", "para Dios no lo es", CTA
for at in (3.95, 104.4, 121.2, 145.3, CTA_AT - 0.05):
    for k, m in enumerate([74, 78, 81, 86, 90]):
        put(M, glock(m2f(m), vel=0.35, r=r, dur=2.2), at + k * 0.09, 0.6)
    put(M, cymbal(0.25, r, dur=4.0, bright=0.3), at - 1.2, 0.5)
# golpes graves
put(M, timpani(m2f(26), vel=0.8, r=r, dur=3.0), 35.9)       # "Tu hija ha muerto"
put(M, timpani(m2f(26), vel=0.5, r=r, dur=2.0), 82.24)      # "se rieron de él"
# latidos en el cuarto (tensión antes del milagro)
for at in np.arange(94.2, 103.9, 0.9):
    put(M, timpani(m2f(26), vel=0.3, r=r, dur=0.7), at)
    put(M, timpani(m2f(26), vel=0.2, r=r, dur=0.7), at + 0.24)

# multitud
mur = sum(bp(r.standard_normal(N), f, f * 1.8, 2) * (0.5 + smooth_noise(N, r, 3.5 + k)) for k, f in enumerate((300, 520, 900)))
crowd_env = curve(N, [(0, 0.7), (3.6, 0.7), (4.0, 0.0), (20.0, 0.0), (20.6, 0.5), (26.4, 0.5), (27.0, 0.3), (35.6, 0.3), (36.0, 0.0),
                      (58.2, 0.0), (59.0, 1.0), (75.6, 1.0), (76.4, 0.3), (82.1, 0.3), (82.4, 0.9), (85.9, 0.9), (88.4, 0.0),
                      (TOTAL, 0.0)])
CROWD = widen(mur * crowd_env, r, 13, 0.9)
wind = lp(colored(N, r, slope=-1.0), 700, 2) * (0.4 + 0.6 * smooth_noise(N, r, 0.25))
wind_env = curve(N, [(0, 0.0), (35.6, 0.0), (36.2, 1.0), (43.2, 1.0), (43.8, 0.0), (88.4, 0.0), (89.2, 0.8), (104.2, 0.8), (104.6, 0.0), (TOTAL, 0.0)])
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
