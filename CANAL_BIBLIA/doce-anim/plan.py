# Planos de "Los doce elegidos" (La vida de Jesús, cap. 2), estilo 2.5D.
# (id, palabra donde empieza, imagen | ("reuse", clip), movimiento, refs, tipo)  tipo: "clip", "foto" o la línea que habla
REF = {"S": "6048388b-3148-482f-b4d3-9c5fa1f4eab7", "P": "37ba4f87-c462-457a-b491-2eee54c6fab3", "M": "d1c43107-458d-47e2-bf0a-951c405b3dd3",
       "F": "0b85463c-d051-495e-97c9-71e8d318c196", "U": "ff3bd5a0-16ae-45f7-89a3-91e3343c6949"}
WHO = {"S": "Keep exactly the same Jesus as in the reference sheet: same face, long wavy brown hair, short beard, white tunic, deep red mantle (the woman of the sheet is NOT in this scene). ",
       "P": "Keep exactly the same Peter as in his reference portrait: short curly grey-dark hair, thick beard, ochre brown tunic, rope belt, dark green cloth on the shoulder. ",
       "M": "Keep exactly the same Matthew as in his reference portrait: slim, short black hair, thin moustache and small goatee, teal cap, mustard and teal striped robe. ",
       "F": "Keep exactly the same religious teacher as in his reference portrait: long grey beard, cream head cloth with blue stripes and tassels, navy robe; dignified, not a caricature. ",
       "U": "Keep exactly the same Judas as in his reference portrait: auburn hair tied back, short beard, olive green tunic, grey cloak, small leather money bag on the belt; an ordinary man, not a villain. "}
NOJ = "Jesus is NOT in this scene. "
STYLE = "2.5D animated film frame, same clean cartoon drawing design as the reference images. "
END = (" World with true three-dimensional depth: strong separated layers, something blurred in the near foreground, subject in the middle ground, "
       "scenery receding far away. Volumetric light beams, floating dust, soft cast shadows, rim light, shallow depth of field, rich stone, wood and fabric textures. "
       "Vertical 9:16 cinematic composition, calm empty area in the top quarter, never pitch black. No text, no letters, single image, no panels, no blood, no wine cups.")
MOV = "2.5D animated film with strong depth parallax. Keep the exact characters, faces and art style. "
MEND = " Smooth natural motion, one continuous shot, no cuts, no text."
HOOD = "a man seen from behind in the near foreground wearing a dark burgundy hooded cloak, face completely hidden, holding a small leather bag of silver coins behind his back"
S = [
 (1, "¿Qué", f"Tense dinner by oil lamp light in a stone house: Jesus sits at a low wooden table facing the camera, looking with sad loving eyes at {HOOD}. Bread on the table, other men blurred.",
  "Jesus slowly lifts his sad eyes to the hooded man and offers him a piece of bread across the table; the hidden hand behind the back squeezes the bag of coins; lamp flickers, camera pushes in.", "S", "clip"),
 (2, "Jesús", ("v", "vid/2.mp4"), "", "", "clip"),
 (3, "y", "Dramatic row of men standing side by side at dusk seen from a low angle, all lit by warm light, but the one in the center is completely in dark shadow, a red glow behind him, face not visible. " + NOJ, "", "S", "foto"),
 (4, "Pero", f"Night street of an ancient town, moonlight: {HOOD.replace('a man seen from behind in the near foreground', 'a man').replace('holding a small leather bag of silver coins behind his back', 'hiding something under his cloak with both arms, a mysterious golden light escaping between the folds')}, walking toward the camera, looking suspicious. " + NOJ,
  "The hooded man walks toward the camera hugging the hidden thing, golden light pulses between the folds of his cloak, he stops and looks over his shoulder, camera moves back slowly.", "S", "clip"),
 (45, "muy", ("v", "vid/45.mp4"), "", "S", "clip"),   # escena del cap. 3: abre la puerta
 (5, "Al", "Extreme close-up of two hands covering a hidden object under a dark burgundy cloth on a wooden table, golden light leaking between the fingers, lamp blurred in the near foreground. " + NOJ, "", "S", "foto"),
 (6, "Todo", "Spectacular wide view of the lake of Galilee before dawn, violet and orange sky, mist over the water, a small fishing boat alone far away, reeds and nets in the near foreground. " + NOJ, "", "P", "foto"),
 (7, "Pedro", "Tired Peter in a wooden boat at dawn pulling a big fishing net out of the dark water; the net is completely empty, water dripping, lantern on the boat. " + NOJ,
  "Peter pulls the heavy net with both arms, water pours from it, it is empty, he lets his shoulders fall disappointed, the boat rocks, camera glides closer.", "P", "clip"),
 (8, "Entonces", "Jesus stepping from the shore into the wooden fishing boat of Peter, sunrise light behind him, Peter looks up surprised from the nets, crowd blurred on the beach.", "", "SP", "foto"),
 (9, "Vuelve", "Medium close shot of Jesus sitting in the fishing boat on the lake at sunrise, calm confident look at someone beside the camera, face and mouth clearly visible, one hand pointing to the deep water.", "", "S", "S1"),
 (10, "Maestro", "Medium close shot of exhausted Peter in the boat, wet hair and tunic, an empty net in his hands, looking at someone beside the camera, face and mouth clearly visible, lake at sunrise behind. " + NOJ, "", "P", "P1"),
 (11, "Las", "Explosion of life: Peter in his boat pulls up a net bursting with hundreds of silver jumping fish, ropes breaking, water splashing everywhere, golden sun, his face amazed. " + NOJ,
  "Hundreds of silver fish jump inside the net, the ropes snap one by one, water splashes on the camera, Peter pulls with all his strength and laughs amazed, the boat tilts dangerously.", "P", "clip"),
 (12, "La", "The small wooden boat so full of silver fish that it is tilting and sinking to the edge, water entering, two fishermen hold the mast, waves in the near foreground, low angle at water level. " + NOJ, "", "P", "foto"),
 (13, "Y", "Peter fallen on his knees among hundreds of silver fish inside the boat, in front of Jesus who stands calm, golden sun behind Jesus, seen from the side.", "", "SP", "foto"),
 (14, "Aléjate", "Medium close shot of Peter kneeling among silver fish, tears in his eyes, one hand on his chest, looking up at someone beside the camera, face and mouth clearly visible, golden light on his face. " + NOJ, "", "P", "P2"),
 (15, "No", "Medium close shot of Jesus in the boat bending down slightly with a tender smile, hand extended to someone beside the camera, face and mouth clearly visible, sun and lake sparkling behind.", "", "S", "S2"),
 (16, "Pedro", "Peter walking away along the shore behind Jesus, leaving his boat, nets and a mountain of fish behind him in the near foreground, morning light, footprints in the wet sand.", "", "SP", "foto"),
 (17, "Después", "Busy ancient stone street: Jesus stops walking and looks straight at Matthew who sits alone behind his toll table full of coins; the people around keep their distance and look at Matthew with anger.",
  "Jesus walks through the crowd and stops in front of the toll table, people step back whispering, Matthew slowly raises his eyes, coins shine, camera moves through the crowd toward them.", "SM", "clip"),
 (18, "Mateo", "Close dramatic shot of Matthew counting stacks of coins on his toll table with a Roman soldier in a red cape standing behind him, angry poor people blurred behind. " + NOJ,
  "Matthew slides coins into a stack with worried eyes, the Roman soldier behind him crosses his arms, an old poor man drops his last coin on the table, camera slowly orbits.", "M", "clip"),
 (19, "Sígueme", "Medium close shot of Jesus in the stone street, warm steady look at someone beside the camera, hand extended inviting, face and mouth clearly visible, sunlight between the houses.", "", "S", "S3"),
 (20, "¿Yo", "Medium close shot of Matthew behind his toll table, shocked wide eyes, one hand on his own chest, looking up at someone beside the camera, face and mouth clearly visible, coins fallen on the table. " + NOJ, "", "M", "M"),
 (21, "Esa", "Warm dinner at night in Matthew's house: Jesus sits at a long low table laughing with Matthew and humble people of all kinds, oil lamps, bread, fruit and fish in the near foreground.",
  "Jesus breaks bread and shares it with Matthew and the guests, everyone smiles, lamps flicker, camera glides along the table.", "SM", "clip"),
 (22, "Y", "Three strict religious teachers standing outside in the dark blue night looking with indignation through a window at a warm lit dinner inside, the reference teacher in front. " + NOJ, "", "F", "foto"),
 (23, "¿Por", "Medium close shot of the religious teacher in the stone doorway at night, indignant, pointing inside with one hand, looking at someone beside the camera, face and mouth clearly visible, beard not covering the lips, lamp light on his face. " + NOJ, "", "F", "F"),
 (24, "Los", "Medium close shot of Jesus sitting at the dinner table by lamp light, firm and kind look at someone beside the camera, face and mouth clearly visible, humble guests blurred behind him.", "", "S", "S4"),
 (25, "Más", "Jesus climbing alone a dark blue mountain at night under a huge full moon and millions of stars, seen from behind, the small lights of the town far below.",
  "Jesus climbs the last steps to the top of the mountain, his mantle moves in the wind, clouds slide over the moon, he kneels to pray, camera rises around him.", "S", "clip"),
 (26, "y", "Jesus kneeling in prayer on a mountain top at night, face lifted, hands open, moonlight beam on him, stars turning in circles in the sky.", "", "S", "foto"),
 (27, "Al", "Majestic sunrise on the mountain top: Jesus standing on a rock with his arm extended toward a group of men in simple tunics of many colors sitting on the grass below, seen from behind them.",
  "The sun rises behind Jesus, he extends his arm naming the men one by one, they stand up surprised and look at each other, camera glides over their shoulders toward him.", "S", "clip"),
 (28, "Pescadores", "Peter smiling proudly with two younger fishermen beside him, fishing nets on their shoulders, sunrise on the green mountain. " + NOJ, "", "P", "foto"),
 (29, "Un", "Matthew standing on the green mountain at sunrise, holding his teal cap against his chest, moved and smiling with wet eyes, other disciples blurred behind. " + NOJ, "", "M", "foto"),
 (30, "Y", "Judas standing apart at the back of the group of disciples on the mountain at sunrise, half of his face in light and half in shadow, a slight smile, the leather bag on his belt catching the light. " + NOJ,
  "The disciples in the foreground step aside one by one and reveal Judas, he lifts his face slowly from shadow into light with a slight smile, wind moves his cloak, camera pushes in.", "U", "clip"),
 (31, "Maestro", "Medium close shot of Judas on the mountain at sunrise, one hand on his heart, sweet polite smile but cold watchful eyes, looking at someone beside the camera, face and mouth clearly visible. " + NOJ, "", "U", "JU"),
 (32, "Jesús", "Very close shot of Jesus on the mountain looking in silence at someone beside the camera, sad loving eyes that know everything, half face in golden light and half in blue shadow, wind in his hair.",
  "Jesus looks in silence without speaking, his eyes become wet and full of sadness and love, he breathes slowly, a cloud covers the sun and the light goes cold, very slow push-in.", "S", "clip"),
 (34, "¿Y", "Judas walking alone behind the group of disciples on a dusty road at dusk, one hand covering the leather bag on his belt, his long shadow on the ground. " + NOJ, "", "U", "foto"),
 (35, "El", "Extreme close-up of the open leather money bag full of shining silver and bronze coins in the hands of Judas, his face blurred above in the lamp light. " + NOJ,
  "The bag opens and shining coins pour out and tumble over his palm and the wooden table, sparkles of light, camera pushes in to the coins.", "U", "clip"),
 (36, "Y", "Night: Judas sitting alone by an oil lamp while the others sleep blurred in the background, secretly sliding some silver coins from the common leather bag into his own sleeve, looking sideways. " + NOJ,
  "Judas looks around to check that nobody is watching, quickly slides three coins into his sleeve and closes the bag, the lamp flickers, camera slowly pushes in.", "U", "clip"),
 (37, "Ahora", "Jesus on a green mountain at golden morning looking straight into the camera with a warm deep questioning gaze, close shot, disciples blurred behind him.",
  "Jesus looks into the camera with a warm deep gaze and tilts his head slightly, without speaking, wind in his hair, light moves, camera pushes in.", "S", "clip"),
 (38, "A", "A man in a simple tunic walking away through a stone gate at cold blue dusk while his friend stands with his back turned to him, a deep crack of light between the two. " + NOJ, "", "P", "foto"),
 (39, "B", "Two friends in simple tunics giving each other a warm hug at golden sunset on a stone street, forgiving each other, light all around. " + NOJ, "", "P", "foto"),
 (43, "En", ("v", "vid/43.mp4"), "", "S", "clip"),   # avance: escenas reales del cap. 3
 (41, "vuelca", "Spectacular action: Jesus in the great courtyard of the ancient Jerusalem temple turning over a wooden merchant table with both hands, hundreds of coins flying toward the camera, white doves flying away, merchants stepping back.",
  "Jesus overturns the heavy table with great strength, coins fly in slow motion toward the camera, white doves take off, merchants run back, dust and sunbeams, camera moves back fast.", "S", "clip"),
 (44, "Esta", ("v", "vid/44.mp4"), "", "S", "S2x"),
 (42, "Suscríbete", "Jesus walking toward the camera on a road at golden sunrise with his disciples following behind him, Peter and Matthew at his sides, all full of hope.",
  "Jesus and his disciples walk toward the camera with calm smiles, robes move in the wind, dust glows in the sun, camera moves back.", "SPM", "clip"),
]
def img_prompt(s): return STYLE + "".join(WHO[r] for r in s[4] if not (r == "S" and NOJ in s[2])) + ("(Use the reference sheet only for the art style.) " if NOJ in s[2] and s[4] == "S" else "") + s[2] + END
if __name__ == "__main__":
    import json, os
    H = os.path.dirname(os.path.abspath(__file__))
    R = [{"index": s[0], "params": {"model": "gpt_image_2_6", "aspect_ratio": "9:16", "quality": "high", "resolution": "1k", "use_case": "film_story", "prompt": img_prompt(s),
          "medias": [{"role": "image_references", "value": REF[r]} for r in s[4]]}} for s in S if isinstance(s[2], str)]
    out = {f"b{k//12+1}": R[k:k+12] for k in range(0, len(R), 12)}
    json.dump(out, open(os.path.join(H, "img_req.json"), "w"), ensure_ascii=False, indent=0)
    print(len(R), {k: [x["index"] for x in v] for k, v in out.items()})
