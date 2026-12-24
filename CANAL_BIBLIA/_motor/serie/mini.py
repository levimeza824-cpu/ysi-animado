"""Miniaturas de la serie. mini.py <carpeta>: usa cfg.json "mini": {l1,l2,box,img, yt:[[texto,"c"|"r"],…], cara: 0..1 (alto de la cara), y: recorte vertical instagram}"""
import os, sys, json
from PIL import Image, ImageDraw, ImageFont, ImageFilter
M = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(M, "..", "..", "..", "ESPANOL", "_dinero"))
from kit import BLACK  # noqa
H_ = os.path.abspath(sys.argv[1]); C = json.load(open(H_+"/cfg.json"))["mini"]; IMG = f"{H_}/img/{C['img']}"
CREAM, RED, YEL, INK = (255, 246, 228), (230, 52, 40), (255, 205, 40), (24, 16, 10)
def fit(t, size, maxw):
    f = ImageFont.truetype(BLACK, size)
    while f.getlength(t) > maxw: f = ImageFont.truetype(BLACK, f.size-4)
    return f
def caja(im, x, y, size, maxw, centro):
    f = fit(C["box"], size, maxw); w, h = int(f.getlength(C["box"])+f.size*1.4), int(f.size*1.7); x = (im.width-w)//2 if centro else x; d = ImageDraw.Draw(im)
    d.rounded_rectangle([x+7, y+9, x+w+7, y+h+9], h//3, fill=(20, 12, 8)); d.rounded_rectangle([x, y, x+w, y+h], h//3, fill=YEL, outline=INK, width=4); d.text((x+w/2, y+h/2), C["box"], font=f, fill=INK, anchor="mm")
def vert(W, H, out, top, yf):
    bg = Image.open(IMG).convert("RGB"); s = max(W/bg.width, H/bg.height); bg = bg.resize((int(bg.width*s), int(bg.height*s)), Image.LANCZOS); x0, y0 = (bg.width-W)//2, int((bg.height-H)*yf); im = bg.crop((x0, y0, x0+W, y0+H)).convert("RGBA")
    g = Image.new("RGBA", (W, H), (0, 0, 0, 0)); gd = ImageDraw.Draw(g); th = int(H*top)
    for y in range(int(th*1.5)): gd.line([(0, y), (W, y)], fill=(28, 14, 8, max(0, 235 if y < th*.75 else int(235*(1-(y-th*.75)/(th*.75))))))
    im = Image.alpha_composite(im, g).convert("RGB"); d = ImageDraw.Draw(im); y = int(th*.12)
    for t, f, c in ((C["l1"], fit(C["l1"], int(H*.055), W*.86), CREAM), (C["l2"], fit(C["l2"], int(H*.085), W*.92), RED)):
        d.text(((W-f.getlength(t))/2, y), t, font=f, fill=c, stroke_width=max(4, f.size//14), stroke_fill=INK); y += int(f.size*1.12)
    caja(im, 0, int(H*(.665 if H == 1920 else .82)), int(W*.062), W*.7, True); im.save(f"{H_}/out/{out}", quality=92)
vert(1080, 1920, "mini_vertical.jpg", .24, .5); vert(1080, 1350, "mini_instagram.jpg", .28, C.get("y", .1))
W, H = 1280, 720; src = Image.open(IMG).convert("RGB"); b = src.resize((W, int(src.height*W/src.width)), Image.LANCZOS).crop((0, 500, W, 1220)).filter(ImageFilter.GaussianBlur(26)).point(lambda v: int(v*.45))
w = 640; p = src.resize((w, int(src.height*w/src.width)), Image.LANCZOS); y = int(max(0, min(p.height-H, p.height*C["cara"]-H*.42))); p = p.crop((0, y, w, y+H)); m = Image.new("L", (w, H), 255); d = ImageDraw.Draw(m)
for x in range(110): d.line([(x, 0), (x, H)], fill=int(255*x/110))
b.paste(p, (W-w, 0), m); d = ImageDraw.Draw(b); y = 70
for t, c in C["yt"]: f = fit(t, 126, 640); d.text((40, y), t, font=f, fill=RED if c == "r" else CREAM, stroke_width=max(5, f.size//13), stroke_fill=INK); y += int(f.size*1.13)
caja(b, 40, 612, 40, 560, False); b.save(H_+"/out/mini_youtube.jpg", quality=92)
a = [Image.open(f"{H_}/out/{n}.jpg") for n in ("mini_vertical", "mini_instagram", "mini_youtube")]; o = Image.new("RGB", (1500, 640)); x = 0
for i in a: i = i.resize((int(i.width*(640 if i.height > i.width else 380)/i.height), 640 if i.height > i.width else 380)); o.paste(i, (x, 0)); x += i.width+8
o.save(H_+"/out/.hoja.jpg")
