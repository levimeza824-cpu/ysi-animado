"""Hojas grandes, 1 cuadro por segundo con tiempo y clave de plano, para revisar cuerpos y manos"""
import subprocess,numpy as np,sys
from PIL import Image,ImageDraw,ImageFont
from concurrent.futures import ThreadPoolExecutor as P
import monta as M
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",17)
ini=[(p[1] if isinstance(p[1],(int,float)) else 0,p[0]) for p in M.PL]
def h(k):
    a=k*35;x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-ss",str(a+.4),"-t","35","-i","out/Sanson_yt.mp4","-vf","fps=1:round=down,scale=400:226","-pix_fmt","rgb24","-f","rawvideo","-"]),np.uint8).reshape(-1,226,400,3)
    g=Image.new("RGB",(2000,226*7))
    for i,z in enumerate(x[:35]):
        im=Image.fromarray(z);d=ImageDraw.Draw(im);t=a+i+.4
        n=[c for s,c in ini if s<=t];d.text((4,2),f"{t:.0f} {n[-1] if n else ''}",font=F,fill=(255,255,0),stroke_width=2,stroke_fill=(0,0,0));g.paste(im,(i%5*400,i//5*226))
    g.save(f"hojas/an{k:02d}.jpg",quality=88)
if __name__=="__main__":list(P(4).map(h,range(18)))
