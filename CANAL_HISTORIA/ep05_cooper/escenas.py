# Escenas del ep05 (D. B. Cooper). Uso: python escenas.py <C_ficha_cooper_azafata> <P_ficha_piloto_fbi_brian>  -> escenas.json
import json, sys, os
C, P = sys.argv[1], sys.argv[2]
S = "cc521cab-20c3-4d7f-bb7f-3bb405ba1175"   # ep04 e36: avión y paracaídas de noche (estilo exterior)
PRE = ("Vertical 9:16 frame in EXACTLY the same 2.5D style as the references: flat chibi cartoon characters with thick black outlines, "
       "dot eyes, rosy cheeks, inside a highly detailed cinematic 3D-rendered world with volumetric light, haze and rich colors. "
       "Setting: USA, November 1971, a Boeing 727 airliner flight from Portland to Seattle, rainy night. Suspenseful mystery movie tone, "
       "no blood, no violence, no explosions. No text, no letters, no logos, no numbers. Scene: ")
E = [
 ("Night airliner cabin, 1970s seats: in the very last row sits Dan Cooper (dark suit, black tie, sunglasses) with a brown briefcase on his lap, calm; passengers in front read magazines, unaware.", [C]),
 ("The flight attendant smiles politely and slips a small folded note into her handbag without reading it, in the plane's rear galley.", [C]),
 ("Close-up: a canvas bag stuffed with bundles of old green twenty-dollar bills on an airplane seat, dim cabin light.", [C]),
 ("Exterior night: a 1970s jet airliner flying through rain clouds with its rear tail staircase lowered open, rain streaks, lightning far away.", [S]),
 ("Exterior night storm: Dan Cooper in his dark suit jumps from the lowered rear staircase of the jet into the dark rain, parachute pack on his back, money bag tied to his waist.", [C, S]),
 ("Mysterious silhouette of Dan Cooper in a dark suit standing alone among tall pine trees in heavy rain at night, seen from behind; unknown fate.", [C]),
 ("Sunny riverbank sand: small child's hands dig up old rotten bundles of twenty-dollar bills; river in the background.", [P]),
 ("Portland airport terminal 1971 at night, rain on big windows, autumn Thanksgiving decorations, travelers with suitcases, a jet waiting outside.", [C]),
 ("Dan Cooper at the airline ticket counter calmly paying for a ticket in cash, the clerk smiles, briefcase in his other hand.", [C]),
 ("Inside the cabin, Dan Cooper in the last row orders a drink from the smiling flight attendant, a glass of whisky on his tray.", [C]),
 ("Exterior: the 1970s jet airliner takes off from a wet runway at night, runway lights, spray of rain water, city lights behind.", [S]),
 ("Close-up: Dan Cooper's hand calmly passes a small folded white note to the flight attendant sitting in the jump seat next to him.", [C]),
 ("Dan Cooper leans toward the flight attendant and whispers; her eyes go wide in shock, she freezes; dramatic rim light.", [C]),
 ("Close-up: Dan Cooper opens his brown briefcase slightly: inside, tangled colored wires and several red cylinders and a battery; the flight attendant gasps. No explosion.", [C]),
 ("On a dark rainy airport tarmac: a canvas money bag and four parachute packs placed on a cart under floodlights, next to the jet's front stairs.", [S]),
 ("Exterior night: the jet airliner circles slowly above the glittering lights of Seattle city in the rain, seen from above.", [S]),
 ("Cabin: relaxed passengers read magazines and sleep, totally unaware; at the back, Dan Cooper sits calmly smoking with sunglasses on.", [C]),
 ("Rainy tarmac at night: passengers walk down the jet's front stairs to freedom while a man carries the money bag and parachutes toward the plane; floodlights.", [C, S]),
 ("1971 FBI office: agents photograph thousands of twenty-dollar bills one by one with a big old camera on a stand, piles of money on tables.", [P]),
 ("Cockpit at night: the airline pilot listens to the intercom, worried, gripping the controls, glowing analog instruments.", [P]),
 ("Exterior night: the jet flies low and slow over endless dark pine forests and mountains, landing gear down and rear staircase open, rain.", [S]),
 ("Empty rear cabin at night: Dan Cooper alone, ties the money bag to his body and straps on a parachute; the cockpit door far away is closed; red light.", [C]),
 ("Exterior: wild night storm over dark forested mountains and a river, rain and wind, lightning flash; nobody visible.", [S]),
 ("Cockpit: the pilot and copilot look back over their shoulders, startled, as the plane's tail bumps; instruments flicker.", [P]),
 ("After landing, the empty rear cabin under bright lights: a black clip-on tie lies on a seat next to two parachutes; nobody there; eerie.", [C]),
 ("Daytime search in a misty pine forest: soldiers and FBI agents walk in a line with search dogs, a 1970s helicopter above.", [P]),
 ("Rainy forest floor with ferns and moss, totally empty, a lone search flashlight beam; nothing found; mysterious.", [S]),
 ("FBI office: the agent stares at a big cork board covered with many photos of different men and red strings, overwhelmed.", [P]),
 ("1970s newspaper printing press rolling out newspapers with a drawn sketch of a man in sunglasses on the front page (no readable text).", [C]),
 ("Sunny day 1980 on a sandy bank of the wide Columbia River: a family picnic, the boy Brian in a red jacket digs in the sand with a stick to make a campfire.", [P]),
 ("The boy Brian lifts rotten bundles of old twenty-dollar bills from the sand, amazed, his father runs over in surprise.", [P]),
 ("FBI agent compares the old rotten bills with a long list of numbers using a magnifying glass, eyebrows raised in shock.", [P]),
 ("The wide Columbia River at dusk flowing past dark forests, mist on the water, mysterious and quiet; nobody.", [S]),
 ("Modern FBI office 2016: the agent closes a thick old case folder and puts it on a shelf of archived boxes, sigh, lamp light.", [P]),
 ("Teaser: dense Amazon rainforest of Colombia, giant trees and fog: four indigenous children seen from behind walk together, the oldest girl (13) carries a baby, mysterious and brave.", [S]),
]
out = []
for i, (txt, refs) in enumerate(E, 1):
    out.append({"index": i, "params": {"model": "gpt_image_2_6", "quality": "high", "resolution": "1k", "aspect_ratio": "9:16",
                "use_case": "film_story", "medias": [{"value": r, "role": "image_references"} for r in refs], "prompt": PRE + txt}})
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "escenas.json"), "w"), ensure_ascii=False, indent=1)
print(len(out))
