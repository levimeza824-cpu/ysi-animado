# Planos de "40 días en el desierto" (La vida de Jesús, cap. 1), estilo 2.5D.
# (id, palabra donde empieza, imagen, movimiento, refs, tipo)  tipo: "clip", "foto" (sin clip) o la línea que habla (J, S1.., T1..)
REF = {"S": "6048388b-3148-482f-b4d3-9c5fa1f4eab7", "B": "f59df71c-f8e5-43dd-b7f6-90207089541b",
       "T": "d5345628-80c7-4f3f-bf55-266788e3021a", "N": "7b3260c3-ba65-4232-8654-364872dcbc1f",
       "G": "7568cb0d-872b-41f9-8bd8-c1bf8bc43048"}
WHO = {"S": "Keep exactly the same Jesus as in the reference sheet: same face, long wavy brown hair, short beard, white tunic, deep red mantle (the woman of the sheet is NOT in this scene). ",
       "B": "Keep exactly the same John the Baptist as in the reference image: long wild dark curly hair, full dark beard, brown camel-hair tunic, leather belt. ",
       "T": "Keep the same Tempter as in the reference image: tall human figure in a long black hooded cloak with dark violet lining and round bronze brooch, eyes always hidden in shadow; not a monster, no horns. ",
       "N": "Keep the same 12-year-old Jesus boy as in the reference image. ",
       "G": "Keep the disciples of the reference sheet. "}
NOJ = "Jesus is NOT in this scene. "
STYLE = ("2.5D animated film frame, same clean cartoon drawing design as the reference images. ")
END = (" World with true three-dimensional depth: strong separated layers, something blurred in the near foreground, subject in the middle ground, "
       "scenery receding far away. Volumetric light beams, floating dust, soft cast shadows, rim light, shallow depth of field, rich stone and fabric textures. "
       "Vertical 9:16 cinematic composition, calm empty area in the top quarter, never pitch black. No text, no letters, single image, no panels, no blood.")
MOV = "2.5D animated film with strong depth parallax. Keep the exact characters, faces and art style. "
MEND = " Smooth natural motion, one continuous shot, no cuts, no text."
S = [
 (1, "¿Qué", "Dramatic close shot: the exhausted hungry Jesus with dusty face and dry lips sits in the desert, staring at a warm steaming loaf of bread that a pale hand in a black sleeve holds out to him from the edge of the frame in the near foreground.",
  "The pale hand slowly offers the steaming bread closer, Jesus lifts his tired eyes to it and breathes hard, wind moves his hair, camera pushes in.", "S", "clip"),
 (2, "Jesús", "Close-up of tired Jesus in the desert, closing his eyes and turning his face away firmly, one open hand raised in refusal, sunset light.",
  "Jesus closes his eyes, shakes his head slowly and pushes the offer away with his open hand, camera slowly orbits.", "S", "clip"),
 (3, "Le", "The Tempter standing in a dark violet desert night with three floating glowing visions around his open hands: a loaf of bread, a tall stone temple tower, and a golden city with a crown; the golden one is the biggest and brightest. " + NOJ,
  "The three glowing visions rise and orbit around his hands, the golden one grows brighter and lights the smoke, camera pushes toward it.", "T", "clip"),
 (4, "Y", "An old closed leather-bound holy book resting on a simple wooden table of a humble modern family home at night, golden light escaping from between its pages, a lamp and a cup blurred in the near foreground. " + NOJ,
  "The book slowly opens by itself and golden light pours out of its pages with floating dust, camera pushes in.", "S", "foto"),
 (5, "Todo", "Wide view of the Jordan river at morning: John the Baptist waist-deep in the water baptizing a man, a long line of humble people waiting on the bank. " + NOJ,
  "John lowers a man into the water and raises him up, people wait and pray, water sparkles, camera glides over the reeds.", "B", "clip"),
 (6, "de", "On the river bank Jesus waits humbly in the line among poor people, calm gentle look, seen over the blurred shoulder of John the Baptist in the near foreground.",
  "The people in line step aside a little and Jesus lifts his calm eyes toward John, camera pushes in between them.", "SB", "clip"),
 (7, "Juan", "Close-up of John the Baptist's wet strong hands trembling above the river water, drops falling with rings on the surface, his astonished face behind. " + NOJ,
  "", "B", "foto"),
 (8, "¿Tú", None, "", "B", "J"),
 (9, "Hazlo", "Medium close shot of Jesus standing in the river, wet white tunic, gently smiling at someone beside the camera, face clearly visible, mouth clearly visible, one hand resting on the blurred shoulder of a man in the near foreground.",
  "", "S", "S1"),
 (10, "Jesús", "Jesus rising out of the river, water streaming from his hair and tunic, eyes toward the sky, while above him the clouds open in a huge circle of golden light, low angle.",
  "Jesus rises out of the water with drops flying in the sun and looks up, the clouds open and golden light floods down on him, camera rises.", "S", "clip"),
 (12, "Este", "Awe-inspiring low angle: the sky open with golden rays, a white dove of light descending with open wings toward Jesus, who stands in the river with open arms and closed eyes.",
  "The white dove glides down slowly through the golden rays toward Jesus, light grows, the water glitters, camera slowly rises.", "S", "clip"),
 (13, "Era", "Joyful shot: Jesus smiling in the river, John the Baptist and people on the bank celebrating with raised arms behind him, sparkling water.",
  "", "SB", "foto"),
 (14, "El", "Jesus seen from behind walking completely alone into an immense desert of cliffs and dunes, the green river left far behind, his long shadow on cracked ground, strong wind.",
  "Jesus walks away alone into the desert, the wind moves his red mantle and blows sand across the near foreground, camera follows low.", "S", "clip"),
 (15, "entre", "Dusk in the desert: Jesus sitting calmly on a rock while a big lion walks slowly close to him, a jackal and an ibex on the rocks, glowing animal eyes, blurred dry branches in the near foreground.",
  "", "S", "foto"),
 (16, "Diez", "Jesus praying on his knees under a huge burning desert sun, heat haze, dusty robe, high angle.", "", "S", "foto"),
 (17, "Veinte", "Freezing blue desert night full of stars, Jesus wrapped in his red mantle shivering beside a rock, thinner and tired.", "", "S", "foto"),
 (18, "Cuarenta", None, "", "S", "foto"),
 (19, "Y", "Jesus fallen on his knees and one hand on the cracked desert ground, totally exhausted, while the long dark shadow of a hooded figure stretches over the sand and reaches him, low sun behind.",
  "Jesus breathes hard on his knees, the long hooded shadow slides over the sand until it covers him, he slowly raises his head, camera pushes in low.", "S", "clip"),
 (20, "Tienes", "Medium close shot of the Tempter in the desert at orange dusk, bending slightly toward the camera and holding a round smooth stone in his pale open hand. The upper half of his face is in deep shadow under the hood, but his pale lower face is clearly lit: thin nose, lips and chin fully visible, sly smile. " + NOJ,
  "", "T", "T1"),
 (21, "No", "Medium close shot of tired but firm Jesus sitting against a desert rock at orange dusk, dusty face, looking at someone beside the camera, face and mouth clearly visible, round stones in the near foreground.",
  "", "S", "S2"),
 (22, "Entonces", "Vertigo view: Jesus and the black hooded Tempter standing on the very edge of the highest tower of the ancient Jerusalem temple, tiny courtyards and people far below, clouds at their level.",
  "The camera flies up around the tower edge revealing the enormous height, clouds pass, the cloaks move in the wind.", "ST", "clip"),
 (23, "Salta", "Medium close shot of the Tempter on the edge of a very high temple tower, cold cloudy light, pointing down to the void with a pale finger. The upper half of his face is in deep shadow under the hood, but his pale lower face is clearly lit: lips and chin fully visible, daring smile. The city is far below. " + NOJ,
  "", "T", "T2"),
 (24, "¿Lo", None, "The Tempter slowly turns the old scroll toward the camera with a sly smile, its edge dissolves into violet smoke, lightning glows softly inside the clouds, camera pushes in.", "T", "clip"),
 (25, "También", "Medium close shot of Jesus on the edge of the high temple tower, firm and serene, looking at someone beside the camera, face and mouth clearly visible, wind in his hair and red mantle, golden light breaking the clouds, city far below.",
  "", "S", "S3"),
 (26, "Y", "Jesus and the Tempter seen from behind on top of a very high mountain at dusk; the Tempter opens his arm and shows a spectacular endless valley full of golden shining kingdoms, palaces, armies with banners and ships.",
  "The Tempter sweeps his arm and the golden kingdoms light up one after another to the horizon, the camera flies forward between the two figures.", "ST", "clip"),
 (27, "Todo", "Medium close shot of the Tempter on a mountain top, golden light of shining kingdoms on him, offering a jeweled golden crown with both pale hands. The upper half of his face is in deep shadow under the hood, but his pale lower face is clearly lit: lips and chin fully visible, seductive smile. " + NOJ,
  "", "T", "T3"),
 (28, "Silencio", "Extreme close-up of the eyes of Jesus, serious, the tiny golden kingdoms reflected in them, a bead of sweat, half of his face in golden light and half in shadow.",
  "Very slow push-in to his eyes, the golden reflections shimmer and then go out, his gaze becomes firm, dust floats.", "S", "clip"),
 (29, "¡Vete", "Powerful medium close low-angle shot of Jesus on the mountain top speaking with authority, arm raised pointing away, face and mouth clearly visible, wind blowing his hair and red mantle, sunrise light bursting behind him.",
  "", "S", "S4"),
 (30, "Y", "The black cloak of the Tempter breaking apart into dark violet smoke blown by the wind on the mountain top, the golden crown falling on the rocks, sunrise light coming in. " + NOJ,
  "", "T", "foto"),
 (31, "Entonces", "Tender scene at sunrise: two gentle luminous angels with white robes and soft wings kneel beside the tired Jesus in the desert, giving him bread and water.",
  "The angels put a cloth over his shoulders and give him bread and water, Jesus smiles relieved, light feathers float, camera glides closer.", "S", "clip"),
 (32, "¿Y", "Jesus standing calm in the desert with empty open hands, a distant storm with lightning fading away behind him, morning light.",
  "", "S", "foto"),
 (33, "Las", "An ancient sacred parchment scroll unrolling on a stone table in an old synagogue, three lines on it glowing with golden light, writing only as tiny abstract illegible strokes, oil lamps blurred in the near foreground. " + NOJ,
  "The scroll unrolls slowly, three lines light up in gold one after another, dust floats in the light beam, camera glides along the parchment.", "S", "clip"),
 (34, "Deuteronomio", "The 12-year-old boy Jesus reading a big parchment scroll in a humble house of Nazareth by the light of an oil lamp, eyes shining with wonder.",
  "", "N", "foto"),
 (35, "Ahora", "Jesus in the desert at golden morning looking straight into the camera with a warm deep gaze, close shot, one hand extended toward the viewer.",
  "Jesus looks into the camera and slowly extends his hand to the viewer, soft smile, wind in his hair, camera pushes in.", "S", "clip"),
 (36, "Uno", "A single warm loaf of bread steaming on a desert rock among smooth stones, dramatic golden light. " + NOJ, "", "S", "foto"),
 (37, "Dos", "A huge cheering crowd with raised arms in the courtyard of an ancient temple looking up at a bright beam of light, seen from high above. " + NOJ, "", "S", "foto"),
 (38, "Tres", "An empty golden throne with a jeweled crown on it, on top of marble stairs, golden kingdoms behind. " + NOJ, "", "S", "foto"),
 (40, "En", "Sunrise on the shore of the lake of Galilee: Jesus standing before twelve men of different ages and simple tunics who follow him, fishing boats and nets.",
  "Jesus walks toward the camera along the shore and the twelve men start to follow him, water glitters, camera moves back.", "SG", "clip"),
 (41, "Y", "Mystery shot: a group of men around a fire at night seen from behind, and in the near foreground one of them, face completely hidden in shadow, holding a small leather bag of silver coins behind his back. " + NOJ,
  "The hand behind his back slowly squeezes the bag of coins, a silver coin shines, the fire flickers, camera pushes in to the bag.", "G", "clip"),
]
def img_prompt(s): return STYLE + "".join(WHO[r] for r in s[4] if not (r == "S" and NOJ in s[2])) + ("(Use the reference sheet only for the art style.) " if NOJ in s[2] and s[4] == "S" else "") + s[2] + END
if __name__ == "__main__":
    import json, os
    H = os.path.dirname(os.path.abspath(__file__))
    R = [{"index": s[0], "params": {"model": "gpt_image_2_6", "aspect_ratio": "9:16", "quality": "high", "resolution": "1k", "use_case": "film_story", "prompt": img_prompt(s),
          "medias": [{"role": "image_references", "value": REF[r]} for r in s[4]]}} for s in S if s[2]]
    out = {f"b{k//12+1}": R[k:k+12] for k in range(0, len(R), 12)}
    json.dump(out, open(os.path.join(H, "img_req.json"), "w"), ensure_ascii=False, indent=0)
    print(len(R), {k: [x["index"] for x in v] for k, v in out.items()})
