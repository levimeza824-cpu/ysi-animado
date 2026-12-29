from PIL import Image,ImageDraw,ImageFont,ImageFilter
W,H=1280,720
def cap(n,lines):
    im=Image.new('RGBA',(W,H));sh=Image.new('RGBA',(W,H));y=H-70-54*len(lines)
    for l in lines:
        f=ImageFont.truetype('cinzel.ttf',42);x=(W-f.getlength(l))/2
        ImageDraw.Draw(sh).text((x,y),l,font=f,fill=(0,0,0,255),stroke_width=6,stroke_fill=(0,0,0,255))
        ImageDraw.Draw(im).text((x,y),l,font=f,fill=(250,236,205,255));y+=54
    o=sh.filter(ImageFilter.GaussianBlur(7));o=Image.alpha_composite(o,o);Image.alpha_composite(o,im).save(n)
cap('t1.png',['¿Quién pudo vencer','al hombre más fuerte?']);cap('t2.png',['Ningún ejército pudo con él'])
cap('t3.png',['Lo venció la persona','que más amaba']);cap('t4.png',['Se rieron demasiado pronto'])
cap('t5.png',['“Señor, solo una vez más”'])
im=Image.new('RGBA',(W,H),(0,0,0,255));g=Image.new('RGBA',(W,H));m=Image.new('L',(W,H))
f=ImageFont.truetype('cinzel.ttf',170);s='SANSÓN';x=(W-f.getlength(s))/2;ImageDraw.Draw(m).text((x,210),s,font=f,fill=255)
gr=Image.new('RGBA',(1,H));[gr.putpixel((0,y),tuple(int(a+(b-a)*max(0,min(1,(y-225)/190))) for a,b in zip((255,232,160),(176,112,34)))+(255,)) for y in range(H)]
glow=Image.new('RGBA',(W,H),(200,110,20,255));glow.putalpha(m.filter(ImageFilter.GaussianBlur(26)).point(lambda v:int(v*.6)))
im=Image.alpha_composite(im,glow);im.paste(gr.resize((W,H)),(0,0),m)
f=ImageFont.truetype('cinzel.ttf',40);s='El secreto que lo destruyó';ImageDraw.Draw(im).text(((W-f.getlength(s))/2,440),s,font=f,fill=(225,205,165,255));im.convert('RGB').save('titulo.png')
