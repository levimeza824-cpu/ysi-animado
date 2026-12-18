# Escenas del ep07 (12 niños en la cueva de Tailandia). Uso: python escenas.py <N_ficha_equipo> <R_ficha_rescatistas> -> escenas.json
import json, sys
N, R = sys.argv[1], sys.argv[2]
S = "0c82f01e-05a8-4a34-b16c-3ff317114438"   # ep06 e35: niños en la cueva (estilo)
PRE = ("Vertical 9:16 frame in EXACTLY the same 2.5D style as the references: flat chibi cartoon characters with thick black outlines, "
       "dot eyes, rosy cheeks, inside a highly detailed cinematic 3D-rendered world with volumetric light, haze and rich colors. "
       "Setting: Tham Luang cave and mountains of northern Thailand, 2018. Emotional rescue movie tone, respectful, "
       "no blood, no injuries, no dead bodies, no needles, no violence. Generic cartoon people, not real faces. No text, no letters, no logos, no numbers. Scene: ")
E = [
 ("Inside a pitch-dark limestone cave, a group of boys in red football jerseys huddle together on a high rock ledge, lit only by one weak flashlight, dark water rising below them; scared but together.", [N, S]),
 ("Close-up of muddy brown water slowly rising and flooding a narrow dark cave tunnel, flashlight reflections; no people.", [S]),
 ("Night, heavy rain at the cave entrance in the jungle mountain: worried Thai mothers holding flashlights and umbrellas look into the dark cave mouth.", [R]),
 ("Sunny football field in a green Thai village: the boys' football team in red jerseys and their young coach pose happily with a football.", [N]),
 ("Deep in the dark cave, the boys sit close together on the rock, tired faces lit by one flashlight; long wait.", [N, S]),
 ("Dark murky underwater cave tunnel: the silhouette of a diver with a headlamp swims carefully, holding a mysterious wrapped bundle along a guide rope; mysterious.", [R, S]),
 ("Beautiful aerial view of the green jungle mountains of northern Thailand with a big cave entrance in the cliff, sunny afternoon, small temple roof nearby.", [S]),
 ("The boys in red jerseys ride bicycles on a jungle road with their coach, laughing, one carries snacks for a birthday.", [N]),
 ("The boys and coach walk into a huge cave entrance with flashlights, excited and curious, giant stalactites.", [N, S]),
 ("Outside on the jungle mountain, a massive monsoon rainstorm pours down, dark clouds, streams of water running into the rocks; no people.", [S]),
 ("Inside the cave, the boys look back in alarm as brown water rushes in and floods the tunnel behind them.", [N, S]),
 ("The boys stop at the edge of a cave passage completely filled with water, their flashlights shining on it; trapped and scared.", [N, S]),
 ("The boys and the coach run deeper into the dark cave with flashlights, splashing through shallow water.", [N, S]),
 ("Wide shot: the thirteen small figures sit on a high muddy rock slope inside an enormous pitch-dark cave chamber, one tiny light; total darkness around.", [N, S]),
 ("At the cave entrance: a row of children's bicycles leans against the rocks in the rain; Thai mothers hug and cry nearby.", [R]),
 ("Huge rescue camp at the cave entrance at night: tents, bright work lights, soldiers in ponchos, divers with air tanks, crowds and cameras, rain.", [R]),
 ("Underwater in a narrow cave tunnel full of brown murky water, a diver's headlamp barely lights his own hand; tense.", [R, S]),
 ("Outside the cave, families pray and light candles together as day turns to night, rain clouds; hope and worry.", [R]),
 ("On the rock ledge in the dark cave, the calm young coach sits cross-legged and teaches the boys to meditate with eyes closed, peaceful soft light.", [N, S]),
 ("The boys drink water dripping from the cave rock with cupped hands, while the coach shares a tiny bit of food with them.", [N, S]),
 ("Two British divers in black wetsuits and yellow helmets with headlamps swim through a dark flooded cave tunnel following a thin guide rope.", [R, S]),
 ("A diver with a bright headlamp surfaces from dark water; on the rock ledge above, the thin boys in red jerseys look at him in amazement, lit by his light.", [N, R]),
 ("Close-up of the boys on the rock in the headlamp light: one boy raises his hand and smiles, the others smile too; emotional relief.", [N]),
 ("The diver in the water gives a big thumbs up to the boys, everyone smiling; warm light in the dark cave.", [N, R]),
 ("Outside, a crowd of people, soldiers and families cheer and hug joyfully at the rescue camp; people watching the news on phones.", [R]),
 ("Dark storm clouds roll in over the jungle mountain again, and inside the cave the water level rises; a worried rescuer looks at a measuring stick; tense.", [R, S]),
 ("A boy sits at the edge of the dark water on the rock, looking down nervously, unable to swim; the coach puts a hand on his shoulder.", [N, S]),
 ("Respectful memorial at dusk at the cave entrance: flowers, candles and a diving mask placed on a rock with a small Thai flag; no people; soft light.", [R, S]),
 ("Inside a rescue tent at night, the doctor-diver with a beard explains a plan on a map to divers and soldiers, everyone serious and focused.", [R]),
 ("A boy sleeps peacefully, wrapped like a bundle in a soft orange rescue stretcher with a full-face diving mask, a diver kneels next to him and gently checks him; calm, no needles.", [N, R]),
 ("Underwater in a narrow flooded cave tunnel, a diver carefully swims holding the sleeping boy wrapped in an orange stretcher, following a guide rope, headlamp beams.", [N, R]),
 ("Night at the cave entrance: rescuers carry out an orange stretcher, ambulances with flashing lights, the crowd cheers and claps.", [R]),
 ("Sunny day: the boys in red jerseys and their coach hug their happy families, tears of joy, flowers and balloons.", [N, R]),
 ("Inside the cave, a big water pump breaks with a burst of water, water floods back fast while the last divers swim quickly toward the exit.", [R, S]),
 ("Teaser: deep inside a dark underground mine, a group of miners with helmets and headlamps sit together in a rocky tunnel, dust in the light beams; mysterious.", [S]),
]
out = [{"index": i + 1, "params": {"model": "gpt_image_2_6", "quality": "high", "resolution": "1k", "aspect_ratio": "9:16", "use_case": "film_story",
        "medias": [{"value": m, "role": "image_references"} for m in refs], "prompt": PRE + p}} for i, (p, refs) in enumerate(E)]
json.dump(out, open("escenas.json", "w"), ensure_ascii=False, indent=0)
print(len(out))
