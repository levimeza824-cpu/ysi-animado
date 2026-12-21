# Sonido de "José, parte 2": voz intacta + música cálida original (ElevenLabs Music, en bucle con fundidos)
# que baja cuando habla la voz + brillos suaves cuando aparece una tarjeta. -> sound/mix.wav (-14 LUFS)
import os, sys, subprocess
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, os.path.join(HERE, "..", "..", "_kit", "motor_sonido"))
from dsp import *            # noqa
from instruments import glock, cymbal, m2f
import cues

TOTAL = cues.TOTAL
N = ns(TOTAL)
os.makedirs(os.path.join(HERE, "sound"), exist_ok=True)
tmp = lambda n: os.path.join(HERE, "sound", n)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(HERE, "voice", "voice_final.wav"), "-ar", "48000", "-ac", "1", tmp("voz48.wav")], check=True)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", os.path.join(HERE, "..", "_motor", "musica", "jose2_calida.mp3"), "-ar", "48000", "-ac", "2", tmp("mus48.wav")], check=True)
voz, _ = read_wav(tmp("voz48.wav")); voz = st(voz)
V = np.zeros((2, N)); L = min(N, voz.shape[1]); V[:, :L] = voz[:, :L]
mus, _ = read_wav(tmp("mus48.wav")); mus = st(mus)
# bucle: cada vuelta entra con 6 s de fundido cruzado
XF = ns(6.0); M = np.zeros((2, N)); pos = 0
while pos < N:
    seg = mus.copy()
    if pos > 0:
        seg[:, :XF] *= np.linspace(0, 1, XF)[None, :]
    seg[:, -XF:] *= np.linspace(1, 0, XF)[None, :]
    n = min(seg.shape[1], N - pos)
    M[:, pos:pos + n] += seg[:, :n]
    pos += seg.shape[1] - XF
r = rng(7)
FX = np.zeros((2, N))
for t in cues.POPS:
    for k, m in enumerate([79, 83, 86, 91]):
        place(FX, st(glock(m2f(m), vel=0.3, r=r, dur=1.8)), t + k * 0.07, 0.5)
place(FX, st(cymbal(0.3, r, dur=3.0, bright=0.4)), cues.AB_B - 0.9, 0.6)
env = np.abs(V).max(0); k = ns(0.3)
env = np.convolve(env, np.ones(k) / k, "same")
duck = 1 - 0.45 * np.clip(env / (env.max() * 0.25), 0, 1)
M = norm_to(M, -26, "integrated"); FX = norm_to(FX, -34, "integrated")
mix = V + M * duck[None, :] + FX
mix = norm_to(mix, -14, "integrated")
pk = np.abs(mix).max()
if pk > 0.95:
    mix *= 0.95 / pk
fo = ns(3.0); mix[:, -fo:] *= np.linspace(1, 0, fo)[None, :]
write_wav(tmp("mix.wav"), mix)
print("mix.wav", TOTAL, "s | LUFS", round(integrated(mix), 1))
