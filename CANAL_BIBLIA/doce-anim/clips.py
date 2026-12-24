# Arma clip_req.json: acción (start_image) y diálogo (imagen + voz real, para que la boca siga las palabras)
import json
from plan import S, MOV, MEND
J = json.load(open("img_jobs.json"))
AUD = {"S1": "86b7654a-4085-4f1c-947e-3441d764e112", "S2": "563e8e73-72cf-4c85-9508-996aebc329f6", "S3": "7c813464-3ee5-45a7-a779-c73de1f62c88", "S4": "cde865c7-79cb-4e4f-9c54-af44f21c4b20",
       "P1": "955f70bf-064e-4bde-9c8a-5ba65717a19f", "P2": "37ebafba-e294-4c4b-9212-d0c7ff5862ee", "M": "c39a87c8-0a10-48da-893b-1452b35925cd", "F": "62978bba-4de3-4354-8782-455e3a9446de", "JU": "126463f7-8298-495b-bbe2-81ffcbfe9db7"}
MORE = {39: "The two friends hug tightly, one pats the other's back and both smile with emotion, flower petals fall, warm sun rays move, camera slowly orbits."}
FIVE = {1, 4, 17, 32, 37, 41}
TALK = {"S1": (4, "Jesus, calm and confident, pointing to the deep water", "Vuelve a lo hondo, y echa las redes."),
 "P1": (6, "Peter, exhausted, sighing, then resigned and trusting", "Maestro, no hay nada. Pero si tú lo dices, lo haré."),
 "P2": (4, "Peter, crying, ashamed, hand on his chest", "Aléjate de mí, Señor. Soy un hombre malo."),
 "S2": (5, "Jesus, tender and smiling", "No tengas miedo. Desde hoy, vas a pescar personas."),
 "S3": (4, "Jesus, warm and steady, hand extended", "Sígueme."),
 "M": (4, "Matthew, shocked and nervous, hand on his chest", "¿Yo? ¿Estás seguro?"),
 "F": (4, "The religious teacher, indignant, pointing inside, his lips visible between moustache and beard", "¿Por qué come con esa gente?"),
 "S4": (5, "Jesus, firm and kind, sitting at the table", "Los sanos no necesitan médico. Los enfermos sí."),
 "JU": (4, "Judas, falsely sweet, hand on his heart", "Maestro, yo nunca te voy a fallar.")}
A, D = [], []
base = {"model": "seedance_2_0_mini", "resolution": "720p", "aspect_ratio": "9:16"}
for s in S:
    i, k = s[0], s[5]
    if k in TALK:
        d, who, txt = TALK[k]
        D.append({"index": i, "params": {**base, "duration": d, "generate_audio": True, "prompt":
          f"2.5D animated film shot. Keep exactly the same drawn character, clothes, art style and place as the reference image. Medium close-up, face and mouth large and clearly visible. {who}, speaks to someone just beside the camera. "
          f"He says in Spanish exactly the voice line of the reference audio: \"{txt}\" Precise lip sync: his mouth starts moving at the very first instant, opens and closes with every word at the same rhythm as the reference audio, and closes when the voice stops. "
          f"Nobody else speaks. Slow camera push-in with strong depth parallax, wind in the clothes. One continuous shot, no cuts, no text, no music.",
          "medias": [{"role": "image_references", "value": J[str(i)]}, {"role": "audio_references", "value": AUD[k]}]}})
    elif isinstance(s[2], str) and (k == "clip" or i in MORE):
        A.append({"index": i, "params": {**base, "duration": 5 if i in FIVE else 4, "generate_audio": False, "prompt": MOV + MORE.get(i, s[3]) + " Nobody speaks, mouths closed." + MEND,
          "medias": [{"role": "start_image", "value": J[str(i)]}]}})
json.dump({"d": D, "a1": A[:9], "a2": A[9:]}, open("clip_req.json", "w"), ensure_ascii=False, indent=0)
print(len(D), len(A), "créditos", sum(x["params"]["duration"] for x in D+A))
