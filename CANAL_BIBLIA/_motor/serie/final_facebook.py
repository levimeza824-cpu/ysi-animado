"""Versión "SÍGUEME" para Facebook de un video ya hecho, sin gastar créditos ni rehacer todo.
Uso: final_facebook.py <carpeta> <Nombre>          (historia: con la frase de Erick; Fe Animada: con la de Mark)
Lee out/<Nombre>.mp4, voice/voice_full48.wav, voice/words_scribe.json, cfg.json → fb/out/<Nombre>_sigueme.mp4
1) quita la voz vieja de los últimos segundos (se resta, porque la conocemos exacta) y deja música y efectos;
2) pone la frase "Sígueme…"; 3) vuelve a dibujar solo el final con el botón azul "+ SÍGUEME"."""
import json, os, subprocess, sys
import numpy as np
D, N = os.path.abspath(sys.argv[1]), sys.argv[2]
S = os.path.dirname(os.path.abspath(__file__)); MOT = os.path.dirname(S); R = os.path.dirname(os.path.dirname(MOT)); sr = 48000
sys.path.insert(0, R + "/_kit/motor_sonido")
from dsp import read_wav, write_wav
FR = json.load(open(MOT + "/frases/sigueme.json"))[json.load(open(D + "/cfg.json")).get("frase", "erick" if "HISTORIA" in D else "mark")]   # cfg "frase": quién habla al final
F = D + "/fb"; [os.makedirs(F + x, exist_ok=True) for x in ("/out", "/voice")]
for f in ("vid", "img", "lim", "ref", "times.json"):
    if os.path.exists(f"{D}/{f}") and not os.path.lexists(f"{F}/{f}"): os.symlink("../" + f, f"{F}/{f}")
# mismo plan del video, leído desde su carpeta
open(F + "/plan.py", "w").write('import os, sys\n_D = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(1, _D); __file__ = os.path.join(_D, "plan.py")\nexec(compile(open(__file__).read(), __file__, "exec"))\n')
c = json.load(open(D + "/cfg.json")); base = f"{D}/out/{N}.mp4"
W = json.load(open(D + "/voice/words_scribe.json")); w = W["words"]
i = max(k for k, q in enumerate(w) if q["text"].lower().startswith("suscr")); C, prev = w[i]["start"], w[i - 1]["end"]
raw = lambda p, ch=2: np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", p, "-ac", str(ch), "-ar", str(sr), "-f", "f32le", "-"]), np.float32).astype(float).reshape(-1, ch).T
v, _ = read_wav(D + "/voice/voice_full48.wav"); v = v[0] if v.ndim == 2 else v
m = raw(base); L = m.shape[1]; v = np.pad(v, (0, max(0, L - len(v))))[:L]
cut = min(range(int((prev - .03) * sr), int((C + .05) * sr), 240), key=lambda j: (v[j:j + 960] ** 2).sum())
# desfase exacto entre la voz y el video, y ganancia por trocitos
a0, a1 = int((C - 6) * sr), int(min(w[-1]["end"], L / sr) * sr); mm = m.mean(0)
A, B = mm[a0:a1], v[a0:a1]; n = 1 << int(np.ceil(np.log2(2 * len(A)))); cc = np.fft.irfft(np.fft.rfft(A, n) * np.conj(np.fft.rfft(B, n)), n)
k = int(np.argmax(cc)); lag = k if k < n // 2 else k - n
vv = np.roll(v, lag); h = int(.08 * sr); g = np.zeros(L); G0 = (A * np.roll(vv[a0:a1], 0)).sum() / (vv[a0:a1] ** 2).sum()
win = np.hanning(2 * h); num = np.zeros(L); den = np.zeros(L)
for s in range(int((C - 1) * sr), L - 2 * h, h):
    q = vv[s:s + 2 * h]; e = (q ** 2).sum()
    gg = np.clip((mm[s:s + 2 * h] * q).sum() / e, .8 * G0, 1.2 * G0) if e > 1e-3 else G0
    num[s:s + 2 * h] += win * gg; den[s:s + 2 * h] += win
g = np.where(den > .05, num / np.maximum(den, .05), G0)
res = m - vv * g; e = int((C + .1) * sr), int((w[-1]["end"] - .1) * sr)
db = lambda z: 20 * np.log10(np.sqrt((z ** 2).mean()) + 1e-9)
print(f"desfase {lag/sr*1000:.1f} ms, ganancia {G0:.2f}, voz {db(vv[e[0]:e[1]]*G0):.1f} dB, música que queda {db(res[:, e[0]:e[1]]):.1f} dB")
# frase nueva
s = raw(MOT + "/frases/" + FR["archivo"], 1)[0]; on = FR["palabras"][0][1]
old = v[int(C * sr):int(w[-1]["end"] * sr)]; r = lambda z: np.sqrt((z[np.abs(z) > .02] ** 2).mean()); s = s * r(old) / r(s)
new = np.zeros(L); p = max(cut, int((C - on) * sr)); s = s[:L - p]; new[p:p + len(s)] = s; off = p / sr
o = m.copy(); f = 960; x = np.linspace(0, 1, f); o[:, cut + f:] = res[:, cut + f:]; o[:, cut:cut + f] = m[:, cut:cut + f] * (1 - x) + res[:, cut:cut + f] * x
o += new * G0; pk = np.abs(o[:, cut:]).max(); print("pico", round(pk, 2), "| frase", round(off + on, 2), "-", round(off + FR["palabras"][-1][2], 2), "| video", round(L / sr, 2))
write_wav(F + "/voice/mezcla.wav", o)
w = w[:i] + [dict(text=a, start=round(off + b, 3), end=round(off + e_, 3), type="word", who="N") for a, b, e_ in FR["palabras"]]
json.dump({**W, "words": w}, open(F + "/voice/words_scribe.json", "w"), ensure_ascii=False)
c["btn"] = ["SÍGUEME", "SIGUIENDO"]; c["bub"] = "COMENTA" if "GUEME" in c.get("bub", "").upper() else c.get("bub", "COMENTA"); c.setdefault("suave", 0.0); json.dump(c, open(F + "/cfg.json", "w"), ensure_ascii=False)
if not c["suave"]: c.pop("suave"); json.dump(c, open(F + "/cfg.json", "w"), ensure_ascii=False)
fps = eval(subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v:0", "-show_entries", "stream=r_frame_rate", "-of", "csv=p=0", base], text=True).strip().strip(","))
T0 = int(C - .4); T1 = c["total"]; TM = round((T0 + T1) / 2 * fps) / fps
env = dict(os.environ, FPS=str(int(fps)), OMP_NUM_THREADS="2")
if not c.get("suave"): write_wav(F + "/sound_tmp.wav", o); os.makedirs(F + "/sound", exist_ok=True); os.replace(F + "/sound_tmp.wav", F + "/sound/mix.wav")
P = [subprocess.Popen([sys.executable, MOT + "/fa_video.py", F, str(a), str(b)], env=dict(env, TRAMO=n_), stdout=open(f"{F}/{n_}.log", "w"), stderr=subprocess.STDOUT) for n_, a, b in (("p5", T0, TM), ("p6", TM, T1))]
assert not any([q.wait() for q in P]), open(F + "/p5.log").read()[-800:] + open(F + "/p6.log").read()[-800:]
mini = D + "/out/mini_vertical.jpg"; z = 5 / fps if fps < 29 else 0.2
V = (f"[0:v]trim=end_frame={round(T0*fps)},setpts=PTS-STARTPTS,setsar=1,format=yuv420p[c];[1:v]setsar=1,format=yuv420p[d];[2:v]setsar=1,format=yuv420p[e];"
     f"[3:v]scale=1080:1920,setsar=1,format=yuv420p[m];[m][c][d][e]concat=n=4:v=1:a=0[v];[4:a]adelay={round(z*1000)}:all=1,alimiter=limit=0.9:level=false[a]")
out = f"{F}/out/{N}_sigueme.mp4"
subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", base, "-i", F + "/p5.mp4", "-i", F + "/p6.mp4", "-loop", "1", "-framerate", str(fps), "-t", f"{z:.4f}", "-i", mini, "-i", F + "/voice/mezcla.wav",
                "-filter_complex", V, "-map", "[v]", "-map", "[a]", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-maxrate", "4300k", "-bufsize", "8M", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", out], check=True)
print("LISTO", out, round(os.path.getsize(out) / 1e6, 1), "MB")
