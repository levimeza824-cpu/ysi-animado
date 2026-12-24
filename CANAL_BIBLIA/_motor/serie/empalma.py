"""empalma.py entrada.mp4 salida.mp4 cuadro_antes cuadro_despues [desde] [x0,y0,x1,y1] [fundido]: borra un corte escondido en un clip. La cámara se acerca poco a poco (desde el cuadro
'desde') hasta coincidir con el encuadre de después del corte, y los cuadros del medio se funden ya alineados."""
import sys, subprocess, numpy as np, cv2
a = sys.argv; A, B = int(a[3]), int(a[4]); C = int(a[5]) if len(a) > 5 else max(0, A-30)
W, H = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", a[1]], text=True).strip().split(","))
fr = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", a[1], "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]), np.uint8).reshape(-1, H, W, 3)
g = lambda i: cv2.resize(cv2.cvtColor(fr[i], cv2.COLOR_RGB2GRAY), (W//3, H//3), interpolation=cv2.INTER_AREA)
# manda el personaje: se busca su recorte (x0,y0,x1,y1 en 0-1) a varios tamaños en el cuadro de después
bx = [float(v) for v in a[6].split(",")] if len(a) > 6 else [.2, .25, .8, .65]
x0, y0, x1, y1 = int(bx[0]*W/3), int(bx[1]*H/3), int(bx[2]*W/3), int(bx[3]*H/3); t = g(A)[y0:y1, x0:x1]; best = (-1,)
for e in np.arange(.9, 1.4, .01):
    u = cv2.resize(t, None, fx=e, fy=e, interpolation=cv2.INTER_LINEAR)
    if u.shape[0] >= H//3 or u.shape[1] >= W//3: break
    _, v, _, c = cv2.minMaxLoc(cv2.matchTemplate(g(B), u, cv2.TM_CCOEFF_NORMED))
    if v > best[0]: best = (v, e, c)
v, e, c = best; M = np.float64([[e, 0, (c[0]-x0*e)*3], [0, e, (c[1]-y0*e)*3]]); print("parecido", round(v, 2), "zoom", round(e, 2), "mov", M[:, 2].round())
def enc(im, k):
    q = np.eye(2, 3)*(1-k)+M*k; q = np.float32(q); e = cv2.warpAffine(im, q, (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REFLECT); return e
o = subprocess.Popen(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", a[2]], stdin=subprocess.PIPE)
R = int(a[7]) if len(a) > 7 else 0   # medio fundido en cuadros: con R>0 los dos encuadres se mezclan de A-R a B+R (cada lado sigue con su último cuadro)
for i in range(len(fr)):
    k = min(1, max(0, (i-C)/(A-C))); k = k*k*(3-2*k); w = min(1, max(0, (i-(A-R))/(B-A+2*R))); w = w*w*(3-2*w)
    x = enc(fr[min(i, A)], k) if w < 1 else None; y = fr[max(i, B)] if w > 0 else None
    f = x if w == 0 else y if w == 1 else cv2.addWeighted(x, 1-w, y, w, 0)
    o.stdin.write(np.ascontiguousarray(f).tobytes())
o.stdin.close(); o.wait()
