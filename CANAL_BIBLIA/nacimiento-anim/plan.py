# Planos de "La noche que nació Jesús": (id, palabra donde empieza, imagen | ("reuse", ruta), movimiento, refs)
# refs: M = lámina María + José + Gabriel (fd6bc153)
REF = {"M": "fd6bc153-86a1-4e47-8e2e-5ba607c19897"}
STYLE = ("Polished flat 2D vector motion-graphics illustration, same style and same characters as the reference sheet "
         "(Mary: very young woman, long dark wavy hair, white veil, blue mantle over a cream tunic; Joseph: young carpenter, short dark beard, "
         "curly dark hair, brown-and-beige tunic; the angel: youthful angel with curly brown hair, big white wings, glowing white robe "
         "with gold trim and gold sash), ancient Israel, Bethlehem: humble village of small stone houses on hills with olive trees, "
         "night scenes in deep blues with warm golden lantern light, never pitch black, "
         "smooth gradients, soft glow, no outlines, no text, no letters, single image (not a comic, no panels), vertical 9:16 composition. ")
SHEP = ("the three shepherds: an old shepherd with a long white beard and a brown wool cloak, a middle-aged shepherd with a black beard "
        "and a gray striped cloak, and a young shepherd boy with curly hair in a sand-colored tunic, all with wooden staffs. ")
BABY = "newborn baby Jesus wrapped in white swaddling cloths, "
NOG = "The angel is NOT in this scene. "
NOMJ = "Mary and Joseph are NOT in this scene. "
NOAN = "No ox, no donkey. "
MOV = "2D flat vector animation, keep the exact illustration style and characters, smooth character animation. "
JV = "../jose-anim/vid/"
MV = "../manto-anim/vid/"
S = [
 (1, "Esa", "inside a humble stone stable at night lit by a warm lantern, Mary and Joseph kneeling beside a simple wooden manger full of straw where the " + BABY + "lies glowing softly. " + NOG + NOAN,
     "Mary gently touches the baby, Joseph smiles, the lantern flickers, soft golden glow pulses, slow push-in.", "M"),
 (2, "Los", "on a dark hillside at night, " + SHEP + "sitting around a small campfire with sheep sleeping around them, they look up surprised. " + NOG + NOMJ,
     "the fire crackles, the shepherds slowly raise their heads in surprise, sheep stir.", "M"),
 (3, "Quédate", "the little town of Bethlehem at night seen from a hill: small stone houses with tiny lit windows, a very bright star above, deep blue sky. No people. " + NOG + NOMJ,
     "the star twinkles and glows brighter, windows flicker, slow camera rise.", "M"),
 (4, "José", ("reuse", JV + "24.mp4"), None, None),
 (5, "Belén", ("reuse", JV + "28.mp4"), None, None),
 (6, "Así", ("reuse", JV + "32.mp4"), None, None),
 (7, "Y", "inside the humble stable at night, Mary sitting on straw holding the " + BABY + "with tender love, Joseph kneeling beside her with one hand on her shoulder, warm lantern light. " + NOG + NOAN,
     "Mary rocks the baby gently and smiles, Joseph leans closer with tears of joy, lantern light flickers.", "M"),
 (8, "Lo", "close-up of Mary's hands carefully wrapping the newborn baby in white swaddling cloths, warm lantern light, straw around. " + NOG,
     "Mary's hands wrap the cloth softly around the baby, the baby yawns, warm light.", "M"),
 (9, "Un", "close-up of a rough wooden feeding trough full of straw inside a stable, the " + BABY + "sleeping in it, a small lamb peeking from the side. " + NOG + NOMJ + NOAN,
     "the baby sleeps peacefully, the little lamb sniffs the straw, dust sparkles in the lantern light.", "M"),
 (10, "Y", "a small clay oven in a Bethlehem village at dawn with round golden loaves of bread on a wooden board, a woman's hands taking bread out. " + NOG + NOMJ,
     "warm steam rises from the fresh bread, the oven glows, hands lift a loaf.", "M"),
 (11, "El", ("reuse", "../jairo-anim/vid/34.mp4"), None, None),
 (12, "Esa", "wide view of a field outside Bethlehem at night, " + SHEP + "guarding a flock of sheep under a starry sky, a small fire, Bethlehem lights far away. " + NOG + NOMJ,
     "the sheep graze slowly, the shepherds watch the flock, stars twinkle, slow pan.", "M"),
 (13, "Era", "the young shepherd boy and the old shepherd carrying a lost sheep over rocky thorny ground at night, tired and dusty, cloaks torn. " + NOG + NOMJ,
     "they climb the rocks with effort, the old shepherd wipes his brow, wind blows their cloaks.", "M"),
 (14, "Muchos", "in a village street at dusk, well-dressed townspeople turning away and frowning at the dusty middle-aged shepherd with a black beard and gray striped cloak who walks by holding his staff. " + NOG + NOMJ,
     "the townspeople turn their backs and whisper, the shepherd lowers his head and keeps walking.", "M"),
 (15, "De", "on the dark hillside, the angel suddenly appearing in the sky in a huge burst of golden light above " + SHEP + "light flooding the field and the sheep. " + NOMJ,
     "a burst of golden light explodes in the sky, the angel appears with wings spreading, light washes over the field.", "M"),
 (16, "Tuvieron", "close-up of " + SHEP + "terrified, falling back on the grass and covering their eyes from the bright golden light, sheep running. " + NOMJ,
     "the shepherds fall back and shield their eyes, the boy hides behind the old man, sheep scatter.", "M"),
 (17, "Pero", "the angel floating above the field at night with a warm kind smile, raising one hand in a calming gesture, golden light, the shepherds small below. " + NOMJ,
     "the angel smiles and gently raises his hand, his wings move slowly, sparkles fall.", "M"),
 (18, "hoy", "the angel pointing toward the little town of Bethlehem in the distance, a trail of golden sparkles flying toward one small stable, the shepherds looking that way. " + NOMJ,
     "the angel points, a trail of golden sparkles flies across the night toward the stable, the shepherds turn their heads.", "M"),
 (19, "Lo", "a glowing vision in the night sky: the " + BABY + "lying in a wooden manger of straw, surrounded by soft golden light and stars. " + NOAN,
     "the vision glows and slowly comes closer, stars sparkle around it.", "M"),
 (20, "Y", "the whole night sky over the hills filled with dozens of shining angels with white wings appearing among the stars, golden light. " + NOMJ,
     "more and more angels appear across the sky, glowing, the stars shine brighter, slow camera rise.", "M"),
 (21, "Gloria", "a choir of shining angels singing with joy in the night sky above the hills of Bethlehem, " + SHEP + "below looking up amazed with open mouths. " + NOMJ,
     "the angels sing and raise their arms, golden light ripples across the sky, the shepherds stare in awe.", "M"),
 (22, "Los", SHEP + "jumping up with excited faces, grabbing their staffs and leaving the sheep behind, on the hillside at night. " + NOG + NOMJ,
     "the shepherds jump to their feet, grab their staffs and start to run, the sheep look at them.", "M"),
 (23, "Dejaron", SHEP + "running down a hill path at night toward the little town of Bethlehem, a bright star above, cloaks flying. " + NOG + NOMJ,
     "the shepherds run fast down the path, cloaks flapping, the boy runs ahead, camera follows.", "M"),
 (24, "Y", "the stable doorway at night: " + SHEP + "kneeling in wonder in front of Mary and Joseph and the " + BABY + "in the manger, warm lantern light. " + NOG + NOAN,
     "the shepherds kneel slowly and take off their head coverings, Mary smiles at them, the baby moves.", "M"),
 (25, "Después", SHEP + "in a village street at dawn joyfully telling the amazed villagers what they saw, arms raised, people gathering around. " + NOG + NOMJ,
     "the shepherds talk excitedly and raise their arms, villagers gather and gasp, morning light grows.", "M"),
 (26, "no", "a grand Roman palace hall with marble columns and a golden throne at night, empty and silent, cold blue light. No people. " + NOG + NOMJ,
     "slow camera glide through the empty marble hall, curtains move slightly, cold light.", "M"),
 (27, "Se", "close-up of the old shepherd's rough wrinkled hands gently holding a small white lamb, warm golden light falling on them. " + NOG + NOMJ,
     "the old hands stroke the lamb gently, the lamb nuzzles, golden light grows.", "M"),
 (28, "Así", ("reuse", "../zaqueo-anim/vid/34.mp4"), None, None),
 (29, "recuerda", "close-up of the young shepherd boy kneeling right in front of the manger with shining eyes, the " + BABY + "smiling, Mary watching kindly. " + NOG + NOAN,
     "the boy leans closer with a big smile, the baby reaches out a tiny hand, warm light.", "M"),
 (30, "Y", "an old monk painting a colorful nativity scene on a wooden panel by candlelight in a stone room, the painting shows a stable with an ox and a donkey. " + NOG + NOMJ,
     "the monk paints carefully with a brush, the candle flickers, the painting glows.", "M"),
 (31, "Tampoco", ("reuse", JV + "29.mp4"), None, None),
 (32, "Esos", "an old wise grandmother telling the Christmas story to children around a fireplace at night in a simple stone house, children listening amazed. " + NOG + NOMJ,
     "the grandmother gestures as she tells the story, the children lean in, the fire crackles.", "M"),
 (33, "En", "a blind beggar with a ragged brown cloak sitting at the dusty roadside outside the gates of Jericho, shouting with his hands around his mouth, palm trees, crowd passing. " + NOG + NOMJ,
     "the blind man shouts loudly, people in the crowd turn and frown at him, dust blows.", "M"),
 (34, "Suscríbete", ("reuse", MV + "32.mp4"), None, None),
]
