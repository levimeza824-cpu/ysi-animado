"""Piezas comunes de "La vida de Jesús" (estilo 2.5D): personajes, prompts, tiempos y pedidos de imágenes y clips."""
import json, os
REF = {"S": "6048388b-3148-482f-b4d3-9c5fa1f4eab7", "P": "37ba4f87-c462-457a-b491-2eee54c6fab3", "M": "d1c43107-458d-47e2-bf0a-951c405b3dd3",
       "F": "0b85463c-d051-495e-97c9-71e8d318c196", "U": "ff3bd5a0-16ae-45f7-89a3-91e3343c6949",
       "V": "064a285a-a714-4b3d-908a-be8d74863272", "C": "b9d56684-68ad-436b-b74c-71a1d20b5b19", "W": "4357751a-ffd9-4fb5-b775-25391f4211ad"}
WHO = {"S": "Keep exactly the same Jesus as in the reference sheet: same face, long wavy brown hair, short beard, white tunic, deep red mantle (the woman of the sheet is NOT in this scene). ",
       "P": "Keep exactly the same Peter as in his reference portrait: short curly grey-dark hair, thick beard, ochre brown tunic, rope belt, dark green cloth on the shoulder. ",
       "M": "Keep exactly the same Matthew as in his reference portrait: slim, short black hair, thin moustache and small goatee, teal cap, mustard and teal striped robe. ",
       "F": "Keep exactly the same religious teacher as in his reference portrait: long grey beard, cream head cloth with blue stripes and tassels, navy robe; dignified, not a caricature. ",
       "U": "Keep exactly the same Judas as in his reference portrait: auburn hair tied back, short beard, olive green tunic, grey cloak, small leather money bag on the belt; an ordinary man, not a villain. ",
       "V": "Keep exactly the same dove seller as in his reference portrait: chubby, black moustache and short beard, brown and orange striped turban, rust orange tunic, wide brown sash. ",
       "C": "Keep exactly the same high priest Caiaphas as in his reference portrait: tall and thin, short grey pointed beard, white turban with a golden band, white robe, deep blue vest with gold embroidery; dignified, not a caricature. ",
       "W": "Keep exactly the same elderly poor widow as in her reference portrait: small, kind wrinkled face, dark patched shawl, faded blue-grey dress. "}
NOJ = "Jesus is NOT in this scene. "
STYLE = "2.5D animated film frame, same clean cartoon drawing design as the reference images. "
END = (" World with true three-dimensional depth: strong separated layers, something blurred in the near foreground, subject in the middle ground, "
       "scenery receding far away. Volumetric light beams, floating dust, soft cast shadows, rim light, shallow depth of field, rich stone, wood and fabric textures. "
       "Vertical 9:16 cinematic composition, calm empty area in the top quarter, never pitch black. No text, no letters, single image, no panels, no blood, no wounds, no wine cups.")
MOV = "2.5D animated film with strong depth parallax. Keep the exact characters, faces and art style. "
MEND = " Smooth natural motion, one continuous shot, no cuts, no text."
def img_prompt(s): return STYLE + "".join(WHO[r] for r in s[4] if not (r == "S" and NOJ in s[2])) + ("(Use the reference sheet only for the art style.) " if NOJ in s[2] and s[4] == "S" else "") + s[2] + END
def imagenes(H, S, solo=None):
    R = [{"index": s[0], "params": {"model": "gpt_image_2_6", "aspect_ratio": "9:16", "quality": "high", "resolution": "1k", "use_case": "film_story", "prompt": img_prompt(s),
          "medias": [{"role": "image_references", "value": REF[r]} for r in s[4]]}} for s in S if isinstance(s[2], str) and (not solo or s[0] in solo)]
    out = {f"b{k//12+1}": R[k:k+12] for k in range(0, len(R), 12)}
    json.dump(out, open(H+"/img_req.json", "w"), ensure_ascii=False, indent=0); print(len(R), "imágenes", {k: [x["index"] for x in v] for k, v in out.items()})
def tiempos(H, S):
    ws = json.load(open(H+"/voice/words_scribe.json"))["words"]; lin = json.load(open(H+"/voice/lineas.json")); G = json.load(open(H+"/guion.json"))
    tot = lin[-1][2] + G["cola"]; k = 0; T = []; L = {l[0]: l for l in lin}
    for s in S:
        if s[5] in L: a = L[s[5]][1]; k = next(i for i, w in enumerate(ws) if w["start"] >= a)
        else:
            k0 = k
            while ws[k]["text"].rstrip(".,:?!") .lstrip("¡") != s[1].lstrip("¡"):
                k += 1
                if k == len(ws): raise SystemExit(f"plano {s[0]}: no encuentro {s[1]!r} desde {ws[k0]['text']}")
            a = ws[k]["start"] - .04
        T.append([s[0], round(max(0, a) if T else 0.0, 3)]); k += 1
    T.append(["end", round(tot, 2)]); json.dump(T, open(H+"/times.json", "w"))
    for (i, a), (_, b) in zip(T, T[1:]):
        s = next(s for s in S if s[0] == i); print(f"{i}:{s[1]}:{s[5]} {a} {b-a:.2f}", end=" | ")
    print("\nTOTAL", tot); return T
def clips(H, S, TALK, AUD):
    """acción (start_image) y diálogo (imagen + voz real). Duración según el plano: 4 s mínimo"""
    import math
    J = json.load(open(H+"/img_jobs.json")); T = json.load(open(H+"/times.json")); DUR = {i: b-a for (i, a), (_, b) in zip(T, T[1:])}; A, D = [], []
    LW = json.load(open(H+"/voice/linea_words.json")); G = {l[0]: l[2] for l in json.load(open(H+"/guion.json"))["lineas"]}
    base = {"model": "seedance_2_0_mini", "resolution": "720p", "aspect_ratio": "9:16"}
    for s in S:
        i, k = s[0], s[5]
        if k in TALK:
            d = max(4, math.ceil(LW[k][-1][2]+.7)); fem = TALK[k].startswith("*"); who = TALK[k].lstrip("*"); He, his = ("She", "her") if fem else ("He", "his")
            D.append({"index": i, "params": {**base, "duration": d, "generate_audio": True, "prompt":
              f"2.5D animated film shot. Keep exactly the same drawn character, clothes, art style and place as the reference image. Medium close-up, face and mouth large and clearly visible. {who}, speaks to someone just beside the camera. "
              f"{He} says in Spanish exactly the voice line of the reference audio: \"{G[k]}\" Precise lip sync: {his} mouth starts moving at the very first instant, opens and closes with every word at the same rhythm as the reference audio, and closes when the voice stops. "
              f"Nobody else speaks. Slow camera push-in with strong depth parallax, wind in the clothes. One continuous shot, no cuts, no text, no music.",
              "medias": [{"role": "image_references", "value": J[str(i)]}, {"role": "audio_references", "value": AUD[k]}]}})
        elif isinstance(s[2], str) and k == "clip":
            A.append({"index": i, "params": {**base, "duration": min(6, max(4, math.ceil(DUR[i]+.1))), "generate_audio": False, "prompt": MOV + s[3] + " Nobody speaks, mouths closed." + MEND,
              "medias": [{"role": "start_image", "value": J[str(i)]}]}})
    json.dump({"d": D, "a1": A[:11], "a2": A[11:]}, open(H+"/clip_req.json", "w"), ensure_ascii=False, indent=0)
    print("diálogos", [x["index"] for x in D], "acción", [x["index"] for x in A], "créditos", sum(x["params"]["duration"] for x in D+A), "largos sin cubrir", [i for i, d in DUR.items() if d > 6.1])
