# Ajusta cada clip hablado a la voz real, palabra por palabra (tiempos medidos con whisper en el clip y en la línea).
# vid/<id>_orig.mp4 -> vid/<id>.mp4   (mapa por tramos: tiempo de la línea -> tiempo del clip)
import re, os, json, subprocess, numpy as np
H = os.path.dirname(os.path.abspath(__file__)); FPS = 30
D = '''8 ¿Tú@0.00-0.52 vienes@0.52-0.92 a@0.92-1.04 mí?@1.04-1.24 Soy@1.92-2.30 yo@2.30-2.54 el@2.54-2.66 que@2.66-2.76 necesitaba@2.76-3.48 que@3.48-3.66 te@3.66-3.82 bautizara.@3.82-4.50 | ¿Tú@0.00-0.26 viedes@0.26-0.72 a@0.72-0.82 mí?@0.82-0.98 Soy@1.56-1.88 yo@1.88-2.22 el@2.22-2.38 que@2.38-2.48 necesita@2.48-2.88 que@2.88-3.14 tú@3.14-3.40 bautices.@3.58-4.10
9 Hazlo@0.00-0.84 Juan.@0.84-1.16 Así@1.88-2.60 debe@2.60-2.84 ser.@2.84-3.16 | Hazlo@0.00-0.52 Juan,@0.52-0.80 así@1.34-1.58 debe@1.58-1.86 ser.@1.86-2.16
20 Tienes@0.00-0.82 hambre.@0.82-1.20 Si@2.24-2.32 de@2.32-2.44 verdad@2.44-2.70 eres@2.70-3.00 el@3.00-3.18 Hijo@3.18-3.40 de@3.40-3.56 Dios,@3.56-3.84 convierte@4.64-5.08 estas@5.08-5.34 piedras@5.34-5.78 en@5.78-6.00 pan.@6.00-6.18 | Tienes@0.00-0.50 hambre,@0.50-0.88 si@1.48-1.70 de@1.70-1.82 verdad@1.82-2.10 eres@2.10-2.42 el@2.42-2.60 Hijo@2.60-2.80 de@2.80-2.94 Dios,@2.94-3.22 convierte@3.74-4.18 estas@4.18-4.42 piedras@4.42-4.90 en@4.90-5.06 pan.@5.06-5.26
21 No@0.00-0.32 solo@0.32-0.64 de@0.64-0.82 pan@0.82-1.12 vive@1.12-1.40 el@1.40-1.68 hombre,@1.68-1.98 sino@2.60-2.94 de@2.94-3.16 lo@3.16-3.28 que@3.28-3.48 Dios@3.48-3.76 dice.@3.76-4.18 | No@0.00-0.20 solo@0.20-0.54 de@0.54-0.74 pan@0.74-1.04 vive@1.04-1.24 el@1.24-1.44 hombre,@1.44-1.70 sino@2.00-2.36 de@2.36-2.54 lo@2.54-2.64 que@2.64-2.78 Dios@2.78-3.02 dice.@3.02-3.42
23 ¡Salta!@0.00-0.70 Está@1.82-2.12 escrito@2.12-2.50 que@2.50-2.74 los@2.74-2.90 ángeles@2.90-3.40 te@3.40-3.64 van@3.64-3.80 a@3.80-4.00 sostener.@4.00-4.46 | ¡Salta!@0.00-0.38 Está@0.82-1.06 escrito@1.06-1.40 que@1.40-1.60 los@1.60-1.74 ángeles@1.74-2.18 te@2.18-2.32 van@2.32-2.48 a@2.48-2.56 sostener.@2.56-3.02
25 También@0.00-0.60 está@0.60-0.86 escrito@0.86-1.24 No@2.00-2.58 pongas@2.58-3.16 a@3.16-3.34 prueba@3.34-3.66 a@3.66-4.04 Dios.@4.04-4.26 | Bien@0.00-0.28 está@0.28-0.52 escrito,@0.52-0.92 no@1.58-1.72 pongas@1.72-2.28 a@2.28-2.38 prueba@2.38-2.64 a@2.64-2.94 Dios.@2.94-3.06
27 Todo@0.00-0.28 esto@0.28-0.62 es@0.62-0.86 tuyo,@0.86-1.38 sin@1.70-1.96 dolor,@1.96-2.34 sin@2.78-3.10 cruz,@3.10-3.76 solo@4.18-4.52 arrodillate@4.52-5.16 ante@5.16-5.40 mí.@5.40-5.66 | Todo@0.00-0.20 esto@0.20-0.50 es@0.50-0.70 tuyo,@0.70-1.12 sin@1.48-1.72 dolor,@1.72-2.08 sin@2.52-2.76 cruz,@2.76-3.36 solo@3.70-3.96 arrodillate@3.96-4.58 ante@4.58-4.78 mí.@4.78-5.00
29 Vete@0.00-0.64 de@0.64-0.76 aquí.@0.76-1.00 Solo@1.72-2.14 a@2.14-2.40 Dios@2.40-2.62 se@2.62-3.02 adora.@3.02-3.34 | ¡Vete@0.00-0.28 de@0.28-0.42 aquí!@0.42-0.64 ¡Solo@0.98-1.42 a@1.42-1.58 Dios@1.58-1.78 se@1.78-2.02 adora!@2.02-2.32'''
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
