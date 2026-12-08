# Leyendas de Medianoche: 2.ª tanda de marca (pedido del usuario, 8 dic 2026), más oscura y con miedo:
# 3 fotos de perfil nuevas y portadas (YouTube y Facebook) con "SUSCRÍBETE… ¿O TE DA MIEDO?".
# Uso: PY make_marca_v2.py  -> salida/perfil_ojos.png, perfil_gris.png, perfil_fantasma.png,
#      portada_youtube_miedo.jpg (+ _guia), portada_facebook_miedo.jpg
import os, random, sys
from PIL import Image, ImageDraw, ImageFilter
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from make_marca_misterio import (OUT, INK, GREEN, SPOOK, SERIF, BLACKF, sky, moon, hill, house, tree, fog, eyes, ghost, bat, title)

RED = (225, 35, 45, 255)


def dark_sky(w, h, seed=1):
    im = sky(w, h)
    sh = Image.new("RGBA", (w, h), (0, 0, 0, 110))                       # más oscuro que la 1.ª tanda
    im.alpha_composite(sh)
    d = ImageDraw.Draw(im); r = random.Random(seed)
    for _ in range(int(w * h / 2500)):
        x, y, rr = r.uniform(0, w), r.uniform(0, h * .7), r.choice((1, 1, 1, 2))
        d.ellipse([x - rr, y - rr, x + rr, y + rr], fill=(255, 255, 235, r.randint(90, 220)))
    return im


def glow_eyes(im, cx, cy, r, col=(255, 40, 40)):
    """dos ojos que brillan en la oscuridad (almendrados)"""
    g = Image.new("RGBA", im.size, (0, 0, 0, 0)); d = ImageDraw.Draw(g)
    for ex in (cx - r * 1.7, cx + r * 1.7):
        d.ellipse([ex - r * 2.6, cy - r * 1.8, ex + r * 2.6, cy + r * 1.8], fill=col + (90,))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(r * 1.1)))
    d = ImageDraw.Draw(im)
    for s_, ex in ((-1, cx - r * 1.7), (1, cx + r * 1.7)):
        e = Image.new("RGBA", (400, 200), (0, 0, 0, 0)); ed = ImageDraw.Draw(e)
        ed.ellipse([0, 0, 399, 199], fill=(255, 245, 225, 255))
        ed.ellipse([170, 10, 230, 190], fill=(40, 0, 0, 255))
        e = e.resize((int(r * 2.2), int(r * 1.0))).rotate(-14 * s_, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(e, (int(ex - e.width / 2), int(cy - e.height / 2)))


def alien_head(size, glow=True):
    w = h = size
    im = Image.new("RGBA", (w, int(h * 1.15)), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    col = (96, 104, 118, 255)
    d.ellipse([w * .12, 0, w * .88, h * .86], fill=col)
    d.polygon([(w * .2, h * .62), (w * .8, h * .62), (w * .58, h * .98), (w * .42, h * .98)], fill=col)
    d.rectangle([w * .42, h * .95, w * .58, h * 1.15], fill=col)
    sh = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(sh).ellipse([w * .52, 0, w * 1.0, h * .9], fill=(30, 34, 52, 120))
    im.alpha_composite(Image.composite(sh, Image.new("RGBA", im.size, (0, 0, 0, 0)), im.split()[3]))
    if glow:
        g = Image.new("RGBA", im.size, (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([w * .1, h * .25, w * .9, h * .62], fill=(200, 255, 210, 140))
        im.alpha_composite(g.filter(ImageFilter.GaussianBlur(w * .05)))
    for s_ in (-1, 1):
        e = Image.new("RGBA", (200, 110), (0, 0, 0, 0)); ed = ImageDraw.Draw(e)
        ed.ellipse([0, 0, 199, 109], fill=(235, 255, 225, 255) if glow else (6, 6, 10, 255))
        e = e.resize((int(w * .32), int(h * .15))).rotate(28 * s_, expand=True, resample=Image.BICUBIC)
        im.alpha_composite(e, (int(w * (.5 + s_ * .17) - e.width / 2), int(h * .44 - e.height / 2)))
    return im


def save_perfil(im, name):
    W = im.width
    im.convert("RGB").save(os.path.join(OUT, name + ".png"))
    m = Image.new("L", (W, W), 0); ImageDraw.Draw(m).ellipse([0, 0, W, W], fill=255)
    v = Image.new("RGBA", (W, W), (255, 255, 255, 255)); v.paste(im, (0, 0), m)
    return v


def perfiles():
    W = 800
    # A) ojos rojos en la oscuridad + luna detrás
    a = dark_sky(W, W, 3)
    moon(a, 560, 230, 150)
    hill(a, W, W, 820, 300, 120, (10, 6, 16, 255))
    fog(a, 600, 200, 50, 4)
    sil = Image.new("RGBA", (W, W), (0, 0, 0, 0)); sd = ImageDraw.Draw(sil)          # figura con capucha
    sd.polygon([(400, 150), (560, 330), (585, 520), (700, 640), (760, W), (40, W), (100, 640), (215, 520), (240, 330)], fill=(6, 4, 10, 255))
    sd.ellipse([285, 300, 515, 520], fill=(2, 1, 4, 255))
    a.alpha_composite(sil)
    glow_eyes(a, 400, 410, 34)
    va = save_perfil(a, "perfil_ojos")
    # B) extraterrestre gris con ojos encendidos
    b = dark_sky(W, W, 5)
    g = Image.new("RGBA", (W, W), (0, 0, 0, 0)); ImageDraw.Draw(g).ellipse([120, 140, 680, 700], fill=(90, 255, 140, 70))
    b.alpha_composite(g.filter(ImageFilter.GaussianBlur(60)))
    head = alien_head(520)
    b.alpha_composite(head, (int(W / 2 - head.width / 2), 120))
    vb = save_perfil(b, "perfil_gris")
    # C) fantasma con cara de susto frente a la luna (más oscuro que el 1.º)
    c = dark_sky(W, W, 7)
    moon(c, 400, 330, 260)
    hill(c, W, W, 780, 400, 60, (14, 8, 24, 255))
    house(c, 600, 720, 150)
    fog(c, 700, 140, 70)
    gh = ghost(400, "susto")
    c.alpha_composite(gh, (int(330 - gh.width / 2), int(430 - gh.height / 2)))
    d = ImageDraw.Draw(c); bat(d, 650, 160, 48); bat(d, 710, 250, 34); bat(d, 120, 200, 30)
    vc = save_perfil(c, "perfil_fantasma")
    s = Image.new("RGB", (3 * 420, 460), (255, 255, 255))
    for i, v in enumerate((va, vb, vc)):
        s.paste(v.resize((400, 400)).convert("RGB"), (10 + i * 420, 30))
    s.save(os.path.join(OUT, "_vista_perfiles_nuevos.png"))


def boton(im, cx, cy, text, px):
    f = BLACKF(px); tw = f.getlength(text)
    d = ImageDraw.Draw(im)
    x0, x1 = cx - tw / 2 - px * 1.6, cx + tw / 2 + px * .8
    d.rounded_rectangle([x0, cy - px * .9, x1, cy + px * .9], px * .9, fill=RED, outline=(255, 255, 255, 255), width=max(3, px // 10))
    d.text((x0 + px * 1.6, cy - px * .62), text, font=f, fill=(255, 255, 255, 255))
    bx, by = x0 + px * .9, cy - px * .1                                                 # campanita
    d.pieslice([bx - px * .4, by - px * .45, bx + px * .4, by + px * .45], 180, 360, fill=(255, 255, 255, 255))
    d.rectangle([bx - px * .4, by, bx + px * .4, by + px * .22], fill=(255, 255, 255, 255))
    d.ellipse([bx - px * .12, by + px * .22, bx + px * .12, by + px * .46], fill=(255, 255, 255, 255))
    return x1 - x0


def miedo_text(im, cx, cy, px):
    f = SPOOK(px); t = "¿O TE DA MIEDO?"; tw = f.getlength(t)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).text((cx - tw / 2, cy), t, font=f, fill=(255, 40, 40, 220))
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(px * .14)))
    ImageDraw.Draw(im).text((cx - tw / 2, cy), t, font=f, fill=(255, 70, 70, 255), stroke_width=max(3, px // 14), stroke_fill=INK)


def escena(W, H, seed):
    im = dark_sky(W, H, seed)
    moon(im, int(W * .85), int(H * .36), int(H * .13))
    hill(im, W, H, H * .86, W * .3, H * .14, (24, 14, 40, 255))
    house(im, W * .3, H * .8, H * .21)
    tree(im, W * .3 - H * .21, H * .81, H * .17)
    fog(im, H * .78, H * .2, 70, seed)
    hill(im, W, H, H * .97, W * .85, H * .07, (10, 5, 18, 255))
    eyes(im, [(W * .06, H * .9), (W * .93, H * .92), (W * .47, H * .95)], max(5, H * .009))
    d = ImageDraw.Draw(im); r = random.Random(seed)
    for k in range(6):
        bat(d, W * .85 + r.uniform(-H * .2, H * .2), H * .36 + r.uniform(-H * .14, H * .1), H * .13 * r.uniform(.16, .26))
    return im


def portada_youtube():
    W, H = 2560, 1440
    im = escena(W, H, 11)
    gh = ghost(260, "susto"); im.alpha_composite(gh, (int(W * .14 - gh.width / 2), int(H * .48 - gh.height / 2)))
    al = alien_head(240); im.alpha_composite(al, (int(W * .9 - al.width / 2), int(H * .63 - al.height / 2)))
    # zona segura de YouTube: 1546 x 423 en el centro (507–2053, 508–931)
    title(im, "LEYENDAS DE MEDIANOCHE", W / 2, 575, 104)
    boton(im, W / 2, 712, "SUSCRÍBETE", 58)
    miedo_text(im, W / 2, 772, 118)
    im.convert("RGB").save(os.path.join(OUT, "portada_youtube_miedo.jpg"), quality=92)
    gd = im.copy(); ImageDraw.Draw(gd).rectangle([507, 508, 2053, 931], outline=(255, 0, 0, 255), width=6)
    gd.convert("RGB").resize((1280, 720)).save(os.path.join(OUT, "_guia_portada_youtube_miedo.jpg"), quality=85)
    # cómo se ve en el celular (solo la zona segura)
    im.crop((507, 508, 2053, 931)).convert("RGB").save(os.path.join(OUT, "_vista_celular_portada_miedo.jpg"), quality=88)


def portada_facebook():
    W, H = 1640, 624
    im = escena(W, H, 12)
    gh = ghost(150, "susto"); im.alpha_composite(gh, (int(W * .1 - gh.width / 2), int(H * .45 - gh.height / 2)))
    title(im, "LEYENDAS DE MEDIANOCHE", W * .55, 170, 84)
    boton(im, W * .55, 330, "SUSCRÍBETE", 42)
    miedo_text(im, W * .55, 385, 66)
    im.convert("RGB").save(os.path.join(OUT, "portada_facebook_miedo.jpg"), quality=92)


if __name__ == "__main__":
    perfiles(); portada_youtube(); portada_facebook()
    print("listo")


# ---------- v3: portada exacta para la zona segura real de YouTube (1235 x 338 en el centro de 2560 x 1440)
SAFE = (662, 551, 1898, 889)


def _bb(font, t):
    l, tp, r, b = font.getbbox(t)
    return l, tp, r - l, b - tp


def _glow_text(im, x, y, t, font, fill, glow, stroke):
    l, tp, w, h = _bb(font, t)
    g = Image.new("RGBA", im.size, (0, 0, 0, 0))
    ImageDraw.Draw(g).text((x - l, y - tp), t, font=font, fill=glow)
    im.alpha_composite(g.filter(ImageFilter.GaussianBlur(font.size * .12)))
    ImageDraw.Draw(im).text((x - l, y - tp), t, font=font, fill=fill, stroke_width=stroke, stroke_fill=INK)


def portada_youtube_exacta():
    W, H = 2560, 1440
    im = escena(W, H, 11)
    gh = ghost(300, "susto"); im.alpha_composite(gh, (int(W * .16 - gh.width / 2), int(H * .5 - gh.height / 2)))
    al = alien_head(260); im.alpha_composite(al, (int(W * .88 - al.width / 2), int(H * .64 - al.height / 2)))
    x0, y0, x1, y1 = SAFE; pad = 22
    bw, bh = x1 - x0 - 2 * pad, y1 - y0 - 2 * pad
    # fila 1: título; fila 2: botón SUSCRÍBETE + "¿O TE DA MIEDO?"
    t1 = "LEYENDAS DE MEDIANOCHE"
    f1 = SPOOK(200)
    while _bb(f1, t1)[2] > bw:
        f1 = SPOOK(f1.size - 2)
    h1 = _bb(f1, t1)[3]
    gap = 34
    h2 = bh - h1 - gap
    fm = SPOOK(200); tm = "¿O TE DA MIEDO?"
    fb = BLACKF(100); tb = "SUSCRÍBETE"
    def row_w(fb, fm):
        bwid = _bb(fb, tb)[2] + fb.size * 2.6
        return bwid + 30 + _bb(fm, tm)[2]
    while _bb(fm, tm)[3] > h2 or fb.size * 1.8 > h2 or row_w(fb, fm) > bw:
        fm = SPOOK(fm.size - 2); fb = BLACKF(max(20, int(fm.size * .52)))
    _glow_text(im, (W - _bb(f1, t1)[2]) / 2, y0 + pad, t1, f1, GREEN, (120, 255, 110, 200), max(4, f1.size // 14))
    rw = row_w(fb, fm); rx = (W - rw) / 2; cy = y0 + pad + h1 + gap + h2 / 2
    btn_w = boton(im, rx + (_bb(fb, tb)[2] + fb.size * 2.4) / 2 + fb.size * .4, cy, tb, fb.size)
    mx = rx + btn_w + 30
    _glow_text(im, mx, cy - _bb(fm, tm)[3] / 2, tm, fm, (255, 70, 70, 255), (255, 40, 40, 220), max(3, fm.size // 14))
    im.convert("RGB").save(os.path.join(OUT, "portada_youtube_exacta.jpg"), quality=93)
    gd = im.copy(); d = ImageDraw.Draw(gd)
    d.rectangle(SAFE, outline=(255, 0, 0, 255), width=5)
    gd.convert("RGB").resize((1280, 720)).save(os.path.join(OUT, "_guia_portada_exacta.jpg"), quality=85)
    im.crop(SAFE).convert("RGB").save(os.path.join(OUT, "_vista_celular_exacta.jpg"), quality=90)
    return f1.size, fm.size, fb.size


if __name__ == "__main__":
    print(portada_youtube_exacta())
