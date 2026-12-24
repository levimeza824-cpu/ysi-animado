# Ajusta cada clip hablado a la voz real, palabra por palabra (tiempos medidos con whisper en el clip y en la línea).
# vid/<id>_orig.mp4 -> vid/<id>.mp4   (mapa por tramos: tiempo de la línea -> tiempo del clip)
import re, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); FPS = 30
D = '''9 Vuelve@0.00-1.08 a@1.08-1.30 hondo@1.30-1.76 y@1.76-2.44 echa@2.44-2.78 las@2.78-3.00 redes.@3.00-3.32 | Vuelve@0.00-0.44 al@0.44-0.56 hondo@0.56-0.96 y@0.96-1.48 echa@1.48-1.70 las@1.70-1.88 redes.@1.88-2.12
10 Maestro,@1.26-1.84 no@2.22-2.40 hay@2.40-2.50 nada,@2.50-2.78 pero@3.88-4.12 si@4.12-4.30 tú@4.30-4.44 lo@4.44-4.56 dices@4.56-4.88 lo@4.88-5.34 haré.@5.34-5.64 | Maestro,@0.60-1.08 no@1.46-1.66 hay@1.66-1.80 nada,@1.80-2.14 pero@2.88-3.12 si@3.12-3.42 tú@3.42-3.56 lo@3.56-3.70 dices,@3.70-4.08 lo@4.50-4.68 haré.@4.68-4.98
14 Alejate@0.00-0.86 de@0.86-1.02 mí,@1.02-1.20 señor.@1.34-1.58 Soy@2.42-2.70 un@2.70-2.96 hombre@2.96-3.20 malo.@3.20-3.70 | Alejate@0.00-0.76 de@0.76-0.88 mí,@0.88-1.14 señor.@1.28-1.52 Soy@2.04-2.24 un@2.24-2.40 hombre@2.40-2.62 malo.@2.62-3.16
15 No@0.00-0.44 tengas@0.44-0.84 miedo,@0.84-1.14 desde@1.74-2.04 hoy@2.04-2.46 vas@2.46-3.22 a@3.22-3.38 pescar@3.38-3.84 personas.@3.84-4.28 | No@0.00-0.28 tengas@0.28-0.66 miedo,@0.66-0.98 desde@1.46-1.74 hoy@1.74-2.12 vas@2.12-2.62 a@2.62-2.80 pescar@2.80-3.26 personas.@3.26-3.68
20 ¿Yo?@0.00-0.60 ¿Estás@2.42-2.98 seguro?@2.98-3.32 | ¿Yo?@0.00-0.42 ¿Estás@1.32-1.88 seguro?@1.88-2.18
23 ¿Por@0.00-0.58 qué@0.58-0.96 come@0.96-1.44 con@1.44-2.00 esa@2.00-2.28 gente?@2.28-2.72 | ¿Por@0.00-0.20 qué@0.20-0.42 come@0.42-0.78 con@0.78-1.02 esa@1.02-1.16 gente?@1.16-1.52
24 Los@0.00-0.46 sanos@0.46-0.92 no@0.92-1.08 necesitan@1.08-1.72 médico.@1.72-2.08 Los@3.25-3.42 enfermos@3.42-4.08 sí.@4.08-4.26 | Los@0.00-0.24 sanos@0.24-0.74 no@0.74-1.02 necesitan@1.02-1.58 médico,@1.58-1.94 los@2.54-2.62 enfermos@2.62-3.22 sí.@3.22-3.36
31 Maestro,@0.00-0.76 yo@1.44-1.50 nunca@1.50-1.94 te@1.94-2.28 voy@2.40-2.58 a@2.58-2.70 fallar.@2.70-3.22 | Maestro,@0.00-0.56 yo@1.18-1.26 nunca@1.26-1.70 te@1.70-1.98 voy@1.98-2.16 a@2.16-2.26 fallar.@2.26-2.70
19 Sí@0.72-1.00 gueme@1.00-1.31 | Sí@0.06-0.25 gueme@0.25-0.46'''
T = json.load(open(H+"/times.json")); DUR = {a[0]: b[1]-a[1] for a, b in zip(T, T[1:])}
P = lambda s: [(float(a), float(b)) for a, b in re.findall(r"@([\d.]+)-([\d.]+)", s)]
for ln in D.splitlines():
    i = int(ln.split()[0]); c, l = (P(x) for x in ln.split("|")); assert len(c) == len(l), i
    o, v = f"{H}/vid/{i}_orig.mp4", f"{H}/vid/{i}.mp4"
    if not os.path.exists(o): os.rename(v, o)
    w, h = 720, 1280
    fr = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", o, "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]), np.uint8).reshape(-1, h, w, 3)
    L = len(fr)/24
    xs, ys = [0.0], [max(0, c[0][1]-l[0][1])]
    for k in range(len(c)):
        for a, b in ((l[k][0], c[k][0]), (l[k][1], c[k][1])):
            if k == 0 and a == 0: continue
            if a > xs[-1]+.05 and b > ys[-1]+.02: xs.append(a); ys.append(b)
    end = DUR[i]+.35; xs.append(end); ys.append(max(ys[-1]+.02, min(L-.05, ys[-1]+(end-xs[-2]))))
    t = np.arange(int(end*FPS))/FPS; idx = np.clip(np.round(np.interp(t, xs, ys)*24).astype(int), 0, len(fr)-1)
    p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{w}x{h}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-crf", "14", "-preset", "veryfast", "-pix_fmt", "yuv420p", v], stdin=subprocess.PIPE)
    p.stdin.write(fr[idx].tobytes()); p.stdin.close(); p.wait()
    print(i, "clip %.2f -> %.2f s" % (L, end), "inicio", round(ys[0], 2), "vel", np.round(np.diff(ys)/np.diff(xs), 1).tolist())
