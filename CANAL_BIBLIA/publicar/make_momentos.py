"""Momentos clave de ~60 s (recortes gratis de los videos ya hechos) para los días intermedios.
Salida: salida/momento_<n>.mp4 (texto gancho arriba los primeros 4 s y cierre "video completo en mi perfil")."""
import os, json, subprocess
from PIL import Image, ImageDraw
from make_publi import F, wrap, RED, YEL, INK, BIB, OUT
import sys, tempfile; TMP = tempfile.gettempdir()
M = {  # nombre: (video, words, frase inicial, frase final, gancho)
 "manto": ("manto-anim/La_mujer_que_toco_el_manto.mp4", "../HIPERREAL/manto/voice/words_scribe.json", 55.0, "paz.",
           "El segundo exacto en que Jesús sintió que lo tocaron"),
 "jairo": ("jairo-anim/La_hija_de_Jairo.mp4", "jairo-anim/voice/words_scribe.json", 85.5, "es.",
           "«Talita cumi»: la frase que levantó a una niña"),
 "panes": ("panes-anim/Los_panes_y_los_peces.mp4", "panes-anim/voice/words_scribe.json", 69.3, "tienes.",
           "Sobraron 12 canastas: el detalle que casi nadie nota"),
 "agua": ("agua-anim/Jesus_camina_sobre_el_agua.mp4", "agua-anim/voice/words_scribe.json", 47.9, "Jesús.",
          "El momento en que Pedro empezó a hundirse"),
 "zaqueo": ("zaqueo-anim/Zaqueo.mp4", "zaqueo-anim/voice/words_scribe.json", 62.8, "perdido.",
            "Jesús se detuvo bajo el árbol… y lo llamó por su nombre"),
 "anunciacion": ("anunciacion-anim/La_Anunciacion.mp4", "anunciacion-anim/voice/words_scribe.json", 72.0, "dicho.",
                 "La respuesta de María que cambió la historia"),
 "jose": ("jose-anim/Jose_y_el_viaje_a_Belen.mp4", "jose-anim/voice/words_scribe.json", 28.0, "esposa.",
          "La noche que José casi deja a María"),
 "nacimiento": ("nacimiento-anim/La_noche_que_nacio_Jesus.mp4", "nacimiento-anim/voice/words_scribe.json", 58.3, "dicho.",
                "Lo que el ángel les dijo a los pastores"),
 "bartimeo": ("bartimeo-anim/Bartimeo.mp4", "bartimeo-anim/voice/words_scribe.json", 57.6, "camino.",
              "Le gritaron que se callara… y gritó más fuerte"),
 "lazaro": ("lazaro-anim/Lazaro.mp4", "lazaro-anim/voice/words_scribe.json", 66.8, "ir.",
            "«¡Lázaro, sal fuera!»: el momento exacto"),
 "magos": ("magos-anim/Magos.mp4", "magos-anim/voice/words_scribe.json", 54.5, "camino.",
           "El plan secreto de Herodes contra el niño"),
 "tormenta": ("tormenta-anim/Tormenta.mp4", "tormenta-anim/voice/words_scribe.json", 52.4, "obedecen?",
              "«Calla, enmudece»: Jesús frente a la tormenta"),
 "prodigo": ("prodigo-anim/Prodigo.mp4", "prodigo-anim/voice/words_scribe.json", 58.3, "encontrado.",
             "El padre corrió… y no lo dejó terminar"),
 "samaritana": ("samaritana-anim/Samaritana.mp4", "samaritana-anim/voice/words_scribe.json", 44.2, "ella.",
                "Un desconocido sabía toda su historia"),
 "leprosos": ("leprosos-anim/Leprosos.mp4", "leprosos-anim/voice/words_scribe.json", 46.2, "salvado.",
              "Diez fueron sanados… solo uno volvió"),
}


def card(path, title, sub):
    im = Image.new("RGBA", (1080, 1920), (0, 0, 0, 0)); d = ImageDraw.Draw(im)
    f = F(40); tw = d.textlength(sub, font=f); y = 1180
    d.rounded_rectangle((540 - tw / 2 - 30, y, 540 + tw / 2 + 30, y + 70), 35, fill=RED)
    d.text((540, y + 35), sub, font=f, fill="white", anchor="mm"); y += 100
    f = F(66); lines = wrap(d, title, f, 940)
    h = len(lines) * 80 + 40
    d.rounded_rectangle((50, y, 1030, y + h), 30, fill=(10, 6, 25, 200))
    for i, ln in enumerate(lines):
        d.text((540, y + 20 + i * 80), ln, font=f, fill=YEL if i == len(lines) - 1 else "white", anchor="ma", stroke_width=4, stroke_fill=INK)
    im.save(path)


for n in (sys.argv[1:] or M):
    vid, wj, a, last, hook = M[n]
    w = [x for x in json.load(open(os.path.join(BIB, wj)))["words"] if x["type"] == "word"]
    b = next(x["end"] for x in w if x["start"] > a + 40 and x["text"].strip('"”»').endswith(last)) + 0.9
    D = b - a
    card(os.path.join(TMP, f"_hook_{n}.png"), hook, "MOMENTO CLAVE")
    card(os.path.join(TMP, f"_end_{n}.png"), "Video completo en mi perfil", "SUSCRÍBETE Y COMENTA")
    out = os.path.join(OUT, f"momento_{n}.mp4")
    fc = (f"[0:v]fade=t=out:st={D-0.4:.2f}:d=0.4[v0];"
          f"[1:v]format=rgba,fade=t=out:st=3.6:d=0.4:alpha=1[h];[v0][h]overlay=0:0:enable='lt(t,4)'[v1];"
          f"[2:v]format=rgba,fade=t=in:st={D-3.5:.2f}:d=0.3:alpha=1[e];[v1][e]overlay=0:0:enable='gte(t,{D-3.5:.2f})'[v];"
          f"[0:a]afade=t=in:d=0.15,afade=t=out:st={D-0.8:.2f}:d=0.8[au]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{a:.2f}", "-t", f"{D:.2f}", "-i", os.path.join(BIB, vid),
                    "-loop", "1", "-t", f"{D:.2f}", "-i", os.path.join(TMP, f"_hook_{n}.png"),
                    "-loop", "1", "-t", f"{D:.2f}", "-i", os.path.join(TMP, f"_end_{n}.png"),
                    "-filter_complex", fc, "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-preset", "medium", "-crf", "21",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", out], check=True)
    print(n, f"{a:.1f}-{b:.1f} = {D:.1f}s")
    por = os.path.join(OUT, f"momento_{n}_portada.mp4")  # miniatura (cuadro 1,5 s) como primer cuadro, para YouTube/TikTok/Facebook
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", "1.5", "-i", out, "-frames:v", "1", os.path.join(TMP, f"_f_{n}.png")], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-loop", "1", "-framerate", "30", "-t", "0.2", "-i", os.path.join(TMP, f"_f_{n}.png"), "-i", out,
        "-filter_complex", "[0:v]scale=1080:1920,setsar=1,format=yuv420p[a];[1:v]setsar=1,format=yuv420p,fps=30[b];[a][b]concat=n=2:v=1:a=0[v];[1:a]adelay=200:all=1[au]",
        "-map", "[v]", "-map", "[au]", "-c:v", "libx264", "-preset", "medium", "-crf", "21", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", por], check=True)
