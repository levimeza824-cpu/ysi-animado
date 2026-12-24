# Música genérica de Fe Animada: lee <historia>/sound.json
# Uso: PY ../_motor/fa_sound.py <carpeta_historia> -> sound/mix.wav (voz intacta, -14 LUFS)
import os, sys
import numpy as np
import json
HERE = os.path.abspath(sys.argv[1])
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..", "_kit", "motor_sonido"))
C_ = json.load(open(os.path.join(HERE, "sound.json")))
from dsp import *            # noqa
from instruments import pad, pluck, glock, timpani, cymbal, m2f

TOTAL = C_["total"]
CTA_AT = C_["cta"]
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
CH = dict(Dm=Dm, Bb=Bb, F=F, C=C, Gm=Gm, A=A, D=D, G=G, Em=Em, Bm=Bm)
SECT = []
def run(a, b, chords, vel):
    step = (b - a) / len(chords)
    for k, ch in enumerate(chords):
        SECT.append((a + k * step, a + (k + 1) * step, ch, vel))
for a, b, names, v in C_["sect"]:
    b = CTA_AT if b == "CTA" else (TOTAL if b == "END" else b)
    a = CTA_AT if a == "CTA" else a
    if names == "drone":
        SECT.append((a, b, [38, 45, 50], v))
    else:
        run(a, b, [CH[n] for n in names.split()], v)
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
    if any(x <= a < y for x, y in C_["fast"]) or a >= CTA_AT:
        arp(a, b, ch, 0.5, 0.44)
    elif any(x <= a < y for x, y in C_["mid"]):
        arp(a, b, ch, 0.6, 0.38)
    else:
        arp(a, b, ch, 0.8, 0.32)
# brillos: quédate, el ángel, "hoy les ha nacido", ángeles, "Gloria", "recuerda", la sorpresa, CTA
for at in C_["glock"] + [CTA_AT - 0.05]:
    for k, m in enumerate([74, 78, 81, 86, 90]):
        put(M, glock(m2f(m), vel=0.35, r=r, dur=2.2), at + k * 0.09, 0.6)
    put(M, cymbal(0.25, r, dur=4.0, bright=0.3), at - 1.2, 0.5)
for at, v in C_["timp"]:
    put(M, timpani(m2f(26), vel=v, r=r, dur=2.5), at)
# gente del pueblo (pozo, comentarios, la gente frente al templo)
mur = sum(bp(r.standard_normal(N), f, f * 1.8, 2) * (0.5 + smooth_noise(N, r, 3.5 + k)) for k, f in enumerate((300, 520, 900)))
crowd_env = curve(N, [tuple(p) for p in C_["crowd"]] + [(TOTAL, 0.0)])
CROWD = widen(mur * crowd_env, r, 13, 0.9)
env_v = np.abs(V).max(0)
k = ns(0.25)
env_v = np.maximum(0, __import__("scipy.signal", fromlist=["x"]).oaconvolve(env_v, np.ones(k) / k, "same"))   # rápido
duck = 1 - 0.4 * np.clip(env_v / (env_v.max() * 0.25), 0, 1)
M = norm_to(M, C_.get("music_lufs", -27), "integrated")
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
