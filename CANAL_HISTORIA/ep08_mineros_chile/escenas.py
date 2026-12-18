# Escenas del ep08 (33 mineros de Chile). Uso: python escenas.py <M_ficha_mineros> <F_ficha_familias> -> escenas.json
import json, sys
M, F = sys.argv[1], sys.argv[2]
S = "5b564e7c-e536-454b-9584-94b8d8ea4677"   # ep07 e35: mineros en el túnel (estilo)
PRE = ("Vertical 9:16 frame in EXACTLY the same 2.5D style as the references: flat chibi cartoon characters with thick black outlines, "
       "dot eyes, rosy cheeks, inside a highly detailed cinematic 3D-rendered world with volumetric light, haze and rich colors. "
       "Setting: San José copper-gold mine in the Atacama desert, Chile, 2010. Emotional rescue movie tone, respectful, "
       "no blood, no injuries, no dead bodies, no violence. Generic cartoon people, not real faces. No text, no letters, no logos, no numbers. Scene: ")
E = [
 ("Deep underground in a small rocky refuge lit by one helmet lamp, a group of tired miners in orange and blue overalls sit close together around a single small box of food; scared but together.", [M, S]),
 ("A dark mine tunnel completely blocked by a gigantic rock wall, dust floating in a weak light beam; no people.", [S]),
 ("Night in the desert at the mine entrance: worried families with candles and flashlights look toward the dark mountain.", [F]),
 ("Sunny Atacama desert at the mine entrance: a group of smiling miners with yellow helmets and headlamps pose together before work, their boss with a moustache in the center.", [M]),
 ("Close-up of rough miner hands holding a small folded paper note with red ink marks (unreadable), dramatic warm light; mysterious.", [M, S]),
 ("Night at the mine: a narrow metal rescue capsule painted white, red and blue rises out of a hole in the ground under bright spotlights, mysterious silhouette inside.", [F]),
 ("Beautiful aerial view of the dry Atacama desert, brown mountains, a small mine entrance in the hillside and a dirt road, bright sunny day.", [S]),
 ("Inside the mountain, pickup trucks with headlights drive down a spiral rock tunnel, miners riding in the back.", [M, S]),
 ("Miners work normally deep in a rocky tunnel with drills and helmet lamps, dusty light beams.", [M, S]),
 ("The rock ceiling of the mine tunnel cracks, dust and small stones fall, the miners look up in alarm.", [M, S]),
 ("A gigantic block of rock collapses inside the mountain and fills the tunnel, a huge cloud of dust; no people.", [S]),
 ("The miners run through a dusty dark tunnel toward a small refuge door, helmet lamps bouncing.", [M, S]),
 ("A tiny underground refuge room: a metal table, two benches, a few cardboard boxes of emergency food, the miners enter worried.", [M, S]),
 ("The calm boss with a moustache carefully divides a small can of tuna with a spoon into tiny portions on metal plates, the miners watch in silence.", [M, S]),
 ("Close-up on a metal table: two tiny spoonfuls of tuna on a plate, a small cup with a sip of milk and half a cookie, under a helmet lamp; no people.", [S]),
 ("A miner drinks water from the tank of a big mining machine with a cup and makes a disgusted face, others watch.", [M, S]),
 ("The desert next to the mine: families arrive and set up colorful tents with Chilean flags and photos of their loved ones, a camp called Hope.", [F]),
 ("Night in the Atacama desert: several tall drilling rigs with bright lights work at the same time, rescuers in helmets, dust.", [F]),
 ("Rescue engineers in helmets look disappointed at a long drill pipe pulled out of the ground, empty; sunset.", [F]),
 ("Deep in the dark refuge, the weak miners with grown beards sit silently, very tired, one helmet lamp; long wait.", [M, S]),
 ("Night in the family camp: mothers, children and a grandmother pray together with candles, Chilean flags, stars above the desert.", [F]),
 ("Inside the refuge, a drill bit suddenly breaks through the rock ceiling with dust, the miners stare up amazed and start to smile.", [M, S]),
 ("The happy miners hit the drill pipe with hammers to make noise and tie letters to it with tape, celebrating.", [M, S]),
 ("On the surface, rescuers pull out the drill and find a small paper note tied to it, everyone gasps in surprise.", [F]),
 ("A huge crowd at the camp cries with joy, hugging and waving Chilean flags, sunny day.", [F]),
 ("Rescuers lower a long narrow tube with food, water bottles and letters into a small hole in the ground.", [F]),
 ("In the refuge, a young miner watches a small screen showing a newborn baby girl, tears of joy, his friends smile around him.", [M, S]),
 ("At the rescue camp, rescuers proudly show a tall narrow rescue capsule painted white, red and blue next to a winch tower.", [F]),
 ("Night: a gigantic crowd and many TV cameras watch big screens at the rescue site, excited, bright lights.", [F]),
 ("Night under bright spotlights: the narrow rescue capsule rises out of the hole with a smiling miner inside wearing sunglasses, waving; the crowd cheers.", [M, F]),
 ("Deep in the mine tunnel, the boss with a moustache stands alone, the last one, calmly watching the rescue capsule come down for him.", [M, S]),
 ("At the surface, the boss with a moustache shakes hands with a generic man in a dark suit and red rescue jacket, crowd and Chilean flags behind; proud moment.", [M, F]),
 ("Sunrise in the desert: the miners hug their families, tears of joy, Chilean flags, balloons, confetti.", [M, F]),
 ("A miner sits alone in total darkness in the refuge with an empty plate, only his helmet lamp lit; thoughtful, emotional.", [M, S]),
 ("Teaser: a big passenger airplane without logos glides very low over an icy river next to a huge city skyline on a cold winter day, a flock of birds; tense and mysterious.", [S]),
]
out = [{"index": i + 1, "params": {"model": "gpt_image_2_6", "quality": "high", "resolution": "1k", "aspect_ratio": "9:16", "use_case": "film_story",
        "medias": [{"value": m, "role": "image_references"} for m in refs], "prompt": PRE + p}} for i, (p, refs) in enumerate(E)]
json.dump(out, open("escenas.json", "w"), ensure_ascii=False, indent=0)
print(len(out))
