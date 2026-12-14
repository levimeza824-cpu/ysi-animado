"""Momentos clave de 60 s a las 7 AM Lima (12:00Z), 1 por día desde el lun 14 dic 2026 (pedido del usuario).
Cada momento es del video que salió la noche anterior a las 7 PM.
Uso: python3 plan_momentos.py <commit> -> plan_momentos.json"""
import json, sys

C = sys.argv[1]
RAW = f"https://raw.githubusercontent.com/levimeza824-cpu/ysi-animado/{C}/CANAL_BIBLIA/publicar/salida"
# nombre, día (12:00Z), gancho, frase, cita, "comenta AMÉN si…", hashtag
M = [
 ("agua", "2026-12-14", "El momento en que Pedro empezó a hundirse 🌊", "No mires las olas: mira a Jesús. 🙏", "Mateo 14:22-33", "hoy decides mirar a Jesús y no a las olas", "#PedroSobreElAgua"),
 ("zaqueo", "2026-12-15", "Jesús se detuvo bajo el árbol… y lo llamó por su nombre 🌳", "Jesús sabe tu nombre. 🙏", "Lucas 19:1-10", "sabes que Jesús conoce tu nombre", "#Zaqueo"),
 ("anunciacion", "2026-12-16", "La respuesta de María que cambió la historia ✨", "Un \"sí\" a Dios puede cambiarlo todo. 🙏", "Lucas 1:26-38", "hoy también le dices \"sí\" a Dios", "#María"),
 ("jose", "2026-12-17", "La noche que José casi deja a María 😮", "Cuando no entiendas el plan de Dios, confía y obedece. 🙏", "Mateo 1:18-25", "confías en Dios aunque no entiendas su plan", "#SanJosé"),
 ("nacimiento", "2026-12-18", "Lo que el ángel les dijo a los pastores ✨", "Para Dios, tú siempre estás en la primera fila. 🙏", "Lucas 2:8-20", "sabes que para Dios eres importante", "#Navidad"),
 ("bartimeo", "2026-12-19", "Le gritaron que se callara… y gritó más fuerte 😮", "Jesús escucha la voz que nadie quiere oír. 🙏", "Marcos 10:46-52", "sigues clamando aunque te digan que no", "#Bartimeo"),
 ("lazaro", "2026-12-20", "«¡Lázaro, sal fuera!»: el momento exacto 😮", "Dios nunca llega tarde. 🙏", "Juan 11:1-44", "crees que Dios nunca llega tarde", "#Lázaro"),
 ("magos", "2026-12-21", "El plan secreto de Herodes contra el niño 😮", "Cuando encuentras a Jesús, no vuelves por el mismo camino. ✨", "Mateo 2:1-12", "tú también quieres encontrar a Jesús", "#ReyesMagos"),
 ("tormenta", "2026-12-22", "«Calla, enmudece»: Jesús frente a la tormenta 🌊", "Jesús va contigo en el mismo barco. 🙏", "Marcos 4:35-41", "sabes que Jesús va contigo en tu tormenta", "#Tormenta"),
 ("prodigo", "2026-12-23", "El padre corrió… y no lo dejó terminar 😭", "El Padre te espera con los brazos abiertos. 🙏", "Lucas 15:11-32", "sabes que siempre puedes volver a casa", "#HijoPródigo"),
 ("samaritana", "2026-12-24", "Un desconocido sabía toda su historia 😮", "Jesús conoce tu historia y aun así te espera. 🙏", "Juan 4:1-42", "sabes que Jesús te espera", "#Samaritana"),
 ("leprosos", "2026-12-25", "Diez fueron sanados… solo uno volvió 🙏", "Hoy, antes de pedir algo más, agradece lo que Dios ya te dio. 🙏", "Lucas 17:11-19", "hoy quieres darle gracias a Dios", "#DiezLeprosos"),
]

out = []
for n, day, hook, line, ref, amen, tag in M:
    t = f"{day}T12:00:00Z"
    por, plain = f"{RAW}/momento_{n}_portada.mp4", f"{RAW}/momento_{n}.mp4"
    clean = hook.rsplit(" ", 1)[0]
    out.append(dict(key=f"m7_{n}_youtube", post=dict(accountId="61878", platform="youtube", scheduledTime=t,
        title=f"{clean} #Shorts", privacyStatus="public", shouldNotifySubscribers=True, isMadeForKids=False,
        containsSyntheticMedia=True, mediaUrls=[por],
        text=f"{hook}\n{line}\n📖 {ref}\n🎬 La historia completa está en el canal.\n👉 Suscríbete y comenta \"AMÉN\" si {amen}.\n#Jesús #Biblia #Shorts {tag} #FeAnimada #Fe")))
    out.append(dict(key=f"m7_{n}_facebook", post=dict(accountId="70152", platform="facebook", pageId="1076409892232627",
        mediaType="reel", isAiGenerated=True, scheduledTime=t, mediaUrls=[por],
        text=f"{hook}\n{line}\n📖 {ref}\n🎬 La historia completa está en esta página.\n👉 Comenta \"AMÉN\" si {amen}.\n#Jesús #Biblia {tag} #FeAnimada #Fe")))
    out.append(dict(key=f"m7_{n}_tiktok", post=dict(accountId="74276", platform="tiktok", title=clean[:90],
        privacyLevel="PUBLIC_TO_EVERYONE", disabledComments=False, disabledDuet=False, disabledStitch=False,
        isBrandedContent=False, isYourBrand=False, isAiGenerated=True, videoCoverTimestamp=100, scheduledTime=t,
        mediaUrls=[por],
        text=f"{hook} {line} La historia completa está en mi perfil. Comenta \"AMÉN\" si {amen} 👇 #Jesús #Biblia {tag} #FeAnimada #fyp")))
    out.append(dict(key=f"m7_{n}_instagram", post=dict(accountId="93795", platform="instagram", mediaType="reel",
        shareToFeed=True, isAiGenerated=True, scheduledTime=t, mediaUrls=[plain],
        text=f"{hook}\n{line}\n📖 {ref}\n🎬 La historia completa está en mi perfil.\nComenta \"AMÉN\" si {amen}.\n#Jesús #Biblia {tag} #FeAnimada #Fe")))
json.dump(out, open("plan_momentos.json", "w"), ensure_ascii=False, indent=1)
print(len(out))
