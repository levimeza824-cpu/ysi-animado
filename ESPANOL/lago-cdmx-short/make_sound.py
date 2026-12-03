"""Sonido del short del lago: voz + musica sintetizada (~15 dB abajo) + golpe grave en destellos y empujes.
Uso: python make_sound.py  (despues de render.py, que escribe planos.json) -> sound/mix.wav a -14 LUFS"""
import json, os, subprocess
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter, sosfilt

HERE = os.path.dirname(os.path.abspath(__file__))
P = lambda *a: os.path.join(HERE, *a)
SR = 48000
os.makedirs(P("sound"), exist_ok=True)
sr, v = wavfile.read(P("voice", "voice_sr.wav"))
v = v.astype(np.float32) / 32768
if v.ndim > 1: v = v.mean(1)
planos = json.load(open(P("planos.json")))
TOTAL = planos[-1]["fin"]
N = int(TOTAL * SR) + SR
t = np.arange(N) / SR
rng = np.random.default_rng(7)

# --- musica: colchon tipo documental (pads en Re menor, pulso suave de 1,27 s como la referencia) ---
F = lambda m: 440 * 2 ** ((m - 69) / 12)
chords = [[50, 57, 62, 65], [46, 53, 58, 62], [48, 55, 60, 64], [45, 52, 57, 61]]   # Dm Bb C A
bar = 1.27 * 4
mus = np.zeros(N, np.float32)
for i in range(int(TOTAL / bar) + 2):
    ch = chords[i % 4]; a = int(i * bar * SR); b = min(N, int((i + 1) * bar * SR) + SR)
    tt = np.arange(b - a) / SR
    env = np.minimum(1, tt / 0.8) * np.exp(-np.maximum(0, tt - bar) * 3)
    for n in ch:
        for det in (-0.08, 0.08):
            mus[a:b] += (np.sin(2 * np.pi * F(n + det) * tt) + 0.3 * np.sin(4 * np.pi * F(n + det) * tt)) * env * 0.05
    # bajo
    mus[a:b] += np.sin(2 * np.pi * F(ch[0] - 12) * tt) * env * 0.12
# pulso (latido grave) cada 1,27 s
for k in range(int(TOTAL / 1.27) + 1):
    a = int(k * 1.27 * SR); L = int(0.35 * SR)
    if a + L > N: break
    tt = np.arange(L) / SR
    mus[a:a + L] += np.sin(2 * np.pi * (55 + 30 * np.exp(-tt * 30)) * tt) * np.exp(-tt * 9) * 0.25
mus = sosfilt(butter(2, 5000, "low", fs=SR, output="sos"), mus)

# --- golpe grave en destellos y empujes ---
sfx = np.zeros(N, np.float32)
for i, p in enumerate(planos[:-1]):
    if p["salida"] in ("destello", "empuje"):
        a = int(planos[i + 1]["inicio"] * SR) - int(0.03 * SR); L = int(0.9 * SR)
        tt = np.arange(L) / SR
        boom = np.sin(2 * np.pi * (42 + 70 * np.exp(-tt * 18)) * tt) * np.exp(-tt * 4.5)
        boom += sosfilt(butter(2, 200, "low", fs=SR, output="sos"), rng.standard_normal(L)) * np.exp(-tt * 12) * 0.6
        sfx[a:a + L] += boom[:N - a] * 0.9

# --- mezcla: musica 15 dB debajo de la voz (medido como RMS de la voz hablando) ---
vv = np.zeros(N, np.float32); vv[:len(v)] = v
rms = lambda x: np.sqrt(np.mean(x ** 2) + 1e-12)
vr = rms(v[np.abs(v) > 0.02])
mus *= (vr * 10 ** (-15 / 20)) / rms(mus)
sfx *= (vr * 10 ** (-6 / 20)) / np.max(np.abs(sfx) + 1e-9) * 2.5
fade = np.minimum(1, (N - np.arange(N)) / (0.8 * SR)); fade = np.clip(fade, 0, 1)
mix = (vv + mus * fade + sfx) * 0.9
mix = mix[:int((TOTAL + 0.05) * SR)]
wavfile.write(P("sound", "premix.wav"), SR, (np.clip(mix, -1, 1) * 32767).astype(np.int16))
subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", P("sound", "premix.wav"),
                "-af", "loudnorm=I=-14:TP=-1.0:LRA=7", "-ar", "48000", P("sound", "mix.wav")], check=True)
print("listo sound/mix.wav")
