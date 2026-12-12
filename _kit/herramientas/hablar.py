"""Hace que un muñeco HABLE: boca al ritmo de la voz, ojos que miran y parpadean.

Necesita las caras t??  (crearlas antes con caras_habla.py en el muñeco).
Mete acciones "face" en los planos (shots) de la escena, en los tramos indicados.

Uso:
  PY hablar.py canal/<n>.json canal/<n>/audio/voice.wav  QUIEN:T0-T1 [QUIEN:T0-T1 ...]
  ejemplo: PY hablar.py canal/santa.json canal/santa/audio/voice.wav  santa:0-9.5
Los tiempos son globales (segundos del video). Se borran antes las caras t?? viejas
del mismo personaje en ese tramo. Fuera de los tramos, el muñeco queda con su cara
de emoción (pon "face" en el plano como siempre: la última se respeta al callar).
"""
import json, random, sys
import numpy as np
from scipy.io import wavfile

STEP = 0.08  # 12,5 cambios de boca por segundo

def envelope(wav):
    sr, x = wavfile.read(wav); x = x.astype(float); x = x.mean(1) if x.ndim > 1 else x
    n = int(sr * STEP); k = len(x) // n
    rms = np.sqrt((x[:k * n].reshape(k, n) ** 2).mean(1))
    ref = np.percentile(rms[rms > 0], 95) if (rms > 0).any() else 1
    return rms / max(ref, 1e-9)

def keys(env, t0, t1, seed=1):
    rnd = random.Random(seed); out = []
    eye, eye_until, blink_at = "c", t0 + rnd.uniform(1.0, 2.0), t0 + rnd.uniform(1.5, 3.0)
    t = t0
    while t < t1:
        i = int(t / STEP); v = env[i] if i < len(env) else 0
        m = 0 if v < 0.12 else (1 if v < 0.5 else 2)
        if t >= eye_until:  # mirar a un lado un momento y volver
            eye = "c" if eye != "c" else rnd.choice("lr")
            eye_until = t + (rnd.uniform(1.5, 3.0) if eye == "c" else rnd.uniform(0.5, 1.0))
        e = eye
        if blink_at <= t < blink_at + 0.13: e = "b"
        elif t >= blink_at + 0.13: blink_at = t + rnd.uniform(2.2, 4.2)
        f = f"t{m}{e}"
        if not out or out[-1][1] != f: out.append((round(t, 3), f))
        t += STEP
    out.append((round(t1, 3), "t0c"))
    return out

def inject(scene, who, ks):
    shots = scene["shots"]
    for T, f in ks:
        sh = None
        for s in shots:
            if s["start"] <= T + 1e-6: sh = s
        sh.setdefault("actions", []).append({"at": round(T - sh["start"], 3), "who": who, "face": f})

def main():
    scene_p, wav = sys.argv[1], sys.argv[2]
    scene = json.load(open(scene_p)); env = envelope(wav)
    for n, spec in enumerate(sys.argv[3:]):
        who, rng = spec.split(":"); t0, t1 = map(float, rng.split("-"))
        for s in scene["shots"]:  # limpiar caras de habla anteriores en el tramo
            s["actions"] = [a for a in s.get("actions", []) if not (a.get("who") == who and str(a.get("face", "")).startswith("t")
                            and t0 - 1e-6 <= s["start"] + a["at"] <= t1 + 1e-6 and len(a) == 3)]
        ks = keys(env, t0, t1, seed=n + 7); inject(scene, who, ks)
        print(who, t0, t1, len(ks), "caras")
    json.dump(scene, open(scene_p, "w"), indent=1, ensure_ascii=False)

if __name__ == "__main__":
    main()
