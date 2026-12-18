import json, sys
M = {
1:"The trapped miners huddle together in the dim refuge, helmet lamps flicker, dust floats in the light, slow push-in on their tired faces",
2:"Small rocks and dust trickle down from the blocked tunnel, light rays shimmer through the dust, slow push-in toward the giant rock wall",
3:"The families hold their candles at night, flames flicker in the wind, they look toward the mine with hope, slow pan",
4:"The miners smile at the camera, one waves, the Chilean flag flutters in the wind, sunny desert light",
5:"The dirty hand slowly unfolds the small paper note, the helmet lamp beam trembles, dust floats, slow push-in on the note",
6:"The rescue capsule slowly rises out of the hole at night, steam and dust swirl, the families raise their hands and cheer",
7:"Slow aerial drift over the Atacama desert mountains toward the mine entrance, small trucks move along the dirt road",
8:"The pickup truck drives down the spiral mine tunnel with its headlights on, the miners in the back sway, dust rises",
9:"The miners work with drills and shovels, sparks and dust fly, helmet lamps sweep the rock walls",
10:"Cracks spread across the tunnel ceiling, dust and small stones fall, the miners look up frightened",
11:"A huge rock block collapses and crashes down into the tunnel, a big cloud of dust rolls toward the camera",
12:"The miners run through the dusty tunnel toward the refuge door, helmet lamps bouncing, dust swirling",
13:"The miners enter the small refuge room and look around at the few boxes of food, lamp swings gently",
14:"The mustached boss carefully divides tiny spoonfuls of tuna into small cups, the miners watch quietly",
15:"Slow push-in on the tiny portion of tuna, the small cookie and the cup of milk, the helmet lamp glows softly",
16:"A miner drinks dirty water from the machine tank, the others wait their turn, drops fall, lamps flicker",
17:"The families set up tents and Chilean flags at the camp, people walk and carry supplies, warm sunset light",
18:"The drilling rigs work at night, the drill spins, lights glow, steam rises, slow pan across the camp",
19:"The engineers pull up the drill pipe and look disappointed, they shake their heads, sunset light",
20:"The weak bearded miners sit waiting in the dark refuge, one slowly lifts his head, helmet lamps dim, dust floats",
21:"The families pray with candles at night, flames flicker, they bow their heads, the flag waves softly",
22:"The drill bit breaks through the rock ceiling in a shower of dust and stones, the miners look up amazed and cheer",
23:"The miners hit the drill pipe with hammers and tape letters to it, they shout happily, dust flies",
24:"The drill pipe comes up out of the ground, the workers pull off the little paper note, the families lean forward amazed",
25:"The huge crowd jumps and cheers with joy, people hug and wave Chilean flags, confetti in the air",
26:"The narrow capsule of supplies is lowered into the hole by cable, rescuers guide it carefully, dust rises",
27:"The young miner watches his newborn baby on the small screen and wipes a tear, the other miners smile and hug him",
28:"Slow push-in on the red white and blue rescue capsule beside the rig, the families look at it with hope, golden light",
29:"The crowd watches the giant screens at night, cameras flash, people hold their breath and wave flags",
30:"The capsule slowly rises out of the hole with a smiling miner inside, the crowd raises their arms and cheers",
31:"The capsule slowly lowers into the empty dark tunnel, the mustached boss looks up calmly, standing alone, light rays",
32:"The mustached boss shakes hands with the man in a red jacket, the crowd claps and cheers, flags wave",
33:"The miners hug their families joyfully at sunrise, confetti and balloons float, everyone smiles",
34:"The lone miner sits in the dark beside the empty plate, his helmet lamp flickers, very slow push-in",
35:"The plane flies low over the icy river past the city skyline, people on the shore watch amazed, snow falls",
}
lens = json.load(open("clip_len.json"))
ids = dict(l.split() for l in open("img_ids.txt") if l.startswith("e"))
a, b = int(sys.argv[1]), int(sys.argv[2])
out = []
for k in range(a, b+1):
    out.append({"index": k, "params": {"model": "seedance_2_0_mini", "resolution": "720p", "aspect_ratio": "9:16",
        "duration": lens[str(k)], "generate_audio": False,
        "medias": [{"value": ids[f"e{k:02d}"], "role": "start_image"}],
        "prompt": f"Keep the exact 2.5D cartoon style and characters of the start image. {M[k]}. Smooth cinematic motion, no text, no blood."}})
print(json.dumps(out))
