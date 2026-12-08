# Planos de "La Anunciación": (id, palabra donde empieza, imagen | ("reuse", ruta), movimiento, refs)
# refs: M = lámina María + José + Gabriel (fd6bc153), A = lámina Zacarías + Isabel (517e57f4)
REF = {"M": "fd6bc153-86a1-4e47-8e2e-5ba607c19897", "A": "517e57f4-fba7-4977-acff-d0c86eeff96a"}
STYLE = ("Polished flat 2D vector motion-graphics illustration, same style and same characters as the reference sheets "
         "(Mary: very young woman, long dark wavy hair, white veil, blue mantle over a cream tunic; Joseph: young carpenter, short dark beard, "
         "curly dark hair, brown-and-beige tunic, leather tool belt; Gabriel: youthful angel with curly brown hair, big white wings, glowing white robe "
         "with gold trim and gold sash; Zechariah: old priest with long white beard, white robe, blue-and-gold sash, white turban; Elizabeth: "
         "elderly woman with gray hair, green-and-beige veil), ancient Nazareth: tiny humble village of small stone houses on green hills with olive trees, "
         "smooth gradients, soft glow, no outlines, no text, single image (not a comic, no panels), vertical 9:16 composition. ")
NOG = "The angel is NOT in this scene. "
NOM = "Mary is NOT in this scene. "
MOV = "2D flat vector animation, keep the exact illustration style and characters, smooth character animation. "
ZV = "../zaqueo-anim/vid/"
MV = "../manto-anim/vid/"
S = [
 (1, "Un", "inside a humble stone house, the angel Gabriel appearing in a burst of golden light, Mary turning around surprised, dropping a clay cup.",
     "golden light bursts into the room, Gabriel appears with wings opening, Mary turns and drops the cup in surprise, slow push-in.", "M"),
 (2, "y", "close-up of Mary's worried face, hands over her mouth, eyes wide, warm golden light from the side. " + NOG,
     "Mary slowly lowers her hands, her eyes fill with worry, the light flickers on her face, slow push-in.", "M"),
 (4, "Vivía", "wide view of the tiny village of Nazareth on a green hill: a handful of small stone houses, olive trees, sheep, morning sky, no close-up people. " + NOG,
     "slow aerial push-in over the tiny village, smoke rises from a chimney, sheep graze, clouds drift.", "M"),
 (6, "María", "Mary at the village well drawing water with a rope, other village girls chatting nearby, sunny morning. " + NOG,
     "Mary pulls up the bucket from the well and smiles at the other girls, water splashes, slow push-in.", "M"),
 (7, "con", "Joseph in his small carpentry workshop planing a wooden plank, wood shavings flying, looking up and smiling at Mary standing at the door. " + NOG,
     "Joseph planes the wood, shavings curl and fly, he looks up and smiles shyly at Mary, she smiles back.", "M"),
 (8, "En", "betrothal blessing: Mary and Joseph standing side by side in a courtyard, an old village elder blessing them with raised hands, both families smiling. " + NOG,
     "the elder raises his hands in blessing, Mary and Joseph look at each other shyly, the families clap softly.", "M"),
 (9, "solo", "village women preparing a wedding feast: hanging flowers and oil lamps, baskets of bread and grapes, Mary laughing with them. " + NOG,
     "the women hang flowers and lamps, Mary laughs and arranges grapes, lamps sway, festive mood.", "M"),
 (11, "apareció", ("reuse", ZV + "37.mp4"), None, None),
 (13, "el", "inside the golden temple in Jerusalem, old priest Zechariah at a small golden incense altar, smoke rising, the angel Gabriel appearing beside the altar in light. " + NOM,
     "incense smoke rises, light appears beside the altar, Zechariah turns and steps back startled.", "AM"),
 (14, "Y", "Gabriel standing in Mary's humble house bowing gently with one hand extended toward Mary, Mary kneeling on the floor looking up at him.",
     "Gabriel bows gently and extends his hand, Mary looks up amazed, golden light rays move.", "M"),
 (16, "No", "close-up of Mary looking down at her simple worn hands and plain clothes, confused and humble. " + NOG,
     "Mary looks at her hands and shakes her head slightly, confused, soft light on her face.", "M"),
 (17, "No", "Gabriel kneeling down to Mary's level with a kind reassuring smile, his hand gently raised, Mary calming down.",
     "Gabriel kneels and smiles kindly, Mary's shoulders relax and she slowly lowers her hand from her chest.", "M"),
 (18, "Vas", "Gabriel pointing up toward heaven while soft sparkling light falls around Mary, Mary listening amazed with hands together.",
     "Gabriel points upward, sparkles fall around Mary like gentle snow, she looks up in wonder.", "M"),
 (19, "Será", "a majestic vision in the sky above the Judean hills at dawn: a radiant golden crown of light among clouds and a bright star, no people.",
     "the golden crown of light shines brighter, clouds part, the star twinkles, slow push-in.", "M"),
 (20, "Pero", "Mary sitting down slowly on a stool, her smile fading into worry, looking at the floor, the room light dimming. " + NOG,
     "Mary sits down slowly, her smile fades, she holds her veil, the light dims, slow push-in.", "M"),
 (21, "Un", "village women at the well whispering to each other and frowning, while Mary walks by in the background with her head down. " + NOG,
     "the women whisper and cover their mouths, Mary walks past with her head lowered.", "M"),
 (23, "y", "three stern old village elders at the town gate holding a scroll of the law, serious faces, no violence. " + NOG + NOM,
     "the elders unroll the scroll and look up sternly, wind moves their robes.", "M"),
 (24, "Entonces", "Mary looking up at Gabriel with open hands, asking a question with a curious sincere face, Gabriel listening kindly.",
     "Mary opens her hands and asks, Gabriel tilts his head kindly and listens.", "M"),
 (25, "Y", "inside the temple, old priest Zechariah raising one hand in doubt with a skeptical frown, the angel Gabriel in light looking serious. " + NOM,
     "Zechariah frowns and raises his hand doubtfully, Gabriel's light grows serious and bright.", "AM"),
 (26, "y", "outside the temple, old priest Zechariah trying to speak to a crowd of people but no sound comes, gesturing with his hands, people confused. " + NOG + NOM,
     "Zechariah opens his mouth and gestures but cannot speak, the people look at each other puzzled.", "A"),
 (27, "María", "Mary sitting calmly and attentively listening, eyes focused and peaceful, Gabriel speaking to her gently.",
     "Mary listens attentively and nods slowly, Gabriel speaks gently, warm light.", "M"),
 (28, "Gabriel", "a soft column of white light with a glowing dove shape descending from above over Mary, Gabriel smiling beside her.",
     "the soft white light descends slowly over Mary with a glowing dove shape, sparkles float, Mary looks up in awe.", "M"),
 (29, "Y", "elderly Elizabeth in her house with both hands on her pregnant belly, laughing with joy, warm afternoon light. " + NOG + NOM,
     "Elizabeth gently rubs her belly and laughs with joy, tears of happiness, slow push-in.", "A"),
 (30, "Porque", "Gabriel with arms wide open as golden light fills the whole humble room, Mary looking up amazed.",
     "Gabriel opens his arms wide and golden light floods the room, Mary's face lights up.", "M"),
 (32, "Sabía", "Mary looking out of a small window at the village, seeing Joseph's workshop in the distance, thoughtful and worried. " + NOG,
     "Mary looks out the window toward the workshop, a breeze moves the curtain, she sighs.", "M"),
 (33, "Y", "Mary kneeling with her head bowed and hands on her chest saying yes, Gabriel smiling above her in golden light, feathers floating.",
     "Mary bows her head and smiles peacefully, Gabriel smiles, golden feathers float down.", "M"),
 (34, "Y", "night sky over the little town of Bethlehem with one very bright star shining above it, soft blue night, no people.",
     "the bright star twinkles and sends soft rays of light over the sleeping town, slow push-in.", "M"),
 (35, "Así", "Mary walking out on a hill path at sunrise, smiling with hope, golden sky, olive trees, a white feather floating near her. " + NOG,
     "Mary walks forward smiling at the sunrise, the white feather floats past her, the sky glows.", "M"),
 (36, "necesitas", "close-up of Mary smiling peacefully at the sunrise, eyes shining with trust. " + NOG,
     "Mary smiles and closes her eyes peacefully, warm sunlight grows, slow push-in.", "M"),
 (37, "En", "Joseph at night in his workshop, standing worried with a lamp in his hand, looking toward Mary at the doorway, tense and dramatic. " + NOG,
     "Joseph raises the lamp and his face turns worried, Mary stands silently at the door, the flame flickers.", "M"),
 (38, "Suscríbete", ("reuse", MV + "32.mp4"), None, None),
]
