# python3 make_grande.py <carpeta con n2bols.png y n5.png> <salida.jpg base> : portada con el heroe grande de medio cuerpo, sin amarillo
import sys,os,numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter,ImageEnhance
H=os.path.dirname(os.path.abspath(__file__));F=H+'/../../../../CANAL_HISTORIA/_fuentes/Montserrat-Black.ttf';f=lambda n:ImageFont.truetype(F,n);S=sys.argv[1];w,h=2560,1440
g=Image.open(S+'/n5.png').convert('RGBA');e0=Image.open(S+'/n2bols.png').convert('RGBA')
#            fondo centro      fondo borde     luz tras el heroe  gris de la multitud (base, contraste)
COL=dict(plomo=((168,174,184),(84,90,101),(214,219,228),120,(30,.50)),oscuro=((62,67,80),(12,13,18),(150,160,182),105,(12,.40)))
for N,(a,b,luz,fu,(k0,k1)) in COL.items():
    y,x=np.mgrid[0:h,0:w];d=np.clip(np.hypot(x-.68*w,y-.42*h)/(.62*w),0,1)[...,None];q=(1-d)*np.array(a)+d*np.array(b);q+=np.random.default_rng(1).normal(0,1.2,q.shape[:2])[...,None];q=Image.fromarray(np.clip(q,0,255).astype('u1')).convert('RGBA')
    L=g.convert('L').point(lambda v:int(k0+v*k1));L=Image.merge('RGBA',[L,L,L.point(lambda v:min(255,int(v*1.06+2))),g.split()[3]])
    for sc,dy,bl,br in((1.1,-60,3,.98),(1.38,120,2,.80)):
        A=L.resize((int(w*sc),int(h*sc)),Image.LANCZOS).filter(ImageFilter.GaussianBlur(bl));A=Image.merge('RGBA',[*ImageEnhance.Brightness(A.convert('RGB')).enhance(br).split(),A.split()[3]]);z=Image.new('RGBA',(w,h),(0,0,0,0));z.paste(A,(int((w-A.width)/2)-60,dy+int(60*sc)));q.alpha_composite(z)
    lu=Image.new('L',(w,h),0);ImageDraw.Draw(lu).ellipse((1380,440,2170,1400),fill=fu);q.paste(Image.new('RGBA',(w,h),luz+(255,)),(0,0),lu.filter(ImageFilter.GaussianBlur(110)))
    T=970;e=e0.resize((T,T),Image.LANCZOS);z=Image.new('RGBA',(w,h),(0,0,0,0));z.paste(e,(1775-T//2,h-T+5));m=z.split()[3]
    so=Image.new('RGBA',(w,h),(8,9,14,0));so.putalpha(m.point(lambda v:int(v*.5)).filter(ImageFilter.GaussianBlur(26)));q.alpha_composite(so,(14,18))
    bo=Image.new('RGBA',(w,h),(255,255,255,255));bo.putalpha(m.filter(ImageFilter.MaxFilter(9)).filter(ImageFilter.GaussianBlur(1)));q.alpha_composite(bo);q.alpha_composite(z)
    d=ImageDraw.Draw(q)
    for t,yy,n,co in(('BRAVELY',520,170,'#ffffff'),('ANIMATED',680,143,'#ffd23c')):
        mf=f(n);d.text((540,yy+12),t,font=mf,fill='#14161f',stroke_width=22,stroke_fill='#14161f');d.text((540,yy),t,font=mf,fill=co,stroke_width=17,stroke_fill='#14161f');d.text((540,yy),t,font=mf,fill=co)
    mf=f(44);t='WHAT IF IT WAS YOU?';x1=d.textlength(t,font=mf);d.rounded_rectangle((534,852,534+x1+52,922),35,fill='#e8202a',outline='#14161f',width=7);d.text((560,887),t,font=mf,fill='white',anchor='lm')
    q=q.convert('RGB');q.save(f'{H}/portada_grande_{N}_youtube.jpg',quality=93);q.crop((0,466,2560,1440)).resize((1640,624),Image.LANCZOS).save(f'{H}/portada_grande_{N}_facebook.jpg',quality=94)
