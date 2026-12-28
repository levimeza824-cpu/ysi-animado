import os, sys
sys.path.insert(0, ".."); import make_mini_ep as K
from PIL import Image, ImageFont, ImageFilter, ImageEnhance
os.makedirs("mini", exist_ok=True)
sz = lambda t, w, n: next(s for s in range(n, 20, -2) if ImageFont.truetype(K.FB, s).getlength(t) <= w)
def hace(n, img, l1, l2, roja, top, y0):
    s = Image.open(img).convert("RGBA"); v = s.resize((1080, 1920), Image.LANCZOS)
    K.gold(v, (540, top), f"{l1} {l2}", sz(f"{l1} {l2}", 960, 130)); K.redbox(v, 540, 1560, roja, sz(roja, 820, 88))
    v.convert("RGB").save(f"mini/{n}_vertical.jpg", quality=92)
    b = ImageEnhance.Brightness(s.resize((1280, 2276)).crop((0, 500, 1280, 1220)).filter(ImageFilter.GaussianBlur(14))).enhance(.4)
    f = s.resize((680, 1209), Image.LANCZOS).crop((0, y0, 680, y0 + 720)); m = Image.new("L", (680, 720), 255)
    for x in range(120): m.paste(int(255 * x / 120), (x, 0, x + 1, 720))
    b.paste(f, (600, 0), m); q = min(sz(l1, 590, 150), 150)
    K.gold(b, (320, 200), l1, q); K.gold(b, (320, 350), l2, sz(l2, 580, 150)); K.redbox(b, 320, 540, roja, sz(roja, 480, 72))
    b.convert("RGB").save(f"mini/{n}_youtube.jpg", quality=92)
hace("A", "img/mA.png", "¿QUÉ", "ESCONDE?", "¡SU ESPOSO NO SABE!", 215, 150)
hace("B", "img/mB.png", "¡ERA", "MILLONARIA!", "Y NO LE DIJO", 215, 185)
c = Image.new("RGB", (1500, 860))
for i, n in enumerate("AB"):
    c.paste(Image.open(f"mini/{n}_vertical.jpg").resize((480, 853)), (i * 485, 0)); c.paste(Image.open(f"mini/{n}_youtube.jpg").resize((520, 293)), (975, i * 300))
c.save("/tmp/claude-0/s/206803743164/scratchpad/mm.jpg")
