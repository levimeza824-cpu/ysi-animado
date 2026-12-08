# Música de "La Anunciación": gancho -> Nazaret, María y José -> aparece el ángel -> "no tengas miedo" -> el problema -> la pregunta y Zacarías -> Espíritu Santo e Isabel -> silencio -> "aquí está la sierva" -> enseñanza -> adelanto José -> CTA.
# Uso: PY make_sound.py -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import pad, pluck, glock, timpani, cymbal, m2f

TOTAL = 160.2
CTA_AT = 154.88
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
run(0.0, 7.8, [Dm, Bb, F, A], 0.38)                    # gancho: la noticia que podía costarle la vida
run(7.8, 29.7, [F, C, Dm, Bb, F, C, Bb, C], 0.36)      # Nazaret, María, José, el compromiso
SECT.append((29.7, 34.4, [38, 45], 0.26))              # un día normal... apareció un ángel
run(34.4, 46.0, [D, G, D, A], 0.48)                    # Gabriel: "Alégrate, llena de gracia"
run(46.0, 52.4, [Dm, A], 0.36)                         # María se asustó
run(52.4, 62.8, [D, G, Bm, A, D, G], 0.52)             # "No tengas miedo... su reino no tendrá fin"
run(62.8, 77.6, [Dm, Gm, A, Dm, Bb, A], 0.34)          # el problema: vergüenza, la ley
run(77.6, 98.0, [F, C, Dm, Bb, F, C], 0.40)            # la pregunta de María y Zacarías mudo
run(98.0, 117.4, [D, G, Em, A, D, G], 0.50)            # Espíritu Santo, Isabel, nada es imposible
SECT.append((117.4, 125.1, [38, 45, 50], 0.24))        # silencio: lo que podía perder
run(125.1, 132.0, [D, G, D], 0.55)                     # "Aquí está la sierva del Señor"
run(132.0, 146.6, [G, D, Em, A, G, D], 0.46)           # Jesús = Dios salva, enseñanza
run(146.6, 154.9, [Bm, G, Em, A], 0.42)                # adelanto: José
run(154.9, TOTAL, [D, G], 0.5)                         # llamado a la acción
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
    if 52.4 <= a < 62.8 or 98.0 <= a < 117.4 or 125.1 <= a < 132.0 or a >= 154.9:
        arp(a, b, ch, 0.5, 0.44)
    elif 7.8 <= a < 29.7 or 132.0 <= a < 146.6:
        arp(a, b, ch, 0.6, 0.38)
    else:
        arp(a, b, ch, 0.8, 0.32)
# brillos: aparece el ángel, "Alégrate", "Jesús", Espíritu Santo, "nada es imposible", "Aquí está la sierva", "Dios salva", CTA
for at in (33.36, 41.44, 58.4, 100.0, 116.0, 127.12, 135.76, CTA_AT - 0.05):
    for k, m in enumerate([74, 78, 81, 86, 90]):
        put(M, glock(m2f(m), vel=0.35, r=r, dur=2.2), at + k * 0.09, 0.6)
    put(M, cymbal(0.25, r, dur=4.0, bright=0.3), at - 1.2, 0.5)
for at, v in ((7.52, 0.6), (64.16, 0.7), (71.96, 0.6), (76.8, 0.75), (92.4, 0.55), (147.36, 0.5)):
    put(M, timpani(m2f(26), vel=v, r=r, dur=2.5), at)
# gente del pueblo (pozo, comentarios, la gente frente al templo)
mur = sum(bp(r.standard_normal(N), f, f * 1.8, 2) * (0.5 + smooth_noise(N, r, 3.5 + k)) for k, f in enumerate((300, 520, 900)))
crowd_env = curve(N, [(0, 0.0), (16.6, 0.0), (17.2, 0.5), (19.8, 0.5), (20.4, 0.0), (22.3, 0.0), (22.9, 0.5), (29.4, 0.5), (30.0, 0.0),
                      (67.8, 0.0), (68.4, 0.7), (73.6, 0.7), (74.2, 0.0), (91.9, 0.0), (92.5, 0.6), (94.8, 0.6), (95.4, 0.0), (TOTAL, 0.0)])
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
