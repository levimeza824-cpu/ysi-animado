"""hojav.py salida clave... : 4 cuadros de cada clip (inicio, 1/3, 2/3, final), 6 clips por hoja."""
import sys,subprocess,os
from PIL import Image,ImageDraw
o,K=sys.argv[1],sys.argv[2:];os.makedirs(o,exist_ok=True);n=8
for h in range(0,len(K),n):
    S=Image.new("RGB",(1560,n*220))
    for i,k in enumerate(K[h:h+n]):
        d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f"vid/crudo/{k}.mp4"]))
        for j in range(4):
            t=[.05,d*.33,d*.66,d-.15][j];subprocess.run(["ffmpeg","-v","error","-y","-ss",str(t),"-i",f"vid/crudo/{k}.mp4","-frames:v","1","-vf","scale=388:218",f"{o}/t.png"]);S.paste(Image.open(f"{o}/t.png"),(j*390,i*220))
        D=ImageDraw.Draw(S);D.rectangle((0,i*220,60,i*220+20),fill=0);D.text((4,i*220+3),f"{k} {d:.0f}s",fill="yellow",font_size=15)
    S.save(f"{o}/v{h//n:02d}.jpg",quality=82);print(h//n,K[h:h+n])
