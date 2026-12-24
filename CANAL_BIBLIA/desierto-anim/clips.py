# Arma clip_req.json: acción (start_image) y diálogo (imagen + voz real, para que la boca siga las palabras)
import json, os
from plan import S, MOV, MEND
J = json.load(open("img_jobs.json"))
AUD = {"S1":"04378cc0-aa41-466c-b457-ce6419167cbe","S2":"9414239f-8708-433c-a688-8d981ff03aa4","S3":"74749643-7f7e-418c-813d-bcd9307879fa","S4":"daa8bb9d-96f4-492c-9a27-5ecb685abeb1",
       "T1":"29316c80-51e0-48fe-ad07-464033ba6a1b","T2":"68358295-76f4-4687-9524-31ff9ac779ad","T3":"a0a0f1cd-cee3-4057-bcee-6bb6102dff7e"}
MORE = {4: "The old book slowly opens by itself, golden light pours out of its pages with floating dust, the lamp flickers, camera pushes in.",
        15: "The big lion walks calmly past Jesus and lies down near him, Jesus looks at it with peace, the ibex turns its head, wind moves the branches, camera glides sideways.",
        30: "The black cloak breaks apart into violet smoke and is blown away completely by the wind, the crown falls and bounces on the rocks, sunrise light fills the scene."}
FIVE = {1, 10, 12, 24, 26, 28, 41}
TALK = {"S1": (4, "Jesus, gentle and calm, smiling softly", "Hazlo, Juan. Así debe ser."),
 "S2": (5, "Jesus, exhausted but firm, sitting against the rock", "No solo de pan vive el hombre, sino de lo que Dios dice."),
 "S3": (5, "Jesus, serene and firm, on the temple tower", "También está escrito: no pongas a prueba a Dios."),
 "S4": (4, "Jesus, with powerful authority, arm raised pointing away", "¡Vete de aquí! Solo a Dios se adora."),
 "T1": (7, "The hooded Tempter, falsely kind, offering the stone in his palm", "Tienes hambre. Si de verdad eres el Hijo de Dios, convierte estas piedras en pan."),
 "T2": (5, "The hooded Tempter, daring, pointing down to the void", "Salta. Está escrito que los ángeles te van a sostener."),
 "T3": (6, "The hooded Tempter, seductive, offering the golden crown", "Todo esto es tuyo. Sin dolor. Sin cruz. Solo arrodíllate ante mí.")}
A, D = [], []
base = {"model": "seedance_2_0_mini", "resolution": "720p", "aspect_ratio": "9:16"}
for s in S:
    i, k = s[0], s[5]
    if k in TALK:
        d, who, txt = TALK[k]
        face = ("The upper half of the face stays in deep shadow under the hood, but the pale lips and chin stay lit and clearly visible. " if k[0] == "T" else "")
        D.append({"index": i, "params": {**base, "duration": d, "generate_audio": True, "prompt":
          f"2.5D animated film shot. Keep exactly the same drawn character, clothes, art style and place as the reference image. Medium close-up, face and mouth large and clearly visible. {who}, speaks to someone just beside the camera. "
          f"He says in Spanish exactly the voice line of the reference audio: \"{txt}\" Precise lip sync: his mouth starts moving at the very first instant, opens and closes with every word at the same rhythm as the reference audio, and closes when the voice stops. "
          f"{face}Nobody else speaks. Slow camera push-in with strong depth parallax, wind in the clothes. One continuous shot, no cuts, no text, no music.",
          "medias": [{"role": "image_references", "value": J[str(i)]}, {"role": "audio_references", "value": AUD[k]}]}})
    elif k == "clip" or i in MORE:
        A.append({"index": i, "params": {**base, "duration": 5 if i in FIVE else 4, "generate_audio": False, "prompt": MOV + MORE.get(i, s[3]) + " Nobody speaks, mouths closed." + MEND,
          "medias": [{"role": "start_image", "value": J[str(i)]}]}})
json.dump({"d": D, "a1": A[:12], "a2": A[12:]}, open("clip_req.json", "w"), ensure_ascii=False, indent=0)
print(len(D), len(A), "créditos", sum(x["params"]["duration"] for x in D + A))
