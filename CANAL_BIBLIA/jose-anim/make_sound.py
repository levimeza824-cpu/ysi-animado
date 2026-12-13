# Música de "José y el viaje a Belén" (secciones atadas a las palabras de la voz): gancho -> Nazaret, María y José -> aparece el ángel -> "no tengas miedo" -> el problema -> la pregunta y Zacarías -> Espíritu Santo e Isabel -> silencio -> "aquí está la sierva" -> enseñanza -> adelanto José -> CTA.
# Uso: PY make_sound.py -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, pluck, glock, timpani, cymbal, m2f

TOTAL = 170.8
CTA_AT = 165.6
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
run(0.0, 10.96, [Dm, Bb, Gm, A], 0.40)                 # gancho: el bebé no era suyo
SECT.append((10.96, 16.6, [38, 45, 50], 0.28))         # quédate hasta el final
run(16.6, 28.0, [F, C, Dm, Bb, F, C], 0.36)            # José carpintero, justo, compromiso
run(28.0, 32.4, [Dm, A], 0.34)                         # María vuelve embarazada
run(32.4, 53.6, [Dm, Gm, A, Dm, Bb, Gm, A, Dm], 0.34)  # dolor, la ley, decide en secreto
SECT.append((53.6, 57.3, [38, 45, 50], 0.22))          # esa noche, dormido
run(57.3, 74.5, [D, G, Bm, A, D, G, Em, A], 0.50)      # el ángel en el sueño
run(74.5, 84.0, [G, D, Em, A], 0.46)                   # despertó, la recibe
run(84.0, 99.9, [Dm, Bb, Gm, A, Dm, A], 0.40)          # pruebas: emperador y censo
run(99.9, 107.0, [F, C, Bb, C], 0.38)                  # el viaje a Belén
run(107.0, 120.5, [D, G, Bm, A, D, A], 0.46)           # Miqueas: la promesa
run(120.5, 130.5, [Dm, Bb, Gm, A], 0.36)               # no había lugar, llegó la hora
run(130.5, 147.0, [G, D, Em, A, G, D], 0.46)           # enseñanza
run(147.0, 159.6, [D, Bm, G, A, D, G], 0.48)           # la sorpresa: José no dice nada
run(159.6, 165.6, [Bm, G, Em, A], 0.42)                # adelanto: el nacimiento
run(165.6, TOTAL, [D, G], 0.5)                         # llamado a la acción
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
    if 57.3 <= a < 74.5 or 107.0 <= a < 120.5 or 147.0 <= a < 159.6 or a >= 165.6:
        arp(a, b, ch, 0.5, 0.44)
    elif 16.6 <= a < 28.0 or 74.5 <= a < 84.0 or 99.9 <= a < 107.0 or 130.5 <= a < 147.0:
        arp(a, b, ch, 0.6, 0.38)
    else:
        arp(a, b, ch, 0.8, 0.32)
# brillos: aparece el ángel, "Alégrate", "Jesús", Espíritu Santo, "nada es imposible", "Aquí está la sierva", "Dios salva", CTA
for at in (10.96, 58.32, 70.32, 75.36, 112.88, 147.28, 151.28, 158.88, CTA_AT - 0.05):
    for k, m in enumerate([74, 78, 81, 86, 90]):
        put(M, glock(m2f(m), vel=0.35, r=r, dur=2.2), at + k * 0.09, 0.6)
    put(M, cymbal(0.25, r, dur=4.0, bright=0.3), at - 1.2, 0.5)
for at, v in ((7.2, 0.6), (31.32, 0.65), (42.72, 0.7), (84.16, 0.6), (90.2, 0.65), (126.72, 0.7), (153.2, 0.6), (160.4, 0.5)):
    put(M, timpani(m2f(26), vel=v, r=r, dur=2.5), at)
# gente del pueblo (pozo, comentarios, la gente frente al templo)
mur = sum(bp(r.standard_normal(N), f, f * 1.8, 2) * (0.5 + smooth_noise(N, r, 3.5 + k)) for k, f in enumerate((300, 520, 900)))
crowd_env = curve(N, [(0, 0.0), (28.0, 0.0), (28.6, 0.5), (31.8, 0.5), (32.4, 0.0), (84.1, 0.0), (84.7, 0.6), (95.0, 0.6), (95.6, 0.0),
                      (120.7, 0.0), (121.3, 0.7), (127.8, 0.6), (128.4, 0.0), (TOTAL, 0.0)])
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
