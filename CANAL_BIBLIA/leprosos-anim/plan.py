# Planos de "Los diez leprosos": (id, palabra donde empieza, imagen | ("reuse", ruta), movimiento, refs)
# refs: J = Jesús, P/G = discípulos, X = los diez leprosos (samaritana-anim img 35)
REF = {"J": "6048388b-3148-482f-b4d3-9c5fa1f4eab7", "P": "45f3ac71-fd1d-42e0-9c5e-874d621dd7bb",
       "G": "7568cb0d-872b-41f9-8bd8-c1bf8bc43048", "X": "e8802be5-26c1-4cb4-9494-8df388184797"}
STYLE = ("Polished flat 2D vector motion-graphics illustration, same style and same characters as the reference images "
         "(Jesus: long wavy brown hair, short beard, white tunic, deep red mantle; "
         "the lepers: thin men in ragged gray clothes with bandaged hands; "
         "the grateful man: about 35, short dark beard, thin kind face, when healed he wears a simple brown tunic and an olive-green headcloth), "
         "ancient border land between Samaria and Galilee: dry golden hills, dusty roads, a small village of stone houses, "
         "warm light, smooth gradients, soft glow, no outlines, no text, no letters, single image (not a comic, no panels), vertical 9:16 composition. ")
NOJ = "Jesus is NOT in this scene. "
MOV = "2D flat vector animation, keep the exact illustration style and characters, smooth character animation. "
SV = "../samaritana-anim/vid/"
S = [
 (1, "Diez", "ten men on a dusty road jumping with joy and looking amazed at their clean healthy hands, torn gray bandages falling to the ground, golden light. " + NOJ,
     "the men jump with joy and look at their clean hands, the bandages fall, golden light sparkles.", "X"),
 (2, "Pero", "on a dusty road nine happy healed men running away toward the city, while one man, the grateful man, turns around alone and runs back the other way. " + NOJ,
     "nine men run away toward the city, one man stops, turns around and runs back alone.", "X"),
 (3, "Pero", "close-up of the grateful healed man looking back over his shoulder with a mysterious look, half of his face in shadow, olive-green headcloth. " + NOJ,
     "he slowly turns his head over his shoulder with a mysterious look, the shadow moves on his face.", "X"),
 (4, "Jesús", ("reuse", "../jairo-anim/vid/13.mp4"), None, None),
 (5, "Al", ("reuse", SV + "35.mp4"), None, None),
 (6, "En", "close-up of a leper's bandaged hands and ragged gray sleeves, trembling, the man's sad eyes looking at them, gray light. " + NOJ,
     "the bandaged hands tremble, he looks at them sadly, a dry wind moves the rags.", "X"),
 (7, "Te", "a leper in gray rags standing alone outside the village wall, looking from far away at his wife and little son at the door of their house, sad. " + NOJ,
     "the leper raises a hand toward his family, the wife covers her mouth crying, the boy waves, the wind blows.", "X"),
 (8, "y", "a leper in gray rags on a village road shouting with a hand by his mouth, and villagers running away covering their faces, a mother pulling her child away. " + NOJ,
     "the leper shouts a warning, the villagers run away covering their faces, dust rises.", "X"),
 (9, "Por", "on a hillside far from the road, ten lepers in gray rags raising their arms and shouting toward Jesus and his disciples walking on the road below. ",
     "the ten lepers raise their arms and shout, Jesus and the disciples stop on the road and turn their heads.", "JX"),
 (10, "Jesús", "close-up of a leper in gray rags shouting with tears in his eyes and his bandaged hands raised, begging for mercy. " + NOJ,
     "he shouts and begs with raised bandaged hands, tears run down his face.", "X"),
 (11, "Jesús", "Jesus on the road looking with compassion at the lepers far away and pointing gently toward the city on the hill, his disciples beside him. ",
     "Jesus looks with compassion and points slowly toward the city, the disciples look at each other.", "JPG"),
 (12, "ojo", "inside the temple court, a Jewish priest in a white robe and turban carefully inspecting a man's arm, serious. " + NOJ,
     "the priest turns the man's arm and looks closely, then nods slowly.", ""),
 (13, "declarar", "the priest raising his hand to declare a man clean, and the man running to hug his wife and children who wait with open arms. " + NOJ,
     "the priest raises his hand, the man runs and hugs his family, they cry with joy.", ""),
 (14, "Pero", "the ten lepers looking worried at their still bandaged sick hands, then looking at each other, doubting. " + NOJ,
     "they look at their sick hands and then at each other, worried and unsure.", "X"),
 (15, "Jesús", ("reuse", "vid/11.mp4"), None, None),
 (16, "Y", "the ten lepers in gray rags walking together down a long dusty road toward the city on the hill, trusting. " + NOJ,
     "the ten men walk down the road together toward the city, dust rises behind them.", "X"),
 (17, "Y", "a magical moment on the road: a wave of golden light passing over the walking lepers, bandages falling, their skin becoming clean. " + NOJ,
     "a wave of golden light passes over them, the bandages fall and the skin becomes clean, they stop amazed.", "X"),
 (18, "Los", ("reuse", "vid/1.mp4"), None, None),
 (19, "Correr", "a healed man running into his house and hugging his wife and children tightly after years apart, all crying with joy. " + NOJ,
     "he runs in and hugs his family tightly, they cry with joy, the children jump.", ""),
 (20, "Pero", "the grateful healed man stopping in the middle of the road and looking at his clean hands, while the other men run far ahead. " + NOJ,
     "he stops and looks at his clean hands, the others keep running away, he looks back.", "X"),
 (21, "Regresó", "the grateful healed man kneeling at the feet of Jesus on the road with his arms raised, praising God with joy and tears, the disciples watching. ",
     "he kneels at Jesus' feet raising his arms and praising God, Jesus smiles, the disciples watch.", "JPG"),
 (22, "preguntó", "Jesus looking down the empty road with a sad question on his face, the disciples looking around, only the one healed man kneeling. ",
     "Jesus looks down the empty road, the disciples look around and shrug, the wind blows.", "JPG"),
 (23, "Y", "Jesus lifting the grateful man up by the hands with a warm smile, golden light around them. ",
     "Jesus lifts him up by the hands and smiles, the man smiles with tears, the light glows.", "J"),
 (24, "Los", ("reuse", "vid/2.mp4"), None, None),
 (25, "Pedirle", "an old man kneeling and praying with his hands together in a simple home at night, a small oil lamp, peaceful. " + NOJ,
     "he prays with closed eyes, the lamp flame flickers, a soft glow fills the room.", ""),
 (26, "Hoy", ("reuse", SV + "29.mp4"), None, None),
 (27, "Y", "the grateful healed man with his olive-green Samaritan headcloth, and the nine other healed men looking at him with disdain and pointing, a surprise. " + NOJ,
     "the nine men point at him with disdain, he lowers his head, then lifts it with dignity.", "X"),
 (28, "Un", ("reuse", SV + "7.mp4"), None, None),
 (29, "Los", "the nine healed men walking away through the city gate without looking back, laughing and talking. " + NOJ,
     "the nine men walk through the city gate laughing, none of them looks back.", "X"),
 (30, "Y", ("reuse", "vid/21.mp4"), None, None),
 (31, "En", "the disciples Peter and John pushing away mothers with little children who want to come near Jesus, and Jesus behind them frowning, upset. ",
     "the disciples push the mothers away, the children look sad, Jesus frowns and raises his hand to stop them.", "JPG"),
 (32, "Suscríbete", ("reuse", "../manto-anim/vid/32.mp4"), None, None),
]
