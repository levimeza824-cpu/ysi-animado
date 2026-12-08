# Música de "Jesús camina sobre el agua": gancho tenso -> atardecer y oración -> la tormenta se arma -> remar agotados
# -> cuarta vigilia (suspenso) -> "¡Es un fantasma!" -> "Ánimo, soy yo" / "Ven" -> camina (asombro) -> se hunde -> rescate -> calma y adoración -> enseñanza -> adelanto Zaqueo -> CTA.
# Uso: PY make_sound.py -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, pluck, glock, timpani, cymbal, m2f

TOTAL = 149.3
CTA_AT = 144.36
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


run(0.0, 10.8, [Dm, A, Bb, A], 0.38)               # gancho: dos caminaron, uno se hundió
run(10.8, 21.5, [F, C, Bb, C], 0.34)               # despide a la gente, ora en el monte
run(21.5, 39.0, [Dm, Bb, Gm, A, Dm, Bb, Gm, A], 0.36)   # cae la noche, el viento, la tormenta
run(39.0, 48.1, [Dm, A, Dm, A], 0.34)              # reman agotados
SECT.append((48.1, 60.0, [38, 45], 0.26))         # cuarta vigilia: pedal grave (suspenso)
run(60.0, 63.4, [Bb, A], 0.44)                     # "¡Es un fantasma!"
run(63.4, 80.0, [F, C, Dm, Bb, F, C], 0.42)        # "Ánimo, soy yo" / Pedro / "Ven"
run(80.0, 87.1, [D, G, D, A], 0.5)                 # camina sobre el agua
run(87.1, 96.5, [Dm, A, Gm, A], 0.4)               # mira el viento y se hunde
run(96.5, 111.3, [F, C, Bb, F, C, Dm], 0.44)       # lo sujeta / la razón
run(111.3, 127.2, [D, G, Em, A, D, G], 0.52)       # calma y adoración, dato de Mateo
run(127.2, 136.5, [G, D, Em, A], 0.48)             # enseñanza
run(136.5, 144.3, [Bm, G, Em, A], 0.42)            # adelanto: Zaqueo
run(144.3, TOTAL, [D, G], 0.5)                     # llamado a la acción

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
for a, b, ch, v in SECT:
    if a < 10.8 or 21.5 <= a < 48.1 or 87.1 <= a < 96.5:
        arp(a, b, ch, 0.55, 0.38)
    elif 63.4 <= a < 87.1 or 111.3 <= a:
        arp(a, b, ch, 0.44, 0.46)
    elif 10.8 <= a < 21.5 or 96.5 <= a < 111.3:
        arp(a, b, ch, 0.8, 0.35)
# brillos: "Ven", "y caminó", "al instante", "se calmó", "Verdaderamente", "Mira a Jesús", CTA
for at in (79.1, 84.15, 96.5, 113.8, 117.65, 132.2, CTA_AT - 0.05):
    for k, m in enumerate([74, 78, 81, 86, 90]):
        put(M, glock(m2f(m), vel=0.35, r=r, dur=2.2), at + k * 0.09, 0.6)
    put(M, cymbal(0.25, r, dur=4.0, bright=0.3), at - 1.2, 0.5)
for at, v in ((8.08, 0.6), (33.9, 0.6), (37.9, 0.75), (60.0, 0.8), (87.1, 0.6), (90.56, 0.7), (93.6, 0.8)):
    put(M, timpani(m2f(26), vel=v, r=r, dur=2.5), at)
# latidos en la cuarta vigilia
for at in np.arange(48.4, 59.8, 0.9):
    put(M, timpani(m2f(26), vel=0.28, r=r, dur=0.7), at)
    put(M, timpani(m2f(26), vel=0.18, r=r, dur=0.7), at + 0.24)

# multitud (solo en el adelanto de Zaqueo)
mur = sum(bp(r.standard_normal(N), f, f * 1.8, 2) * (0.5 + smooth_noise(N, r, 3.5 + k)) for k, f in enumerate((300, 520, 900)))
crowd_env = curve(N, [(0, 0.0), (137.6, 0.0), (138.4, 0.6), (143.8, 0.6), (144.4, 0.0), (TOTAL, 0.0)])
CROWD = widen(mur * crowd_env, r, 13, 0.9)
# viento y tormenta
wind = lp(colored(N, r, slope=-1.0), 700, 2) * (0.4 + 0.6 * smooth_noise(N, r, 0.25))
wind_env = curve(N, [(0, 0.9), (8.0, 0.9), (10.6, 0.0), (21.4, 0.0), (25.0, 1.0), (33.8, 1.2), (36.0, 1.8), (63.0, 1.8), (64.0, 1.0),
                     (87.0, 1.0), (88.0, 1.8), (96.4, 1.8), (100.0, 1.0), (111.2, 0.8), (114.4, 0.0), (TOTAL, 0.0)])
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
