# Hoja numerada de las escenas + voces en el orden de la historia
import subprocess
from PIL import Image, ImageDraw, ImageFont
ids=[str(i) for i in range(1,20)]+["20a","20b"]
F=ImageFont.truetype("/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf",34)
c=Image.new("RGB",(7*300,3*533),"white"); d=ImageDraw.Draw(c)
for i,x in enumerate(ids):
    X,Y=300*(i%7),533*(i//7)
    c.paste(Image.open(f"img/{x}.jpg").resize((296,529)),(X,Y))
    d.rounded_rectangle((X+8,Y+8,X+20+22*len(x)+10,Y+54),10,fill="#ffd400"); d.text((X+18,Y+11),x,font=F,fill="black")
c.save("escenas.jpg",quality=90)
M,J,P,C,D="mateo jesus papa cazatalentos doctora".split()
L=[(J,0,3.3),(M,0,2.72),(P,0,9),(M,2.72,4.85),(None,0,2),(C,0,9),(D,0,9),(None,0,5.5),(M,4.9,11.72),
(J,3.35,6.5),(M,11.75,14.55),(J,6.55,9.7),(None,0,2.5),(J,9.72,13.1),(J,13.15,17.2),("papa2",0,9),(None,0,.6),(J,17.3,20.25),(M,14.65,17),(J,20.35,22.1),(None,0,3),(J,22.2,29.65)]
a=[];f=""
for i,(v,s,e) in enumerate(L):
    a+= ["-f","lavfi","-t",str(e),"-i","anullsrc=r=44100:cl=mono"] if v is None else ["-i",f"voice/{v}.mp3"]
    f+=f"[{i}]"+("" if v is None else f"atrim={s}:{e},asetpts=PTS-STARTPTS,")+f"aformat=sample_rates=44100:channel_layouts=mono[a{i}];"
f+="".join(f"[a{i}]" for i in range(len(L)))+f"concat=n={len(L)}:v=0:a=1,loudnorm=I=-15:TP=-1.5"
subprocess.run(["ffmpeg","-v","error","-y",*a,"-filter_complex",f,"-b:a","160k","voces_en_orden.mp3"],check=True)
