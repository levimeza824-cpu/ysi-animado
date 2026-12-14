# Música de "Bartimeo" (secciones atadas a las palabras de la voz).
# Uso: PY make_sound.py -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, pluck, glock, timpani, cymbal, m2f

TOTAL = 166.8
CTA_AT = 161.52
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
run(0.0, 10.48, [Dm, Bb, F, C], 0.40)                  # gancho: le gritaron que se callara
SECT.append((10.48, 16.88, [38, 45, 50], 0.28))        # lo más increíble viene al final
run(16.88, 33.5, [Dm, Bb, Gm, A], 0.34)                # el ciego, el manto
run(33.5, 50.4, [F, C, Dm, Bb], 0.36)                  # hijo de Timeo
run(50.4, 64.4, [Dm, Bb, F, C], 0.42)                  # escucha y grita
run(64.4, 77.5, [Gm, Dm, A, Dm], 0.44)                 # cállate / grita más
run(77.5, 90.8, [D, G, Bm, A], 0.48)                   # Jesús se detuvo
run(90.8, 106.4, [G, D, Em, A, G, D], 0.46)            # tira el manto
run(106.4, 119.7, [D, G, Bm, A, D, G], 0.55)           # pudo ver
run(119.7, 135.5, [G, D, Em, A], 0.42)                 # enseñanza
run(135.5, 154.96, [D, Bm, G, A, D, G], 0.48)          # la sorpresa: Zaqueo
run(154.96, CTA_AT, [Dm, Bb, Gm, A], 0.38)             # adelanto: Lázaro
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
    if 106.4 <= a < 119.7 or 135.5 <= a < 154.96 or a >= CTA_AT:
        arp(a, b, ch, 0.5, 0.44)
    elif 50.4 <= a < 106.4:
        arp(a, b, ch, 0.6, 0.38)
    else:
        arp(a, b, ch, 0.8, 0.32)
# brillos: quédate, el ángel, "hoy les ha nacido", ángeles, "Gloria", "recuerda", la sorpresa, CTA
for at in (10.48, 81.12, 93.7, 110.4, 113.6, 135.52, 150.6, CTA_AT - 0.05):
    for k, m in enumerate([74, 78, 81, 86, 90]):
        put(M, glock(m2f(m), vel=0.35, r=r, dur=2.2), at + k * 0.09, 0.6)
    put(M, cymbal(0.25, r, dur=4.0, bright=0.3), at - 1.2, 0.5)
for at, v in ((5.04, 0.6), (19.1, 0.6), (38.2, 0.6), (60.3, 0.65), (66.9, 0.65), (72.2, 0.7), (83.7, 0.6), (130.5, 0.6), (157.3, 0.6)):
    put(M, timpani(m2f(26), vel=v, r=r, dur=2.5), at)
# gente del pueblo (pozo, comentarios, la gente frente al templo)
mur = sum(bp(r.standard_normal(N), f, f * 1.8, 2) * (0.5 + smooth_noise(N, r, 3.5 + k)) for k, f in enumerate((300, 520, 900)))
crowd_env = curve(N, [(0, 0.0), (47.4, 0.0), (48.0, 0.5), (56.0, 0.5), (57.0, 0.2), (64.4, 0.6), (70.0, 0.6), (77.5, 0.5), (81.5, 0.3), (90.0, 0.4), (99.0, 0.0), (TOTAL, 0.0)])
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
