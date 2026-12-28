"""empuje.py plano...: acercamiento lento de cámara a clips tranquilos (deja copia en rev/.q<plano>.mp4)"""
import sys, os, shutil, subprocess, cv2, numpy as np
for k in sys.argv[1:]:
    v, o = f"vid/{k}.mp4", f"rev/.q{k}.mp4"
    if not os.path.exists(o): shutil.copy(v, o)
    c = cv2.VideoCapture(o); W, H, n = int(c.get(3)), int(c.get(4)), int(c.get(7)); p = subprocess.Popen(f"ffmpeg -v error -y -f rawvideo -pix_fmt bgr24 -s {W}x{H} -r 24 -i - -c:v libx264 -crf 14 -preset fast -pix_fmt yuv420p {v}".split(), stdin=subprocess.PIPE)
    for i in range(n):
        ok, f = c.read()
        if not ok: break
        z = 1+.13*i/n; x, y = W/2, H*.42; p.stdin.write(cv2.warpAffine(f, np.float32([[z, 0, x*(1-z)], [0, z, y*(1-z)]]), (W, H), flags=cv2.INTER_CUBIC, borderMode=cv2.BORDER_REPLICATE).tobytes())
    p.stdin.close(); p.wait()
