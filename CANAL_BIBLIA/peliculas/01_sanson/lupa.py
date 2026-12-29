"""lupa.py salida clave:t0:t1 …  — 6 cuadros grandes por fila de la película"""
import subprocess,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ThreadPoolExecutor as P
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",18)
def fr(t):return Image.frombytes("RGB",(500,281),subprocess.check_output(["ffmpeg","-v","error","-ss",str(t),"-i",sys.argv[2],"-frames:v","1","-vf","scale=500:281","-pix_fmt","rgb24","-f","rawvideo","-"]))
R=[(k,float(a)+(float(b)-float(a))*(i+.5)/4) for k,a,b in(z.split(":") for z in sys.argv[3:]) for i in range(4)]
I=list(P(4).map(lambda r:fr(r[1]),R));g=Image.new("RGB",(2000,281*(len(R)//4)))
for i,(r,im) in enumerate(zip(R,I)):ImageDraw.Draw(im).text((4,2),f"{r[0]} {r[1]:.1f}",font=F,fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0));g.paste(im,(i%4*500,i//4*281))
g.save(sys.argv[1],quality=88)
