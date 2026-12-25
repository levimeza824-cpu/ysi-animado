"""estira.py entrada salida desde hasta duración: reparte ese trozo en la nueva duración con flujo óptico, 24 cuadros/s"""
import sys, subprocess, numpy as np, cv2
cv2.setNumThreads(1); a = sys.argv; src = open("../_motor/serie/labios.py").read(); exec(src[src.index("def morph"):src.index("SOLO =")])
fr = np.frombuffer(subprocess.check_output(["ffmpeg", "-v", "error", "-i", a[1], "-f", "rawvideo", "-pix_fmt", "rgb24", "-"]), np.uint8).reshape(-1, 1280, 720, 3)
n = int(round(float(a[5])*24)); p = subprocess.Popen(["ffmpeg", "-y", "-v", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", "720x1280", "-r", "24", "-i", "-", "-c:v", "libx264", "-crf", "13", "-preset", "veryfast", "-pix_fmt", "yuv420p", a[2]], stdin=subprocess.PIPE)
for u in np.linspace(float(a[3])*24, min(float(a[4])*24, len(fr)-1.01), n): p.stdin.write(cuadro(fr, u).tobytes())
p.stdin.close(); p.wait()
