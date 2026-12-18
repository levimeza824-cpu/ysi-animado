# Escenas del ep09 (el avión en el río Hudson). Uso: python escenas.py <T_ficha_tripulacion> <P_ficha_pasajeros> -> escenas.json
import json, sys
T, P = sys.argv[1], sys.argv[2]
S = "acabde57-b9ec-40ec-9508-7b733fdff6ad"   # ep08 e35: avión sobre el río helado junto a la ciudad (estilo y lugar)
PRE = ("Vertical 9:16 frame in EXACTLY the same 2.5D style as the references: flat chibi cartoon characters with thick black outlines, "
       "dot eyes, rosy cheeks, inside a highly detailed cinematic 3D-rendered world with volumetric light, haze and rich colors. "
       "Setting: New York City, freezing winter afternoon, January 2009; a white passenger jet airliner with NO airline logos. "
       "Emotional rescue movie tone, respectful, no blood, no injuries, no fire, no dead bodies. Generic cartoon people, not real faces. "
       "No text, no letters, no logos, no numbers. Scene: ")
E = [
 ("Inside the airplane cabin, passengers look out of the small windows in shock, one engine outside is silent with a thin trail of grey smoke; tense.", [P, S]),
 ("A white passenger jet glides silently and low between the skyscrapers of Manhattan, its engines dark, a cold winter sky; dramatic wide shot.", [S]),
 ("Inside the cockpit, the grey-haired captain with a moustache holds the controls firmly, focused, the frozen river and the city ahead through the windshield.", [T, S]),
 ("The white passenger jet floats on the icy Hudson river, passengers standing on its wings in warm coats, the Manhattan skyline behind; mysterious and hopeful.", [P, S]),
 ("A dark room with a big airplane flight simulator cockpit glowing with screens, two pilots inside, mysterious blue light; no text on screens.", [T]),
 ("Snowy New York street in freezing winter, people in thick coats and scarves with visible breath, yellow taxis, skyscrapers; very cold day.", [P, S]),
 ("A snowy airport runway: the white passenger jet takes off into the cold grey-blue sky, the city skyline far away.", [S]),
 ("Inside the airplane cabin before takeoff, passengers buckle their seatbelts; a young mother in a red coat smiles at her 9-month-old baby in a yellow snowsuit.", [P]),
 ("Inside the cockpit, the calm grey-haired captain with a moustache and the bald first officer with glasses smile, ready for takeoff, sunlight.", [T]),
 ("The white passenger jet climbs over the frozen river and the city on a clear cold afternoon, everything normal and beautiful.", [S]),
 ("View through the cockpit windshield: a huge flock of big geese suddenly appears right in front of the airplane; the captain's eyes go wide.", [T, S]),
 ("Close outside shot: big geese fly into the airplane's jet engine, feathers everywhere, a puff of grey smoke, the engine stops spinning; no fire.", [S]),
 ("Inside the cabin, passengers smell something burning and look around worried, a faint grey haze in the air, the businessman holds his armrests.", [P]),
 ("Total silence: the white jet glides with both engines dead over the icy Hudson river and the city, wide lonely shot, cold light.", [S]),
 ("Inside the cockpit, the grey-haired captain with a moustache takes the controls and talks into his radio headset, calm but serious, warning lights glow.", [T]),
 ("An air traffic control tower room: a worried controller with a headset looks at radar screens, the airport outside the big windows.", [T]),
 ("Inside the cockpit, the captain looks out at the skyscrapers and the river, thinking fast, determined decision on his face.", [T, S]),
 ("In the control tower, the controller freezes in shock with his hand on his headset, other controllers turn around.", [T]),
 ("Passengers look through the small cabin windows at tall buildings getting closer and closer below the wing, frightened.", [P, S]),
 ("Inside the cockpit, the captain holds the handset microphone close to his mouth and speaks to the passengers, very serious.", [T]),
 ("Two flight attendants stand strapped in their seats and shout instructions, the passengers bend forward with their heads down in brace position.", [T, P]),
 ("Inside the cabin: the grandmother prays with folded hands, the young man types a message on his phone, the young mother hugs her baby tightly.", [P]),
 ("The white jet flies very low over the icy Hudson river with its nose slightly up, about to touch the water, the city on both sides.", [S]),
 ("The white jet touches the icy river with a huge splash of water spray, dramatic action shot.", [S]),
 ("The white jet floats calmly on the river after landing, ripples spreading, small ice pieces in the water, steam in the cold air.", [S]),
 ("Inside the back of the cabin, icy water starts to come in around the seats, passengers stand up and move toward the exits.", [P]),
 ("The airplane doors open, orange slides inflate, passengers in coats step carefully out onto the wings.", [P, S]),
 ("Wide shot: dozens of passengers stand on the two wings of the floating jet in the middle of the icy river, the Manhattan skyline behind them.", [P, S]),
 ("Several commuter ferry boats on the river turn and speed toward the floating airplane, white wakes behind them, city skyline.", [S]),
 ("The bearded ferry captain and his crew throw ropes and life vests and help passengers climb up a ladder onto the ferry, teamwork.", [P, S]),
 ("Inside the half-flooded empty cabin, the grey-haired captain with a moustache walks down the aisle checking every seat, water up to his knees.", [T]),
 ("The captain is the last one to leave the floating airplane, stepping onto an orange raft, the ferries around him.", [T, S]),
 ("On the warm ferry, rescued passengers wrapped in blankets hug and cry with joy, the young mother kisses her baby, the city behind; happy ending.", [P, S]),
 ("A flight simulator: inside the glowing cockpit, two pilots watch the screen where a runway is far away and unreachable, serious faces.", [T]),
 ("A big bright aviation museum hall with the white jet on display, families with children look at it amazed, warm light.", [P, S]),
 ("Teaser: a tiny Canadian town in autumn next to an airport full of dozens of big parked airliners without logos, kind townspeople carry food and blankets toward thousands of travelers; mysterious and warm.", [P]),
]
out = [{"index": i + 1, "params": {"model": "gpt_image_2_6", "quality": "high", "resolution": "1k", "aspect_ratio": "9:16", "use_case": "film_story",
        "medias": [{"value": m, "role": "image_references"} for m in refs], "prompt": PRE + p}} for i, (p, refs) in enumerate(E)]
json.dump(out, open("escenas.json", "w"), ensure_ascii=False, indent=0)
print(len(out))
