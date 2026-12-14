"""Material de publicación de Fe Animada por video: video con portada (TikTok/Facebook), historia y carrusel de datos curiosos.
Uso: PY make_publi.py [nombre ...]  -> salida/<nombre>_portada.mp4, historia_<nombre>.jpg, <nombre>_dato<k>_{fb,tt}.jpg"""
import os, sys, subprocess
from PIL import Image, ImageDraw, ImageFont, ImageFilter
HERE = os.path.dirname(os.path.abspath(__file__)); BIB = os.path.dirname(HERE)
OUT = os.path.join(HERE, "salida"); os.makedirs(OUT, exist_ok=True)
FONT = os.path.join(BIB, "..", "ESPANOL", "centavo-short", "fonts", "ArchivoBlack-Regular.ttf")
F = lambda px: ImageFont.truetype(FONT, int(px))
FOOT = "MIRA EL VIDEO COMPLETO · FE ANIMADA"   # regla del 13 dic 2026: datos y video salen a la misma hora
RED, YEL, INK = (230, 35, 40), (255, 210, 40), (25, 15, 45)
V = {  # nombre: (carpeta, video, [(imagen, línea normal, palabra roja, línea final)...])
 "manto": ("manto-anim", "La_mujer_que_toco_el_manto.mp4", [
    ("12.png", "Estuvo enferma", "12 AÑOS", "y gastó todo lo que tenía en médicos"),
    ("7.png", "La ley la declaraba", "IMPURA", "nadie podía tocarla ni abrazarla"),
    ("19.png", "Solo tocó el borde", "DEL MANTO", "y Jesús se detuvo en medio de la multitud")]),
 "jairo": ("jairo-anim", "La_hija_de_Jairo.mp4", [
    ("29.png", "La niña tenía", "12 AÑOS", "los mismos que la mujer del manto llevaba enferma"),
    ("14.png", "Hasta el más pobre pagaba", "PLAÑIDERAS", "y flautistas para llorar a sus muertos"),
    ("22.png", "Talita cumi significa", "NIÑA, LEVÁNTATE", "en arameo, el idioma de Jesús")]),
 "panes": ("panes-anim", "Los_panes_y_los_peces.mp4", [
    ("15.png", "Es el único milagro que está en", "LOS 4 EVANGELIOS", "además de la resurrección"),
    ("12.png", "200 denarios eran", "MEDIO AÑO", "de sueldo… y no alcanzaba para todos"),
    ("29.png", "Sobraron", "12 CANASTAS", "justo una por cada discípulo")]),
 "agua": ("agua-anim", "Jesus_camina_sobre_el_agua.mp4", [
    ("19.png", "Solo 2 personas en la Biblia", "CAMINARON", "sobre el agua: Jesús… y Pedro"),
    ("7.png", "El mar de Galilea está", "200 M BAJO", "el nivel del mar: por eso sus tormentas son tan bruscas"),
    ("22.png", "Pedro se hundió", "POR UNA RAZÓN", "¿sabes cuál? Te lo contamos en el video")]),
 "zaqueo": ("zaqueo-anim", "Zaqueo.mp4", [
    ("3.png", "Su nombre significa", "PURO", "pero todo el pueblo lo llamaba ladrón"),
    ("16.png", "Para ver a Jesús se subió a un", "SICÓMORO", "un árbol de ramas bajas y fuertes"),
    ("27.png", "Prometió devolver", "4 VECES MÁS", "y la ley solo pedía una quinta parte extra")]),
 "anunciacion": ("anunciacion-anim", "La_Anunciacion.mp4", [
    ("4.png", "Nazaret era tan pequeño que decían", "¿DE NAZARET?", "¿puede salir algo bueno de ahí?"),
    ("25.png", "Zacarías dudó del ángel y se quedó", "MUDO", "hasta que nació su hijo, Juan el Bautista"),
    ("36.png", "El nombre Jesús significa", "DIOS SALVA", "y fue el ángel quien se lo dio")]),
 "jose": ("jose-anim", "Jose_y_el_viaje_a_Belen.mp4", [
    ("11.png", "José decidió dejarla", "EN SECRETO", "para no exponerla a la vergüenza"),
    ("26.png", "700 años antes, Miqueas anunció", "BELÉN", "como el lugar donde nacería el Salvador"),
    ("24.png", "De Nazaret a Belén había unos", "150 KM", "de caminos de tierra y colinas")]),
 "nacimiento": ("nacimiento-anim", "La_noche_que_nacio_Jesus.mp4", [
    ("10.png", "Belén significa", "CASA DEL PAN", "y ahí nació el que dijo «yo soy el pan de vida»"),
    ("9.png", "Un pesebre no era una cuna: era el", "COMEDERO", "donde comían los animales"),
    ("30.png", "La Biblia nunca menciona al", "BUEY NI LA MULA", "en el relato del nacimiento de Jesús")]),
 "bartimeo": ("bartimeo-anim", "Bartimeo.mp4", [
    ("10.png", "Bartimeo no era su nombre: significa", "HIJO DE TIMEO", "nadie lo conocía por su propio nombre"),
    ("22.png", "Tiró su manto, lo único que tenía,", "ANTES DE VER", "confió antes de recibir el milagro"),
    ("27.png", "Pasó en Jericó, la ciudad de", "ZAQUEO", "Lucas cuenta las dos historias seguidas"),]),
 "lazaro": ("lazaro-anim", "Lazaro.mp4", [
    ("17.png", "«Jesús lloró» es uno de los", "VERSÍCULOS MÁS CORTOS", "de toda la Biblia: solo dos palabras"),
    ("25.png", "Lázaro llevaba", "4 DÍAS", "en la tumba cuando Jesús llegó"),
    ("31.png", "Después del milagro, los sacerdotes querían", "MATAR A LÁZARO", "porque por él muchos creían (Juan 12:10)"),]),
 "magos": ("magos-anim", "Magos.mp4", [
    ("21.png", "Los magos no fueron al", "ESTABLO", "la Biblia dice que entraron a una casa"),
    ("27.png", "La mirra se usaba para", "LOS MUERTOS", "desde bebé ya se anunciaba su sacrificio"),
    ("33.png", "Melchor, Gaspar y Baltasar", "NO ESTÁN EN LA BIBLIA", "esos nombres llegaron siglos después"),]),
 "tormenta": ("tormenta-anim", "Tormenta.mp4", [
    ("10.png", "Jesús dormía sobre", "UNA ALMOHADA", "detalle que solo cuenta Marcos (4:38)"),
    ("28.png", "Esa noche había", "OTRAS BARCAS", "en el mar con ellos (Marcos 4:36)"),
    ("17.png", "Los que tenían pánico eran", "PESCADORES", "conocían ese mar de memoria"),]),
 "prodigo": ("prodigo-anim", "Prodigo.mp4", [
    ("3.png", "Pedir la herencia en vida era como", "DESEARLE LA MUERTE", "a su padre, en esa cultura"),
    ("12.png", "Para un judío, cuidar", "CERDOS", "era lo más bajo que podía caer"),
    ("22.png", "Un anciano respetable", "NUNCA CORRÍA", "pero este padre corrió hacia su hijo"),]),
 "samaritana": ("samaritana-anim", "Samaritana.mp4", [
    ("9.png", "El pozo de Jacob", "TODAVÍA EXISTE", "y tiene unos 40 metros de profundidad"),
    ("27.png", "Dejó su cántaro", "EN EL POZO", "y corrió a contarle a todo su pueblo"),
    ("31.png", "Es una de las charlas más largas", "DE JESÚS", "con una sola persona en los Evangelios"),]),
 "leprosos": ("leprosos-anim", "Leprosos.mp4", [
    ("8.png", "Los leprosos debían gritar", "«¡IMPURO!»", "para que nadie se les acercara"),
    ("17.png", "Fueron sanados", "EN EL CAMINO", "mientras obedecían (Lucas 17:14)"),
    ("27.png", "El único que volvió era", "SAMARITANO", "un extranjero despreciado"),]),
}
def wrap(d, t, f, maxw):
    out, line = [], ""
    for w in t.split():
        s = (line + " " + w).strip()
        if d.textlength(s, font=f) <= maxw: line = s
        else: out.append(line); line = w
    return out + [line]


def cover(img, W, H, yf=0.45):
    s = max(W / img.width, H / img.height); im = img.resize((int(img.width * s) + 1, int(img.height * s) + 1))
    x, y = (im.width - W) // 2, int((im.height - H) * yf)
    return im.crop((x, y, x + W, y + H))


def dato(src, l1, red, l3, k, n, W, H, tag):
    base = cover(Image.open(src).convert("RGB"), W, H).convert("RGBA")
    g = Image.new("L", (1, H)); [g.putpixel((0, y), int(235 * max(0, 1 - y / (H * 0.55)) ** 1.3)) for y in range(H)]
    dark = Image.new("RGBA", (W, H), (10, 6, 25, 255)); dark.putalpha(g.resize((W, H)))
    base.alpha_composite(dark)
    g2 = Image.new("L", (1, H)); [g2.putpixel((0, y), int(200 * max(0, (y - H * 0.8) / (H * 0.2)))) for y in range(H)]
    dk2 = Image.new("RGBA", (W, H), (10, 6, 25, 255)); dk2.putalpha(g2.resize((W, H))); base.alpha_composite(dk2)
    d = ImageDraw.Draw(base); y = H * 0.06
    ft = F(W * 0.052); tw = d.textlength(tag, font=ft)
    d.rounded_rectangle((W / 2 - tw / 2 - 34, y, W / 2 + tw / 2 + 34, y + ft.size * 1.6), 30, fill=YEL)
    d.text((W / 2, y + ft.size * 0.8), tag, font=ft, fill=INK, anchor="mm"); y += ft.size * 2.3
    for t, f, c in ((l1, F(W * 0.06), "white"), (red, F(W * 0.115), RED), (l3, F(W * 0.05), (255, 240, 220))):
        for ln in wrap(d, t, f, W * 0.86):
            d.text((W / 2, y), ln, font=f, fill=c, anchor="ma", stroke_width=max(3, f.size // 14), stroke_fill=INK); y += f.size * 1.18
        y += f.size * 0.25
    fb = F(W * 0.036); txt = FOOT
    d.text((W / 2, H - fb.size * 2.2), txt, font=fb, fill=YEL, anchor="mm", stroke_width=4, stroke_fill=INK)
    d.text((W / 2, H - fb.size * 0.95), f"{k}/3", font=F(W * 0.03), fill="white", anchor="mm")
    base.convert("RGB").save(os.path.join(OUT, f"{n}_dato{k}_{'fb' if H < 1600 else 'tt'}.jpg"), quality=90)


def historia(mini, n):
    base = Image.open(mini).convert("RGB").resize((1080, 1920))
    bg = base.filter(ImageFilter.GaussianBlur(28)).point(lambda v: int(v * 0.45))
    w, h = 760, 1351; th = base.resize((w, h)); x, y = 160, 300
    mask = Image.new("L", (w, h), 0); ImageDraw.Draw(mask).rounded_rectangle((0, 0, w, h), 40, fill=255)
    ImageDraw.Draw(bg).rounded_rectangle((x - 10, y - 10, x + w + 10, y + h + 10), 48, fill="white"); bg.paste(th, (x, y), mask)
    d = ImageDraw.Draw(bg); f = F(84); tw = d.textlength("NUEVO VIDEO", font=f)
    d.rounded_rectangle((540 - tw / 2 - 50, 120, 540 + tw / 2 + 50, 250), 65, fill=RED)
    d.text((540, 185), "NUEVO VIDEO", font=f, fill="white", anchor="mm")
    d.polygon([(540, 1690), (500, 1735), (580, 1735)], fill=YEL)
    d.text((540, 1785), "YA ESTÁ EN MI PERFIL", font=F(62), fill=YEL, anchor="mm", stroke_width=4, stroke_fill="black")
    d.text((540, 1860), "Fe Animada", font=F(44), fill="white", anchor="mm", stroke_width=4, stroke_fill="black")
    bg.save(os.path.join(OUT, f"historia_{n}.jpg"), quality=90)


if __name__ == "__main__":
  for n in (sys.argv[1:] or V):
      carp, vid, datos = V[n]; D = os.path.join(BIB, carp)
      mini = os.path.join(D, "out", "mini_vertical.jpg")
      for k, (img, a, b, c) in enumerate(datos, 1):
          for W, H in ((1080, 1350), (1080, 1920)):
              dato(os.path.join(D, "img", img), a, b, c, k, n, W, H, "¿SABÍAS QUE…?")
      historia(mini, n)
      out = os.path.join(OUT, f"{n}_portada.mp4")
      if not os.path.exists(out):
          subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", "0.2", "-i", mini, "-i", os.path.join(D, vid),
              "-filter_complex", "[0:v]scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]setsar=1,format=yuv420p,fps=30[b];[a][b]concat=n=2:v=1:a=0[v];[1:a]adelay=200:all=1[au]",
              "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-preset", "medium", "-crf", "23", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
      print("ok", n)
