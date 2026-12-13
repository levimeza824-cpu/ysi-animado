# Música de "La noche que nació Jesús" (secciones atadas a las palabras de la voz): gancho -> quédate -> viaje y nacimiento -> pesebre y casa del pan -> pastores -> el ángel -> buena noticia -> gloria -> corren a Belén -> enseñanza -> sorpresa -> adelanto -> CTA.
# Uso: PY make_sound.py -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, pluck, glock, timpani, cymbal, m2f

TOTAL = 164.8
CTA_AT = 159.36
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
run(0.0, 12.64, [D, G, Bm, A], 0.40)                   # gancho: nació el Rey y nadie se enteró
SECT.append((12.64, 19.3, [38, 45, 50], 0.28))         # quédate hasta el final
run(19.3, 32.0, [F, C, Dm, Bb], 0.36)                  # el viaje, no hay lugar
run(32.0, 41.2, [D, G, Em, A], 0.42)                   # nace el niño
run(41.2, 58.0, [G, D, Em, A, G, D], 0.40)             # pesebre, casa del pan
run(58.0, 72.0, [Dm, Bb, Gm, A], 0.34)                 # pastores mal vistos
run(72.0, 81.0, [D, G, Bm, A], 0.50)                   # aparece el ángel
run(81.0, 97.4, [G, D, Em, A, G, D], 0.48)             # buena noticia
run(97.4, 106.0, [D, G, Bm, A], 0.55)                  # gloria a Dios
run(106.0, 118.5, [F, C, Bb, C, F, C], 0.42)           # corren a Belén
run(118.5, 131.7, [G, D, Em, A], 0.40)                 # cuentan a todos
run(131.7, 140.2, [G, D, Em, A], 0.46)                 # enseñanza
run(140.2, 153.4, [D, Bm, G, A, D, G], 0.48)           # la sorpresa
run(153.4, CTA_AT, [Bm, G, Em, A], 0.42)               # adelanto: Bartimeo
run(CTA_AT, TOTAL, [D, G], 0.5)                        # llamado a la acción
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
    if len(ch) < 4:
        continue
    if 72.0 <= a < 81.0 or 97.4 <= a < 106.0 or 140.2 <= a < 153.4 or a >= CTA_AT:
        arp(a, b, ch, 0.5, 0.44)
    elif 32.0 <= a < 58.0 or 81.0 <= a < 97.4 or 106.0 <= a < 118.5 or 131.7 <= a < 140.2:
        arp(a, b, ch, 0.6, 0.38)
    else:
        arp(a, b, ch, 0.8, 0.32)
# brillos: quédate, el ángel, "hoy les ha nacido", ángeles, "Gloria", "recuerda", la sorpresa, CTA
for at in (12.64, 72.16, 89.24, 97.52, 102.0, 135.52, 140.32, CTA_AT - 0.05):
    for k, m in enumerate([74, 78, 81, 86, 90]):
        put(M, glock(m2f(m), vel=0.35, r=r, dur=2.2), at + k * 0.09, 0.6)
    put(M, cymbal(0.25, r, dur=4.0, bright=0.3), at - 1.2, 0.5)
for at, v in ((7.04, 0.6), (27.12, 0.65), (40.32, 0.6), (49.36, 0.6), (66.08, 0.65), (78.96, 0.7), (128.48, 0.6), (145.76, 0.7), (155.32, 0.5)):
    put(M, timpani(m2f(26), vel=v, r=r, dur=2.5), at)
# gente del pueblo (pozo, comentarios, la gente frente al templo)
mur = sum(bp(r.standard_normal(N), f, f * 1.8, 2) * (0.5 + smooth_noise(N, r, 3.5 + k)) for k, f in enumerate((300, 520, 900)))
crowd_env = curve(N, [(0, 0.0), (23.8, 0.0), (24.4, 0.5), (28.4, 0.5), (29.0, 0.0), (118.6, 0.0), (119.2, 0.6), (123.0, 0.6), (123.6, 0.0), (TOTAL, 0.0)])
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
