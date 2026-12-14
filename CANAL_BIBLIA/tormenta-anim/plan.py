# Planos de "La tormenta": (id, palabra donde empieza, imagen | ("reuse", ruta), movimiento, refs)
# refs: J = Jesús, P = Jairo+Pedro, G = niña+madre+Santiago+Juan (G con NOGIRL)
REF = {"J": "6048388b-3148-482f-b4d3-9c5fa1f4eab7", "P": "45f3ac71-fd1d-42e0-9c5e-874d621dd7bb", "G": "7568cb0d-872b-41f9-8bd8-c1bf8bc43048"}
STYLE = ("Polished flat 2D vector motion-graphics illustration, same style and same characters as the reference sheets "
         "(Jesus: long wavy brown hair, short beard, white tunic, deep red mantle; Peter: curly gray-black hair and beard, brown tunic, sand sash; "
         "James: short dark beard, olive-green tunic; John: young clean-shaven, sky-blue tunic; Andrew: short dark-brown beard, rust-orange tunic), "
         "Sea of Galilee, night scenes lit by moonlight and lightning in deep blues and teals with warm highlights, never pitch black, "
         "smooth gradients, soft glow, no outlines, no text, single image (not a comic, no panels), vertical 9:16 composition. ")
NOJ = "Jesus is NOT in this scene. "
NOGIRL = "Only adult men, no women, no girl in pink. "
MOV = "2D flat vector animation, keep the exact illustration style and characters, smooth character animation. "
AV = "../agua-anim/vid/"
PV = "../panes-anim/vid/"
S = [
 (1, "El", "a small wooden fishing boat in a violent storm at night, waves pouring water inside, Peter, James, John and Andrew bailing and shouting in fear, and at the back of the boat Jesus calmly asleep on a cushion, lightning in the sky. " + NOGIRL,
     "the waves crash over the boat, the disciples shout and bail water, Jesus keeps sleeping peacefully at the back, lightning flashes.", "JPG"),
 (2, "Y", "close-up of Jesus sleeping peacefully at the stern of the boat with his head on a small leather cushion, rain drops and sea spray around him, calm face, storm behind. ",
     "Jesus sleeps peacefully and breathes slowly while rain and spray fly around him, lightning flickers.", "J"),
 (3, "Pero", ("reuse", "../magos-anim/vid/35.mp4"), None, None),
 (4, "casi", ("reuse", "../magos-anim/vid/4.mp4"), None, None),
 (5, "Había", ("reuse", PV + "6.mp4"), None, None),
 (6, "Cuando", ("reuse", AV + "4.mp4"), None, None),
 (7, "Subieron", ("reuse", PV + "4.mp4"), None, None),
 (8, "Y", "at dusk in the small boat on a calm lake, Jesus tired, yawning and lying down at the back of the boat on a cushion, Peter smiling and covering him with a cloak, orange sky. " + NOGIRL,
     "Jesus yawns and lies down slowly, Peter gently puts a cloak over him, the boat sways softly.", "JP"),
 (9, "ojo", ("reuse", AV + "28.mp4"), None, None),
 (10, "Jesús", "very close-up of Jesus' tired face asleep on a small leather cushion, eyes closed, a peaceful human face, soft moonlight. ",
     "Jesus sleeps deeply, his chest rises slowly, moonlight on his face, very slow push-in.", "J"),
 (11, "Era", ("reuse", "vid/8.mp4"), None, None),
 (12, "De", ("reuse", AV + "7.mp4"), None, None),
 (13, "El", ("reuse", AV + "8.mp4"), None, None),
 (14, "Las", "a gigantic wave crashing over the side of the small wooden boat at night, water pouring in, the sail torn, lightning. " + NOJ + NOGIRL,
     "the giant wave crashes over the side, water pours into the boat, the torn sail whips in the wind.", "PG"),
 (15, "El", "Peter, James, John and Andrew bailing water out of the flooding boat with buckets and pots, water up to their knees, rain pouring, night storm. " + NOJ + NOGIRL,
     "the disciples throw water out with buckets as fast as they can, more water pours in, rain falls.", "PG"),
 (16, "Y", ("reuse", AV + "14.mp4"), None, None),
 (17, "Despertaron", "Peter and John shaking the sleeping Jesus awake at the back of the boat, shouting desperately, soaked, waves and lightning behind. " + NOGIRL,
     "Peter shakes Jesus by the shoulder shouting, John points at the waves, Jesus opens his eyes.", "JPG"),
 (18, "levantó", "Jesus standing up calmly in the middle of the storm-tossed boat, looking at the wind and the huge waves, his hair and mantle blowing, the disciples clinging behind him. " + NOGIRL,
     "Jesus rises and looks around at the storm with calm eyes, his mantle whips in the wind, waves crash.", "JPG"),
 (20, "Y", "Jesus standing in the boat stretching out his arm over the raging sea with authority, a burst of soft white light spreading from his hand across the waves, storm clouds above. " + NOGIRL,
     "Jesus stretches out his arm and speaks, a wave of soft light spreads over the sea, the wind starts to drop.", "J"),
 (21, "Y", "the storm clouds suddenly breaking open over the sea at night, moonlight pouring down, the water becoming flat and calm around the small boat in the middle. " + NOGIRL,
     "the clouds part quickly, moonlight pours down, the waves flatten into calm water, slow camera rise.", "JPG"),
 (22, "Las", ("reuse", AV + "29.mp4"), None, None),
 (23, "Jesús", "in the calm boat under moonlight, Jesus turning toward the soaked disciples and speaking to them gently with an open hand, the disciples sitting in silence. " + NOGIRL,
     "Jesus speaks gently with an open hand, the disciples lower their eyes, water drips from their clothes.", "JPG"),
 (24, "Ellos", "Peter, James, John and Andrew huddled together in the calm boat, soaked and trembling, whispering to each other in awe, looking at Jesus off-screen, moonlight. " + NOJ + NOGIRL,
     "the disciples tremble and whisper to each other, eyes wide in awe, water drips, the moon shines.", "PG"),
 (32, "Quién", ("reuse", AV + "27.mp4"), None, None),
 (25, "Jesús", "the small wooden boat with Jesus and the disciples arriving at the other shore of the lake at sunrise, golden light, calm water, green hills. " + NOGIRL,
     "the boat glides gently onto the shore, the disciples smile, golden sunrise light grows.", "JPG"),
 (33, "Y", ("reuse", "vid/10.mp4"), None, None),
 (26, "Si", ("reuse", AV + "30.mp4"), None, None),
 (27, "Y", ("reuse", AV + "28.mp4"), None, None),
 (28, "había", "wide view of the stormy lake at night with several other small fishing boats with tiny lanterns struggling in the huge waves around one main boat, lightning. No faces visible. " + NOJ,
     "the other little boats rock wildly in the waves, their lanterns swing, lightning flashes, slow camera pan.", ""),
 (29, "Cuando", "the lake suddenly calm under the moonlight with several small fishing boats floating peacefully, fishermen in the other boats standing up amazed looking at the sky. " + NOJ,
     "the fishermen in the other boats stand up amazed and look around, the water is calm, the moon shines.", ""),
 (34, "también", ("reuse", "vid/21.mp4"), None, None),
 (30, "En", "a young man in fine clothes with a proud face holding out his open hand to his old gray-bearded father in the courtyard of a big farmhouse, the father sad, a money bag in the father's hand. " + NOJ,
     "the son stretches out his hand demanding, the father sadly hands him the money bag, a breeze moves the trees.", ""),
 (31, "Suscríbete", ("reuse", "../manto-anim/vid/32.mp4"), None, None),
]
