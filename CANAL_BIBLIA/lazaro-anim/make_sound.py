# Música de "Lázaro" (secciones atadas a las palabras de la voz).
# Uso: PY make_sound.py -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, pluck, glock, timpani, cymbal, m2f

TOTAL = 166.2
CTA_AT = 161.04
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
run(0.0, 12.88, [Dm, Bb, Gm, A], 0.40)                 # gancho: esperó dos días
SECT.append((12.88, 19.6, [38, 45, 50], 0.28))         # lo que pasó después… al final
run(19.6, 32.16, [G, D, Em, A], 0.36)                  # Betania, los tres hermanos
run(32.16, 47.12, [Dm, Bb, F, C], 0.36)                # enfermo, Jesús espera
run(47.12, 66.8, [Dm, Bb, Gm, A, Dm, Bb], 0.40)        # Marta, resurrección y vida
run(66.8, 90.64, [Gm, Dm, Bb, A, Gm, Dm], 0.38)        # Jesús lloró
run(90.64, 107.92, [Dm, Bb, Gm, A], 0.44)              # la tumba, quiten la piedra
SECT.append((107.92, 115.04, [38, 45, 50], 0.30))      # ¡Lázaro, sal fuera! silencio
run(115.04, 124.8, [D, G, Bm, A], 0.58)                # salió vivo
run(124.8, 134.32, [G, D, Em, A], 0.42)                # enseñanza
run(134.32, 152.16, [Dm, Bb, Gm, A, Dm, Bb], 0.46)     # la sorpresa: querían matarlo
run(152.16, CTA_AT, [D, Bm, G, A], 0.40)               # adelanto: los magos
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
    if 115.04 <= a < 124.8 or 134.32 <= a < 152.16 or a >= CTA_AT:
        arp(a, b, ch, 0.5, 0.44)
    elif 47.12 <= a < 107.92:
        arp(a, b, ch, 0.6, 0.38)
    else:
        arp(a, b, ch, 0.8, 0.32)
# brillos: quédate, el ángel, "hoy les ha nacido", ángeles, "Gloria", "recuerda", la sorpresa, CTA
for at in (12.88, 61.2, 75.44, 104.64, 115.04, 116.64, 134.56, CTA_AT - 0.05):
    for k, m in enumerate([74, 78, 81, 86, 90]):
        put(M, glock(m2f(m), vel=0.35, r=r, dur=2.2), at + k * 0.09, 0.6)
    put(M, cymbal(0.25, r, dur=4.0, bright=0.3), at - 1.2, 0.5)
for at, v in ((4.68, 0.6), (10.16, 0.6), (43.52, 0.6), (49.68, 0.65), (96.4, 0.65), (109.44, 0.8), (139.76, 0.65), (144.08, 0.7), (150.32, 0.6)):
    put(M, timpani(m2f(26), vel=v, r=r, dur=2.5), at)
# gente del pueblo (pozo, comentarios, la gente frente al templo)
mur = sum(bp(r.standard_normal(N), f, f * 1.8, 2) * (0.5 + smooth_noise(N, r, 3.5 + k)) for k, f in enumerate((300, 520, 900)))
crowd_env = curve(N, [(0, 0.0), (66.8, 0.0), (67.4, 0.4), (72.0, 0.4), (72.6, 0.0), (90.6, 0.0), (91.2, 0.35), (107.5, 0.35), (108.0, 0.0), (121.0, 0.0), (121.6, 0.55), (124.6, 0.55), (125.2, 0.0), (TOTAL, 0.0)])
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
