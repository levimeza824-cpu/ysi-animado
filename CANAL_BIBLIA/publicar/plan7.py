"""Arma las 49 publicaciones de los 7 videos de Fe Animada (16-19 dic 2026).
Uso: python3 plan7.py <commit>  -> plan7.json (lista de {key, post})
Cada video: YouTube, Facebook reel, TikTok, Instagram reel + carrusel de 3 datos (FB, TT, IG) a la misma hora."""
import json, sys

C = sys.argv[1]
RAW = f"https://raw.githubusercontent.com/levimeza824-cpu/ysi-animado/{C}/CANAL_BIBLIA"

V = [
 dict(n="bartimeo", d="bartimeo-anim", mp4="Bartimeo.mp4", t="2026-12-16T12:00:00Z",
  title="Todos le gritaban que se callara… y él gritó más fuerte 😮", yt_sub="Bartimeo",
  hook="Todos le gritaban que se callara… y él gritó más fuerte 😮",
  body="Era ciego, pedía limosna en el camino de Jericó… y cuando Jesús pasó, nadie pudo callarlo. 🙏",
  yt_extra="Y al final, un detalle de esta historia que casi nadie nota.",
  ref="Marcos 10:46-52", amen="si hoy sigues clamando aunque todos te digan que no",
  tags=["#Jesús", "#Biblia", "#Bartimeo", "#FeAnimada", "#HistoriasBíblicas", "#Fe", "#Dios"],
  next="Jesús llegó tarde… y su amigo Lázaro llevaba cuatro días muerto",
  cq="¿Sabías esto de Bartimeo? 😮", ct="3 datos de Bartimeo que casi nadie sabe",
  datos=["\"Bartimeo\" no era un nombre propio: significa \"hijo de Timeo\".",
         "Tiró su manto, lo único que tenía, ANTES de recibir el milagro.",
         "Pasó en Jericó, la ciudad de Zaqueo: Lucas cuenta las dos historias seguidas."]),
 dict(n="lazaro", d="lazaro-anim", mp4="Lazaro.mp4", t="2026-12-17T00:00:00Z",
  title="Jesús llegó 4 días tarde… a propósito 😮", yt_sub="Lázaro",
  hook="Jesús llegó 4 días tarde… a propósito 😮",
  body="Cuando todos pensaban que ya era demasiado tarde, para Dios recién empezaba. 🙏",
  yt_extra="Y al final, lo que pasó DESPUÉS del milagro, que casi nadie conoce.",
  ref="Juan 11:1-44", amen="si crees que Dios nunca llega tarde",
  tags=["#Jesús", "#Biblia", "#Lázaro", "#FeAnimada", "#HistoriasBíblicas", "#Fe", "#Dios"],
  next="unos sabios siguieron una estrella… pero la Biblia no dice lo que casi todos creemos",
  cq="¿Sabías esto de Lázaro? 😮", ct="3 datos de Lázaro que casi nadie sabe",
  datos=["\"Jesús lloró\" es uno de los versículos más cortos de la Biblia: solo dos palabras.",
         "Lázaro llevaba 4 días en la tumba cuando Jesús llegó.",
         "Después del milagro, los sacerdotes querían matar a Lázaro, porque por él muchos creían (Juan 12:10)."]),
 dict(n="magos", d="magos-anim", mp4="Magos.mp4", t="2026-12-17T12:00:00Z",
  title="Casi todo lo que te contaron de los Reyes Magos… no está en la Biblia 😮", yt_sub="Los magos",
  hook="Casi todo lo que te contaron de los Reyes Magos… no está en la Biblia 😮",
  body="Viajaron cientos de kilómetros siguiendo una estrella… y un rey celoso quería usarlos para encontrar al niño. ✨",
  yt_extra="Al final te digo qué parte de la historia casi todos contamos mal.",
  ref="Mateo 2:1-12", amen="si tú también quieres encontrar a Jesús este año",
  tags=["#Jesús", "#Biblia", "#ReyesMagos", "#FeAnimada", "#Navidad", "#HistoriasBíblicas", "#Fe"],
  next="una tormenta casi hunde el barco… y Jesús estaba dormido",
  cq="¿Sabías esto de los magos? 😮", ct="3 datos de los Reyes Magos que casi nadie sabe",
  datos=["Los magos no fueron al establo: la Biblia dice que entraron a una casa (Mateo 2:11).",
         "La mirra se usaba para preparar a los muertos: desde bebé ya se anunciaba su sacrificio.",
         "Melchor, Gaspar y Baltasar no están en la Biblia: esos nombres aparecieron siglos después."]),
 dict(n="tormenta", d="tormenta-anim", mp4="Tormenta.mp4", t="2026-12-18T00:00:00Z",
  title="El barco se hundía… y Jesús estaba dormido 😮", yt_sub="La tormenta",
  hook="El barco se hundía… y Jesús estaba dormido 😮",
  body="Jesús no prometió un viaje sin tormentas. Prometió llegar al otro lado, y él iba en el mismo barco. 🙏",
  yt_extra="Y al final, un detalle de esa noche que está en la Biblia y casi nadie ha leído.",
  ref="Marcos 4:35-41", amen="si hoy estás en una tormenta y sabes que Jesús va contigo",
  tags=["#Jesús", "#Biblia", "#Tormenta", "#FeAnimada", "#HistoriasBíblicas", "#Fe", "#Dios"],
  next="un hijo pidió su herencia en vida… y lo perdió todo",
  cq="¿Sabías esto de la tormenta? 😮", ct="3 datos de la tormenta que casi nadie sabe",
  datos=["Jesús dormía sobre una almohada: es un detalle que solo cuenta Marcos (4:38).",
         "Esa noche había otras barcas en el mar con ellos (Marcos 4:36).",
         "Los que tenían pánico eran pescadores que conocían ese mar de memoria."]),
 dict(n="prodigo", d="prodigo-anim", mp4="Prodigo.mp4", t="2026-12-18T12:00:00Z",
  title="Le pidió la herencia a su padre en vida… y lo perdió todo 😮", yt_sub="El hijo pródigo",
  hook="Le pidió la herencia a su padre en vida… y lo perdió todo 😮",
  body="No importa qué tan lejos te hayas ido: el Padre te espera corriendo, con los brazos abiertos. 🙏",
  yt_extra="Y al final, el final que Jesús nunca contó.",
  ref="Lucas 15:11-32", amen="si sabes que siempre puedes volver a casa",
  tags=["#Jesús", "#Biblia", "#HijoPródigo", "#FeAnimada", "#HistoriasBíblicas", "#Fe", "#Dios"],
  next="una mujer iba al pozo a la hora en que nadie iba, para que nadie la viera",
  cq="¿Sabías esto del hijo pródigo? 😮", ct="3 datos del hijo pródigo que casi nadie sabe",
  datos=["Pedir la herencia en vida era como desearle la muerte al padre, en esa cultura.",
         "Para un judío, cuidar cerdos era lo más bajo que podía caer.",
         "Un anciano respetable nunca corría… pero este padre corrió hacia su hijo."]),
 dict(n="samaritana", d="samaritana-anim", mp4="Samaritana.mp4", t="2026-12-19T00:00:00Z",
  title="Iba al pozo cuando nadie iba… pero alguien la esperaba 😮", yt_sub="La samaritana",
  hook="Iba al pozo cuando nadie iba… pero alguien la esperaba 😮",
  body="Jesús conoce toda tu historia. Y aun así, se sienta a esperarte. 🙏",
  yt_extra="Y al final, lo que esta mujer tiene en la Biblia que ni los reyes tienen.",
  ref="Juan 4:1-42", amen="si sabes que Jesús te espera aunque conozca toda tu historia",
  tags=["#Jesús", "#Biblia", "#Samaritana", "#FeAnimada", "#HistoriasBíblicas", "#Fe", "#Dios"],
  next="diez hombres fueron sanados… pero solo uno volvió a dar las gracias",
  cq="¿Sabías esto de la samaritana? 😮", ct="3 datos de la samaritana que casi nadie sabe",
  datos=["El pozo de Jacob todavía existe y tiene unos 40 metros de profundidad.",
         "Dejó su cántaro en el pozo y corrió a contarle a todo su pueblo.",
         "Es una de las charlas más largas de Jesús con una sola persona en los Evangelios."]),
 dict(n="leprosos", d="leprosos-anim", mp4="Leprosos.mp4", t="2026-12-19T12:00:00Z",
  title="Diez fueron sanados… pero solo uno volvió 😮", yt_sub="Los diez leprosos",
  hook="Diez fueron sanados… pero solo uno volvió 😮",
  body="Pedirle a Dios es fácil. Volver a darle las gracias es lo que muchos olvidan. 🙏",
  yt_extra="Y al final, el secreto del que volvió.",
  ref="Lucas 17:11-19", amen="si hoy quieres darle gracias a Dios por lo que ya te dio",
  tags=["#Jesús", "#Biblia", "#DiezLeprosos", "#FeAnimada", "#HistoriasBíblicas", "#Fe", "#Dios"],
  next="los discípulos querían alejar a unos niños de Jesús… y él se enojó",
  cq="¿Sabías esto de los diez leprosos? 😮", ct="3 datos de los diez leprosos que casi nadie sabe",
  datos=["Los leprosos debían gritar «¡Impuro!» para que nadie se les acercara.",
         "Fueron sanados en el camino, mientras obedecían (Lucas 17:14).",
         "El único que volvió era samaritano, un extranjero despreciado."]),
]

out = []
for v in V:
    n, t = v["n"], v["t"]
    portada = f"{RAW}/publicar/salida/{n}_portada.mp4"
    plain = f"{RAW}/{v['d']}/{v['mp4']}"
    mini_yt = f"{RAW}/{v['d']}/out/mini_youtube.jpg"
    mini_ig = f"{RAW}/{v['d']}/out/mini_instagram.jpg"
    tg = v["tags"]
    out.append(dict(key=f"{n}_youtube", post=dict(accountId="61878", platform="youtube", scheduledTime=t,
        title=f"{v['title']} | {v['yt_sub']}"[:100], privacyStatus="public", shouldNotifySubscribers=True,
        isMadeForKids=False, containsSyntheticMedia=True, thumbnailUrl=mini_yt, mediaUrls=[portada],
        text=f"{v['hook']}\n{v['body']} {v['yt_extra']}\n📖 Basado en: {v['ref']}\n👉 Suscríbete y comenta \"AMÉN\" {v['amen']}.\n⏭️ Próximo video: {v['next']} ✨\n" + " ".join(tg))))
    out.append(dict(key=f"{n}_facebook", post=dict(accountId="70152", platform="facebook", pageId="1076409892232627",
        mediaType="reel", isAiGenerated=True, scheduledTime=t, mediaUrls=[portada],
        text=f"{v['hook']}\n{v['body']}\n📖 {v['ref']}\n👉 Síguenos y comenta \"AMÉN\" {v['amen']}.\n" + " ".join(tg[:6]))))
    out.append(dict(key=f"{n}_tiktok", post=dict(accountId="74276", platform="tiktok", title=v["title"][:90],
        privacyLevel="PUBLIC_TO_EVERYONE", disabledComments=False, disabledDuet=False, disabledStitch=False,
        isBrandedContent=False, isYourBrand=False, isAiGenerated=True, videoCoverTimestamp=100, scheduledTime=t,
        mediaUrls=[portada],
        text=f"{v['hook']} {v['body']} Comenta \"AMÉN\" {v['amen']} 👇 " + " ".join(tg[:5]) + " #fyp")))
    out.append(dict(key=f"{n}_instagram", post=dict(accountId="93795", platform="instagram", mediaType="reel",
        shareToFeed=True, isAiGenerated=True, coverImageUrl=mini_ig, scheduledTime=t, mediaUrls=[plain],
        text=f"{v['hook']}\n{v['body']}\n📖 {v['ref']}\nComenta \"AMÉN\" {v['amen']}.\n" + " ".join(tg[:5]))))
    nums = ["1️⃣", "2️⃣", "3️⃣"]
    lista = "\n".join(f"{nums[i]} {d}" for i, d in enumerate(v["datos"]))
    fb_imgs = [f"{RAW}/publicar/salida/{n}_dato{k}_fb.jpg" for k in (1, 2, 3)]
    tt_imgs = [f"{RAW}/publicar/salida/{n}_dato{k}_tt.jpg" for k in (1, 2, 3)]
    cierre = "👇 ¿Cuál no sabías: 1, 2 o 3? Comenta el número."
    out.append(dict(key=f"{n}_datos_facebook", post=dict(accountId="70152", platform="facebook",
        pageId="1076409892232627", scheduledTime=t, mediaUrls=fb_imgs,
        text=f"{v['cq']}\n{lista}\n🎬 El video completo ya está en esta página.\n{cierre}\n" + " ".join(tg[:5]))))
    out.append(dict(key=f"{n}_datos_tiktok", post=dict(accountId="74276", platform="tiktok", title=v["ct"][:90],
        privacyLevel="PUBLIC_TO_EVERYONE", disabledComments=False, disabledDuet=False, disabledStitch=False,
        isBrandedContent=False, isYourBrand=False, isAiGenerated=True, autoAddMusic=True, imageCoverIndex=0,
        scheduledTime=t, mediaUrls=tt_imgs,
        text=f"{v['cq']} " + " ".join(f"{nums[i]} {d}" for i, d in enumerate(v["datos"])) +
             f" 🎬 El video completo ya está en mi perfil. {cierre} " + " ".join(tg[:5]) + " #fyp")))
    out.append(dict(key=f"{n}_datos_instagram", post=dict(accountId="93795", platform="instagram", isAiGenerated=True,
        scheduledTime=t, mediaUrls=fb_imgs,
        text=f"{v['cq']}\n{lista}\n🎬 El video completo ya está en mi perfil.\n{cierre}\n" + " ".join(tg[:5]))))

json.dump(out, open("plan7.json", "w"), ensure_ascii=False, indent=1)
print(len(out), "publicaciones")
for o in out:
    if o["key"].endswith(("_datos_instagram",)):
        print("---", o["key"]); print(o["post"]["text"])
