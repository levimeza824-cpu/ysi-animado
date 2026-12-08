# Planos de "Jesús camina sobre el agua": (id, palabra donde empieza, imagen | ("reuse", ruta relativa), movimiento, refs)
# refs: J = Jesús+mujer, P = Jairo+Pedro, G = niña+madre+Santiago+Juan (G mete a la niña de rosa: usar con NOGIRL)
REF = {"J": "6048388b-3148-482f-b4d3-9c5fa1f4eab7", "P": "45f3ac71-fd1d-42e0-9c5e-874d621dd7bb", "G": "7568cb0d-872b-41f9-8bd8-c1bf8bc43048"}
STYLE = ("Polished flat 2D vector motion-graphics illustration, same style and same characters as the reference sheets "
         "(Jesus: long wavy brown hair, short beard, white tunic, deep red mantle; Peter: curly gray-black hair and beard, brown tunic, sand sash; "
         "James: short dark beard, olive-green tunic; John: young clean-shaven, sky-blue tunic; Andrew: short dark-brown beard, rust-orange tunic), "
         "night scenes lit by moonlight in deep blues and teals with warm highlights, never pitch black, "
         "smooth gradients, soft glow, no outlines, no text, single image (not a comic, no panels), vertical 9:16 composition. ")
NOJ = "Jesus is NOT in this scene. "
NOGIRL = "Only adult men, no women, no girl in pink. "
MOV = "2D flat vector animation, keep the exact illustration style and characters, smooth character animation. "
PV = "../panes-anim/vid/"
MV = "../manto-anim/vid/"
S = [
 (1, "Solo", "on a stormy lake at night, Jesus standing calmly on top of the waves, reaching down his hand to Peter who is sinking up to his chest in the dark water, moonlight breaking through clouds. " + NOGIRL,
     "Peter sinks and struggles in the waves, Jesus reaches out his hand toward him, waves crash, rain falls, slow push-in.", "JP"),
 (2, "Y", "close-up of Peter's frightened face half under the stormy water, wet hair, wide eyes, waves splashing around him, night. " + NOJ,
     "Peter gasps and struggles as a wave splashes over him, rain falls, camera shakes slightly.", "P"),
 (3, "Después", ("reuse", PV + "29.mp4"), None, None),
 (4, "Jesús", "Jesus on the lakeshore at dusk gently pointing his disciples Peter, James, John and Andrew toward a wooden fishing boat pulled up on the sand, orange sky. " + NOGIRL,
     "Jesus gestures toward the boat, the disciples nod and push the boat into the water, gentle waves.", "JPG"),
 (5, "Él", ("reuse", PV + "31.mp4"), None, None),
 (6, "Pero", "a small wooden fishing boat with Peter, James, John and Andrew on a dark blue lake at night, strong wind bending the sail, clouds covering the moon. " + NOJ + NOGIRL,
     "the wind grows stronger, the sail flaps, the boat rocks, clouds race across the moon.", "PG"),
 (7, "Y", "a wide view of a large lake lying deep in a valley surrounded by tall mountains at night, swirling streaks of wind rushing down the mountain slopes onto the water. No people. " + NOJ,
     "streaks of wind pour down the mountain slopes onto the lake, the water starts to ripple and churn, slow camera rise.", "P"),
 (8, "Por", "a violent storm forming over the lake at night, dark swirling clouds, lightning bolts, huge waves rising, a tiny boat far away. No people visible. " + NOJ,
     "lightning flashes, clouds swirl, the waves grow higher and higher, rain starts pouring.", "P"),
 (9, "Los", "Peter, James, John and Andrew rowing with all their strength in a small boat in a storm at night, exhausted faces, rain and waves splashing in. " + NOJ + NOGIRL,
     "the disciples pull hard on the oars, waves crash into the boat, they gasp tired, rain pours.", "PG"),
 (10, "Juan", "close-up of John, young clean-shaven in a sky-blue tunic, exhausted and soaked, gripping an oar in the storm at night, looking back at the far-away shore. " + NOJ + NOGIRL,
     "John breathes heavily and wipes the rain from his eyes, pulls the oar again, rain falls.", "G"),
 (11, "Entonces", ("reuse", PV + "34.mp4"), None, None),
 (12, "es", "a stormy night sky over the lake with the moon low behind torn clouds and the very first faint glow of dawn on the horizon, waves below. No people. " + NOJ,
     "clouds drift across the moon, the faint dawn glow pulses on the horizon, waves roll.", "P"),
 (13, "Una", "far away on the stormy waves at night, a glowing figure in a white robe and red mantle walking calmly on the water through the mist, seen from a distance, face not clearly visible.",
     "the glowing figure walks slowly across the waves through the mist, waves roll, lightning flickers far away.", "J"),
 (14, "Es", "Peter, James, John and Andrew huddled together in the boat at night screaming in terror, pointing out at the water, hair blown by the wind. " + NOJ + NOGIRL,
     "the disciples scream and grab each other, they point in fear, the boat rocks, rain falls.", "PG"),
 (15, "Pero", "Jesus standing on the stormy water close to the boat, smiling warmly and raising one hand in a calming gesture, moonlight on his face, waves around him.",
     "Jesus smiles and raises his hand calmly, his mantle moves in the wind, the waves around him calm a little.", "J"),
 (16, "Pedro", "Peter leaning eagerly over the edge of the boat at night, one hand on the side, looking out at the water with hope and courage, the other disciples behind him worried. " + NOJ + NOGIRL,
     "Peter leans forward and calls out, the other disciples pull at his tunic worried, the boat rocks.", "PG"),
 (17, "Y", "Jesus standing on the water at night extending his open hand forward in invitation, gentle face, moonlight, waves around him.",
     "Jesus extends his open hand and nods gently, inviting, his mantle moves in the wind.", "J"),
 (18, "Pedro", "close-up of Peter's bare foot stepping out of a wooden boat onto the surface of the dark lake water, ripples glowing in the moonlight. " + NOJ,
     "the foot steps down onto the water and stays on top, glowing ripples spread out, slow push-in.", "P"),
 (19, "y", "Peter walking on top of the water toward Jesus at night, arms out for balance, amazed smile, the boat with disciples behind him, Jesus waiting ahead with open hand.",
     "Peter takes careful steps on the water, laughing in amazement, the disciples watch open-mouthed.", "JP"),
 (20, "Pero", "Peter standing on the water at night turning his head toward a gigantic wave rising beside him, his smile turning into fear, wind blowing his tunic. " + NOJ,
     "the huge wave rises, Peter turns and his face fills with fear, the wind whips his tunic.", "P"),
 (21, "Le", "Peter sinking into the stormy water up to his waist, arms flailing in panic, waves crashing around him at night. " + NOJ,
     "Peter sinks deeper and flails his arms in panic, waves splash over him, rain falls.", "P"),
 (22, "Señor", "Peter's hand reaching desperately up out of the dark stormy water, his head just above the surface shouting, moonlight. " + NOJ,
     "Peter shouts and stretches his hand up out of the water, waves splash, lightning flashes.", "P"),
 (23, "Y", "Jesus standing on the water firmly grabbing Peter's wrist and pulling him up out of the waves, strong warm light around Jesus.",
     "Jesus grips Peter's wrist and pulls him up out of the water, water pours off Peter.", "JP"),
 (24, "Hombre", "Jesus holding soaked Peter by the shoulders on top of the water, Jesus with a gentle, slightly sad smile, Peter ashamed, looking down.",
     "Jesus speaks gently with a soft smile, Peter lowers his head ashamed, the wind calms.", "JP"),
 (25, "Esa", "close-up of Peter looking up into Jesus' face with trust and relief, warm golden light on both faces, storm fading behind them.",
     "Peter looks up at Jesus, his fear melts into a relieved smile, warm light grows, slow push-in.", "JP"),
 (26, "Apenas", "Jesus and Peter climbing into the boat as the storm stops, clouds parting, moonlight pouring down on a calm lake, the disciples helping them in. " + NOGIRL,
     "they climb into the boat, the clouds part and moonlight spreads, the water becomes calm and smooth.", "JPG"),
 (27, "Y", "the disciples kneeling in the boat in worship around Jesus at dawn, Peter, James, John and Andrew with hands on their hearts, calm golden lake. " + NOGIRL,
     "the disciples kneel and bow before Jesus, he smiles and gently touches Peter's shoulder, golden dawn light.", "JPG"),
 (28, "Y", "Matthew, a man with a short black beard in a purple tunic, writing carefully on a parchment scroll with a reed pen by the light of an oil lamp in a small room. " + NOJ + NOGIRL,
     "Matthew writes on the scroll, the lamp flame flickers, he pauses and smiles thoughtfully.", "P"),
 (29, "Así", "a small wooden fishing boat gliding on a perfectly calm lake at sunrise, golden sky reflected in the water, peaceful mountains. No people visible. " + NOJ,
     "the boat glides slowly over the calm water, golden light grows, birds fly across the sky.", "P"),
 (30, "Mira", "close-up of Jesus extending his hand toward the viewer with a warm kind smile, golden sunrise light behind him.",
     "Jesus reaches his hand toward the camera with a warm smile, the golden light grows, slow push-in.", "J"),
 (31, "En", "a very short man in fine expensive robes with a small round belly climbing up a big sycamore tree beside a crowded dusty road in Jericho, curious face. " + NOJ + NOGIRL,
     "the short man scrambles up the tree branch and peeks over the leaves at the road, the crowd passes below.", "P"),
 (32, "Suscríbete", ("reuse", MV + "32.mp4"), None, None),
]
