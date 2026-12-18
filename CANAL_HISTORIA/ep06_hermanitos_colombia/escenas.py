# Escenas del ep06 (4 hermanitos en la selva de Colombia). Uso: python escenas.py <F_ficha_familia> <B_ficha_buscadores> -> escenas.json
import json, sys, os
F, B = sys.argv[1], sys.argv[2]
S = "6adad445-f7bc-4a7c-8aaa-21faeed7d217"   # ep05 e35: 4 niños en la selva (estilo exterior)
PRE = ("Vertical 9:16 frame in EXACTLY the same 2.5D style as the references: flat chibi cartoon characters with thick black outlines, "
       "dot eyes, rosy cheeks, inside a highly detailed cinematic 3D-rendered world with volumetric light, haze and rich colors. "
       "Setting: Amazon rainforest of Colombia, 2023, giant trees, vines, mist, rain. Emotional survival movie tone, respectful, "
       "no blood, no injuries, no dead bodies, no violence. No text, no letters, no logos, no numbers. Scene: ")
E = [
 ("Huge dark rainforest in heavy rain: the 13-year-old girl Lesly stands small among giant trees holding her baby sister in a cloth, her little sister and little brother clinging to her; brave and scared.", [F, S]),
 ("Dense jungle at dusk in the rain: the glowing yellow eyes of a jaguar between big leaves and a green snake on a branch; no people.", [S]),
 ("Close-up of Lesly, wet long black hair, determined eyes, holding the baby close, rain drops, warm rim light.", [F]),
 ("Army jungle camp tent at night: soldiers lean around an old field radio, listening intently, lantern light.", [B]),
 ("Aerial morning view: a small single-engine propeller plane flies over an endless green Amazon rainforest and a winding brown river.", [S]),
 ("Inside a small propeller plane: the young mother smiles with her four children on the seats, the baby on her lap; the pilot and an indigenous leader in front; sunlight.", [F, B]),
 ("Cockpit of the small plane: the pilot with headset shouts into the radio in alarm, a thin trail of gray smoke from the engine outside the windshield.", [B]),
 ("Wide shot from far away: the small plane drops behind the giant jungle canopy, a flock of birds flies up from the trees; no crash detail.", [S]),
 ("In the jungle, soldiers find the small plane covered in vines and moss; they take off their hats in sadness. No people inside, no bodies.", [B]),
 ("A soldier looks at the empty plane seats and points at small children's footprints in the mud leading away; surprise and hope.", [B]),
 ("Close-up: small bare footprints of children in the jungle mud leading into the misty forest; nobody visible.", [S]),
 ("A Colombian family at home in the evening watches the news on TV, worried, hands together, praying; cozy living room.", [B]),
 ("A long line of jungle soldiers and indigenous searchers walk together into the giant rainforest, determined, morning fog.", [B]),
 ("Close-up: a searcher's hand picks up a small baby bottle from the jungle floor among leaves; amazed.", [B]),
 ("Close-up on the jungle floor: small children's scissors and a half-bitten fruit on big green leaves; rain drops.", [S]),
 ("A tiny shelter made of branches and big leaves built by small hands, under giant trees; nobody inside; light rays.", [S]),
 ("A government official in a dark suit in an office looks at his smartphone with joy, then regret; Colombian flag behind him; no recognizable real person.", [B]),
 ("In a small town square people hug and cry, disappointed, under gray clouds.", [B]),
 ("A military helicopter flies over the jungle canopy dropping small food packages with tiny parachutes; a big loudspeaker hangs under it.", [B]),
 ("The grandmother with gray braids speaks into a microphone in a simple recording room, tears in her eyes, hands on her heart.", [F]),
 ("The giant jungle as days pass: half of the frame sunny day, half rainy night with moon, same trees; no people.", [S]),
 ("Tired soldiers and indigenous searchers sit under tarps at a night camp in the rain, exhausted and worried.", [B]),
 ("Wilson, the Belgian Malinois rescue dog with a small vest, sniffs a trail and runs alone into the dark jungle.", [B]),
 ("Lesly picks fruits from a jungle tree and shows her little sister and brother which ones are safe to eat.", [F]),
 ("Under a leaf shelter in the rain, Lesly gently feeds her baby sister with mashed fruit; tender moment.", [F]),
 ("Lesly walks through the jungle carrying her little brother on her back and holding her sister's hand, the baby wrapped on her chest; tired but brave.", [F]),
 ("Indigenous searchers stop among the giant trees, one cups his ear, listening to a faint sound; suspense.", [B]),
 ("Emotional discovery: indigenous searchers find the four children sitting together under a small leaf shelter, thin and tired but alive; a searcher kneels and opens his arms; light rays.", [F, B]),
 ("A searcher gives Lesly a piece of bread and water; she smiles weakly; the small children huddle next to her.", [F, B]),
 ("A soldier shouts joyfully into a radio handset while others raise their arms and celebrate in the jungle.", [B]),
 ("At dusk, soldiers carry the four children wrapped in blankets toward a helicopter hovering above a small clearing; lights.", [F, B]),
 ("Night jungle, magical moonlight: Wilson the Belgian Malinois dog lies watching over the four sleeping children under a leaf shelter; gentle and mysterious.", [F, B]),
 ("A bright hospital room: the four children rest in beds, smiling, the grandmother holds Lesly's hand; balloons and flowers; no needles, no injuries.", [F]),
 ("The Amazon rainforest at golden dawn, mist rising over the canopy and the river, birds flying; peaceful and hopeful; no people.", [S]),
 ("Teaser: inside a dark narrow cave, rising water, a group of young boys in football jerseys sit on a rock ledge holding flashlights, mysterious; no text.", [S]),
]
out = []
for i, (txt, refs) in enumerate(E, 1):
    out.append({"index": i, "params": {"model": "gpt_image_2_6", "quality": "high", "resolution": "1k", "aspect_ratio": "9:16",
                "use_case": "film_story", "medias": [{"value": r, "role": "image_references"} for r in refs], "prompt": PRE + txt}})
json.dump(out, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "escenas.json"), "w"), ensure_ascii=False, indent=1)
print(len(out))
