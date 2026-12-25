"""puente.py entrada.mp4 salida.mp4 a-b [a-b …]: suaviza un tirón dentro de un clip; rehace los cuadros entre a y b con flujo óptico (movimiento repartido parejo)"""
import sys, subprocess, numpy as np, cv2
a = sys.argv; W, H = map(int, subprocess.check_output(["ffprobe", "-v", "error", "-select_streams", "v", "-show_entries", "stream=width,height", "-of", "csv=p=0", a[1]], text=True).strip().split(","))
fr = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", a[1], "-pix_fmt", "rgb24", "-f", "rawvideo", "-"]), np.uint8).reshape(-1, H, W, 3).copy()
Y, X = np.mgrid[0:H, 0:W].astype(np.float32); D = cv2.DISOpticalFlow_create(2); g = lambda i: cv2.cvtColor(fr[i], cv2.COLOR_RGB2GRAY)
for p in a[3:]:
    i, j = map(int, p.split("-")); A, B = fr[i].copy(), fr[j].copy(); f, b = D.calc(g(i), g(j), None), D.calc(g(j), g(i), None)
    for k in range(i+1, j):
        t = (k-i)/(j-i); u = cv2.remap(A, X-f[..., 0]*t, Y-f[..., 1]*t, 1, borderMode=cv2.BORDER_REFLECT); v = cv2.remap(B, X-b[..., 0]*(1-t), Y-b[..., 1]*(1-t), 1, borderMode=cv2.BORDER_REFLECT)
        fr[k] = cv2.addWeighted(u, 1-t, v, t, 0)
subprocess.run(["ffmpeg", "-v", "error", "-y", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", f"{W}x{H}", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "12", "-preset", "veryfast", "-pix_fmt", "yuv420p", a[2]], input=fr.tobytes(), check=True)
