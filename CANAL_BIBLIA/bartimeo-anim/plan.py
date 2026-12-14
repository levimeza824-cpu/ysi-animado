# Planos de "Bartimeo": (id, palabra donde empieza, imagen | ("reuse", ruta), movimiento, refs)
# refs: J = Jesús (+mujer) 6048388b, B = Bartimeo (imagen del adelanto de nacimiento d4e57919)
REF = {"J": "6048388b-3148-482f-b4d3-9c5fa1f4eab7", "B": "d4e57919-b2b3-4285-9b88-a4f1fff746b0"}
STYLE = ("Polished flat 2D vector motion-graphics illustration, same style and same characters as the reference images "
         "(Jesus: long wavy brown hair, short beard, white tunic, deep red mantle; Bartimaeus: a blind beggar, middle-aged, messy curly "
         "gray-brown hair and beard, worn patched brown cloak over a torn beige tunic), ancient Jericho: warm sunny desert town with palm trees, "
         "sand-colored stone houses and a big stone city gate, dusty road, smooth gradients, soft glow, no outlines, no text, no letters, "
         "single image (not a comic, no panels), vertical 9:16 composition. ")
BLIND = "Bartimaeus has his eyes closed (he is blind). "
NOJ = "Jesus is NOT in this scene. "
NOB = "Bartimaeus is NOT in this scene. "
MOV = "2D flat vector animation, keep the exact illustration style and characters, smooth character animation. "
ZV = "../zaqueo-anim/vid/"
S = [
 (1, "Todos", ("reuse", "../nacimiento-anim/vid/33.mp4"), None, None),
 (2, "Ese", "close-up of Bartimaeus shouting with all his strength, hands cupped around his mouth, tears on his cheeks, dusty sunny road behind. " + BLIND + NOJ,
     "Bartimaeus shouts with all his strength, his chest heaves, tears run down, dust floats in the sunlight.", "B"),
 (3, "Pero", "wide view of the ancient city of Jericho in the sun: big stone city gate, palm trees, sand-colored houses, a dusty road leading out, travelers far away. " + NOJ + NOB,
     "slow camera push toward the city gate, palm leaves sway, tiny travelers walk on the road.", ""),
 (4, "Es", "a busy sunny street inside Jericho with market stalls, palm trees and a big old sycamore tree at the end of the street, people walking. " + NOJ + NOB,
     "people walk through the market, palm leaves sway, slow camera glide toward the big tree.", ""),
 (5, "Se", "Bartimaeus sitting on the ground at the side of the dusty road just outside the Jericho gate, wrapped in his patched brown cloak, a small clay bowl in front of him. " + BLIND + NOJ,
     "Bartimaeus sits quietly and lifts his face toward the sun, wind moves his cloak, slow push-in.", "B"),
 (6, "Cada", "the road leaving Jericho: travelers with donkeys and baskets walking past Bartimaeus sitting by the roadside holding out his clay bowl, palm trees. " + BLIND + NOJ,
     "travelers walk past without stopping, Bartimaeus holds out his bowl, dust rises from the road.", "B"),
 (7, "Su", "close-up of Bartimaeus' rough hands holding and folding his old patched brown cloak lovingly, warm sunlight. " + NOJ,
     "the hands fold the worn cloak softly and hold it close, warm light.", "B"),
 (8, "y", "close-up of the patched brown cloak spread on the dusty ground with a few small copper coins falling onto it, a passerby's hand dropping a coin. " + NOJ,
     "a coin falls and bounces on the cloak, another coin drops, dust sparkles.", "B"),
 (9, "Y", "portrait of Bartimaeus sitting alone by the road, sad and lonely, people's legs passing by out of focus, warm afternoon light. " + BLIND + NOJ,
     "Bartimaeus lowers his head sadly, blurry people pass by, slow push-in.", "B"),
 (10, "significa", "warm memory scene in soft golden sepia tones: a kind old father with a white beard holding the hand of a small boy in a humble courtyard in Jericho. " + NOJ + NOB,
     "the old father smiles and gently squeezes the boy's hand, soft golden light, slow push-in.", ""),
 (11, "Mucha", "people walking past Bartimaeus on the road without looking at him, a woman turns her face away, a rich man walks by with his nose up. " + BLIND + NOJ,
     "people walk past ignoring him, the rich man lifts his nose, Bartimaeus stays still.", "B"),
 (12, "Ese", ("reuse", ZV + "17.mp4"), None, None),
 (13, "Bartimeo", "Bartimaeus sitting by the road turning his head toward a noise, one hand behind his ear listening carefully, dust and crowd shadows nearby. " + BLIND + NOJ,
     "Bartimaeus turns his head and listens carefully, the shadows of a crowd move across the road.", "B"),
 (14, "Le", "a young man in a simple tunic leaning down to speak into the ear of Bartimaeus who sits by the road, pointing toward a crowd coming. " + BLIND + NOJ,
     "the young man leans down and whispers, pointing at the crowd, Bartimaeus' face lights up with hope.", "B"),
 (15, "Y", "Bartimaeus on his knees by the road shouting loudly toward a crowd, both arms raised, people turning around surprised. " + BLIND + NOJ,
     "Bartimaeus raises his arms and shouts, people in the crowd turn around surprised, dust rises.", "B"),
 (16, "La", "several people in the crowd frowning at Bartimaeus, one man pressing a finger to his lips to say be quiet, a woman waving her hand angrily. " + BLIND + NOJ,
     "the people frown and shush him, the man presses his finger to his lips, the woman waves angrily.", "B"),
 (17, "Lo", ("reuse", ZV + "23.mp4"), None, None),
 (18, "Pero", "Bartimaeus rising up from the ground, shouting even louder with his face toward the sky and arms stretched forward, his cloak slipping off a shoulder. " + BLIND + NOJ,
     "Bartimaeus rises up and shouts even louder, his cloak slips, the wind blows dust around him.", "B"),
 (19, "Y", "a big crowd walking along the dusty road out of Jericho, Jesus in the middle of the crowd with his disciples, palm trees, bright sun. " + NOB,
     "the crowd walks forward, Jesus walks calmly in the middle, slow camera follow.", "J"),
 (20, "Jesús", "close-up of Jesus stopping in the middle of the crowd, turning his head toward the side of the road with a kind attentive look. " + NOB,
     "Jesus stops walking and slowly turns his head, the crowd around him stops too.", "J"),
 (21, "Los", "two men from the crowd kindly helping Bartimaeus to stand up, smiling and pointing toward Jesus, on the dusty road. " + BLIND,
     "the two men help Bartimaeus up and smile, pointing forward, Bartimaeus stands with hope.", "JB"),
 (22, "Y", "Bartimaeus throwing his patched brown cloak high into the air, the cloak flying, joyful, people around surprised. " + BLIND + NOJ,
     "Bartimaeus throws the cloak into the air, it flies and falls behind him, people gasp.", "B"),
 (23, "dio", "Bartimaeus jumping up and hurrying forward with both arms stretched in front of him toward Jesus who waits in the crowd, sunny road. " + BLIND,
     "Bartimaeus hurries forward with his arms out, Jesus waits with open hands, the crowd parts.", "JB"),
 (24, "le", "Jesus and Bartimaeus face to face on the road, Jesus gently holding Bartimaeus' hands, warm sunlight, crowd softly behind. " + BLIND,
     "Jesus holds his hands and speaks gently, Bartimaeus answers with emotion, warm light.", "JB"),
 (25, "Jesús", "close-up of Jesus gently touching the closed eyes of Bartimaeus with his fingertips, soft golden light glowing from his hand. " + BLIND,
     "Jesus touches his eyes, a soft golden glow spreads, the light grows brighter.", "JB"),
 (26, "Y", "close-up of Bartimaeus with his eyes WIDE OPEN for the first time, amazed, tears of joy, bright golden light on his face, looking up. " + NOJ,
     "Bartimaeus opens his eyes wide, blinks in wonder, tears of joy shine, golden light.", "B"),
 (27, "desde", "Bartimaeus with open eyes, smiling, walking happily behind Jesus and the disciples on the road out of Jericho, palm trees, golden afternoon. ",
     "they walk forward on the road, Bartimaeus smiles and looks around amazed, camera follows.", "JB"),
 (28, "Bartimeo", "the old patched brown cloak lying alone in the dust on the empty road, footprints going away from it, warm sunset light. " + NOJ + NOB,
     "the wind moves the cloak softly, dust drifts over the footprints, slow push-in.", ""),
 (29, "Así", ("reuse", ZV + "34.mp4"), None, None),
 (30, "Jesús", ("reuse", ZV + "19.mp4"), None, None),
 (31, "Y", ("reuse", ZV + "15.mp4"), None, None),
 (32, "Zaqueo", ("reuse", ZV + "24.mp4"), None, None),
 (33, "En", "an old parchment scroll being unrolled on a wooden table next to a small oil lamp, warm light, nothing written legible. " + NOJ + NOB,
     "the scroll unrolls slowly, the lamp flame flickers, dust sparkles.", ""),
 (34, "En", ("reuse", "vid/26.mp4"), None, None),
 (35, "y", ("reuse", ZV + "30.mp4"), None, None),
 (36, "En", "a rock tomb cave closed with a huge round stone near the village of Bethany, two sisters weeping in front of it, mourners behind, olive trees. " + NOJ + NOB,
     "the sisters weep, a mourner comforts them, the wind moves the olive trees, slow push-in.", ""),
 (37, "Suscríbete", ("reuse", "../manto-anim/vid/32.mp4"), None, None),
]
