# Planos de "Zaqueo": (id, palabra donde empieza, imagen | ("reuse", ruta), movimiento, refs)
# refs: J = Jesús (+mujer), P = Jairo+Pedro, Z = hoja de personaje de Zaqueo (28bbd875)
REF = {"J": "6048388b-3148-482f-b4d3-9c5fa1f4eab7", "P": "45f3ac71-fd1d-42e0-9c5e-874d621dd7bb", "Z": "28bbd875-c115-4d1e-aae4-9ad4dc1e961e"}
STYLE = ("Polished flat 2D vector motion-graphics illustration, same style and same characters as the reference sheets "
         "(Jesus: long wavy brown hair, short beard, white tunic, deep red mantle; Zacchaeus: a SHORT round-faced man with a trimmed dark beard, "
         "curly dark hair, small dark-blue head wrap with gold band, rich purple robe with gold-embroidered trim, gold sash, small leather coin pouch; "
         "Peter: curly gray-black hair and beard, brown tunic), ancient Jericho: warm sunny desert town with palm trees, sand-colored stone houses, "
         "smooth gradients, soft glow, no outlines, no text, single image (not a comic, no panels), vertical 9:16 composition. ")
NOJ = "Jesus is NOT in this scene. "
NOZ = "Zacchaeus is NOT in this scene. "
NOGIRL = "No girl in pink. "
MOV = "2D flat vector animation, keep the exact illustration style and characters, smooth character animation. "
AV = "../agua-anim/vid/"
MV = "../manto-anim/vid/"
JV = "../jairo-anim/vid/"
S = [
 (1, "El", "Zacchaeus sitting up in the branches of a big sycamore tree above a crowded dusty street in Jericho, peeking through the leaves, while people below glare up at him angrily. " + NOJ + NOGIRL,
     "Zacchaeus peeks through the leaves and grins nervously, the people below point and frown at him, leaves sway, slow push-in.", "Z"),
 (2, "Y", "Jesus standing under a big sycamore tree in a crowded street, looking up with a warm surprised smile, sunlight through the leaves. " + NOGIRL,
     "Jesus looks up at the tree and smiles warmly, sunlight flickers through the leaves, the crowd around him murmurs.", "JZ"),
 (3, "Se", "portrait of Zacchaeus standing proudly in his rich purple robe with gold trim in front of his big stone house with palm trees, chin up, holding a coin pouch. " + NOJ,
     "Zacchaeus lifts his chin proudly and jingles the coin pouch, his robe moves in the breeze, slow push-in.", "Z"),
 (4, "Y", "Zacchaeus walking down a Jericho street counting gold coins while townspeople behind him whisper to each other and point at him with disgust. " + NOJ + NOGIRL,
     "Zacchaeus counts coins as he walks, the people behind him whisper and point angrily, slow camera follow.", "Z"),
 (5, "Era", "Zacchaeus sitting at a wooden tax table at the city gate with stacks of coins and a scale, a Roman soldier in red standing behind him, a poor farmer sadly paying. " + NOJ + NOGIRL,
     "the farmer sadly places coins on the table, Zacchaeus weighs them on the scale, the soldier watches sternly.", "Z"),
 (6, "Trabajaba", "Roman soldiers with red capes, helmets and spears marching through a Jericho street, townspeople stepping back in fear against the stone walls. No logos. " + NOJ + NOZ + NOGIRL,
     "the soldiers march forward in step, the townspeople step back afraid, dust rises from the street.", "P"),
 (7, "Y", "close-up of Zacchaeus' hands with gold rings sliding extra coins off the tax table into his own leather pouch, sneaky. " + NOJ,
     "the hands slide the coins into the pouch, the coins clink and shine, slow push-in.", "Z"),
 (8, "Por", "Zacchaeus sitting alone at the end of a long table full of food and gold plates in a luxurious room at night, all the other chairs empty, a single oil lamp, sad face. " + NOJ,
     "Zacchaeus looks around at the empty chairs and sighs sadly, the lamp flame flickers, slow pull-back.", "Z"),
 (9, "Un", ("reuse", JV + "12.mp4"), None, None),
 (11, "Zaqueo", "Zacchaeus behind a wall of tall people in the crowd, jumping on tiptoes trying to see over their shoulders, frustrated face, the tall men's backs block him. " + NOJ + NOGIRL,
     "Zacchaeus jumps up and down trying to see, the tall men's shoulders block him, he huffs frustrated.", "Z"),
 (12, "era", "two tall men in the crowd looking down at short Zacchaeus with contempt and blocking him with their elbows, Zacchaeus looking up at them. " + NOJ + NOGIRL,
     "the tall men turn and push him back with their elbows, Zacchaeus stumbles back, they look away coldly.", "Z"),
 (13, "Así", "Zacchaeus running fast down an empty side of the street holding up the hem of his long purple robe, people staring at him surprised. " + NOJ + NOGIRL,
     "Zacchaeus runs with his robe lifted, his head wrap bouncing, people turn their heads amazed.", "Z"),
 (14, "y", "Zacchaeus climbing up the thick trunk of a big sycamore tree, hugging the trunk, one sandal reaching for a low branch, determined face. " + NOJ,
     "Zacchaeus pulls himself up onto the low branch with effort, leaves shake, he grins.", "Z"),
 (15, "Un", "a big old sycamore fig tree with wide low thick branches and broad leaves beside a dusty road in Jericho, sunny sky, no people. " + NOJ + NOZ,
     "the leaves sway in the warm breeze, sunlight flickers, slow camera rise up the trunk.", "P"),
 (16, "Imagínalo", "funny scene: Zacchaeus hanging on a sycamore branch with arms and legs wrapped around it, his fine purple robe tangled, head wrap crooked, like a child. " + NOJ,
     "Zacchaeus wobbles on the branch, fixes his crooked head wrap, the branch bends, leaves fall.", "Z"),
 (17, "Entonces", "Jesus walking with a big crowd around him arriving right under the big sycamore tree on the dusty road, seen from above through the leaves. " + NOGIRL,
     "Jesus walks into view below the tree with the crowd, leaves frame the shot, slow push-down.", "JZ"),
 (19, "Miró", "low angle: Jesus looking up into the tree with a warm kind smile, sunlight shining through the leaves around him. " + NOGIRL,
     "Jesus raises his eyes to the tree and smiles warmly, sun rays shift through the leaves.", "J"),
 (20, "Zaqueo", "close-up of Zacchaeus among the leaves of the tree, totally surprised, eyes wide, mouth open, pointing at himself as if to say 'me?'. " + NOJ,
     "Zacchaeus' eyes widen in surprise and he points at himself, the leaves sway around him.", "Z"),
 (21, "Hoy", "Jesus standing under the tree holding out his open hand upward in a warm invitation, gentle smile, crowd behind him. " + NOGIRL,
     "Jesus holds out his hand and nods with a smile, his mantle moves in the breeze.", "JZ"),
 (22, "Nadie", "close-up of a group of townspeople with shocked faces, mouths open, hands on their heads in disbelief, in a sunny street. " + NOJ + NOZ + NOGIRL,
     "the townspeople gasp and look at each other in disbelief, one covers his mouth.", "P"),
 (23, "Y", "a group of religious men in long robes whispering and frowning, one pointing angrily toward the tree, in a crowded street. " + NOJ + NOZ + NOGIRL,
     "the men whisper to each other, shake their heads and point angrily, the crowd murmurs.", "P"),
 (24, "Zaqueo", "Zacchaeus jumping down from the sycamore tree full of joy, arms wide open, big happy smile, leaves flying around him. " + NOJ,
     "Zacchaeus jumps down from the branch, lands and laughs with joy, leaves fly around him.", "Z"),
 (25, "Y", "Zacchaeus standing in front of Jesus in the crowded street, one hand on his heart, speaking with emotion, Jesus listening with a gentle smile. " + NOGIRL,
     "Zacchaeus speaks with his hand on his heart, Jesus listens and nods gently, the crowd watches silently.", "JZ"),
 (26, "Señor", "Zacchaeus happily giving gold coins from his pouch into the hands of poor beggars and an old widow in a sunny street, their faces full of surprise and joy. " + NOJ + NOGIRL,
     "Zacchaeus pours coins into their open hands, the poor people smile in amazement.", "Z"),
 (27, "Y", "Zacchaeus handing four heavy coin bags to a surprised farmer, the same farmer from the tax table, other people watching amazed. " + NOJ + NOGIRL,
     "Zacchaeus places the bags into the farmer's arms one by one, the farmer's jaw drops.", "Z"),
 (28, "Y", ("reuse", JV + "23.mp4"), None, None),
 (29, "Zaqueo", "four white sheep standing in a row next to a single sheep, in a sunny field outside Jericho with palm trees, simple and clear. No people. " + NOJ + NOZ,
     "the four sheep bleat and move their heads, the single sheep looks at them, grass sways.", "P"),
 (30, "Nadie", "close-up of Zacchaeus with tears of joy looking up at Jesus, Jesus smiling back at him with deep kindness, warm golden light. " + NOGIRL,
     "Zacchaeus wipes a tear and smiles, Jesus smiles back warmly, the golden light grows.", "JZ"),
 (31, "Y", "Jesus with his hand on Zacchaeus' shoulder at the open door of Zacchaeus' big stone house, warm light coming from inside, both smiling. " + NOGIRL,
     "Jesus gently squeezes Zacchaeus' shoulder, they walk toward the warm open door together.", "JZ"),
 (32, "Porque", "Jesus walking on a rocky hill path at sunset carrying a small lost lamb on his shoulders, gentle smile, golden sky. " + NOZ,
     "Jesus walks forward carrying the lamb, the lamb looks around calmly, the sunset glows.", "J"),
 (33, "Y", ("reuse", AV + "28.mp4"), None, None),
 (34, "Así", "a lonely man in a simple tunic sitting alone on a stone step at dusk with his head down, the street empty, long shadows, a warm light starting to appear at the end of the street. " + NOJ + NOZ,
     "the man lifts his head slowly toward the warm light growing at the end of the street.", "P"),
 (35, "Jesús", ("reuse", AV + "30.mp4"), None, None),
 (36, "Y", "Jesus standing at a simple wooden house door at dusk, gently knocking, a warm lamp glowing in the small window, peaceful smile. " + NOZ,
     "Jesus knocks gently on the door and waits with a smile, the window light flickers warmly.", "J"),
 (37, "En", "a young woman in a simple blue and white veil in a humble stone room in Nazareth, startled, looking up at a glowing angel with white wings appearing in bright light. " + NOJ + NOZ + NOGIRL,
     "the angel appears in a burst of soft light, the young woman looks up surprised, light fills the room.", "P"),
 (38, "Suscríbete", ("reuse", MV + "32.mp4"), None, None),
]
