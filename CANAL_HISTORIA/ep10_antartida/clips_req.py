import json, sys
M = {
1:"The believers lean closer over the glowing map, candles flicker, one points at the white ice ring, slow push-in, mysterious",
2:"Slow dramatic tilt up the towering ice wall, fog drifts, snow falls, the tiny explorer looks up, waves crash at the base",
3:"Fog slowly parts and the faint glowing towers shimmer far away, then fade back into mist, the explorer leans forward, dreamlike",
4:"The explorer presses his hands on the ice wall and looks up, snow blows hard across the wall, slow push-in",
5:"The green aurora ripples across the sky, the explorer tilts his head thinking and looks at the camera curiously",
6:"The explorer walks forward through the blizzard holding the lantern, snow whips past the camera, dramatic backlight flickers",
7:"The ship moves slowly toward the giant ice cliff, the crew points up in awe, ice chunks bob in the water, camera tilts up",
8:"Slow aerial drift along the endless ice cliff toward the golden horizon, waves move gently, tiny ship sails",
9:"The inspector raises his hand politely and shakes his head, the explorer stops and blinks, snow falls gently",
10:"The diplomats sign the big document one after another and pass the pen, lamp light glows, slow push-in on the table",
11:"The soldiers place their rifles into the crate and close the lid, the scientists arrive smiling and wave, snow falls",
12:"The inspector stamps the permit with a thump and hands it over, the explorer smiles and nods",
13:"The diplomats lean in around the globe, it slowly turns, one scratches his head, others whisper suspiciously",
14:"Dark ships emerge slowly from the thick fog, searchlights sweep through the mist across the ice, ominous slow push-in",
15:"The navy fleet pushes through floating ice, an airplane flies overhead, sailors move on deck, waves splash",
16:"Sailors unload crates and carry them across the ice, a plane propeller starts spinning, busy camp, snow blows",
17:"The propeller plane on skis takes off over the ice, snow blows behind, the sailors wave and cheer",
18:"The grey ship sails away fast, smoke from the chimney, the ice wall slowly shrinks behind it, cold wind",
19:"The admiral slowly lowers his binoculars and stares into the fog with a serious mysterious face, snow drifts past",
20:"The admiral looks out of the airplane window, strange misty shapes drift by outside, the window frosts slightly, lamp sways",
21:"The youtuber cheers and points at the ice, the team sets up a tent and adjusts cameras on tripods, flags of snow blow",
22:"The streamer laughs, leans into the microphone and gestures with his hand, colorful lights pulse in the studio",
23:"The youtuber looks away nervously and rubs his neck, the streamer leans in waiting, steam rises from the mugs, tense",
24:"The youtuber stares toward the misty horizon in silence, wind blows his hair, slow push-in on his serious face",
25:"Golden sunlight breaks through the clouds and sweeps across the ice, the explorers lift their goggles and smile amazed",
26:"The vintage three-engine plane flies steadily over the white plateau, propellers spinning, clouds pass",
27:"The aurora ripples over the station, the scientists in orange walk along the walkway, warm windows glow",
28:"The Earth rotates slowly in space showing Antarctica surrounded by blue ocean, the sun glints at the edge",
29:"The small boat sails out into the open ocean toward the sunrise, waves rock it, the explorer looks ahead",
30:"Sea ice cracks and closes in around the ship, the snowstorm intensifies, sailors hurry on deck",
31:"The team walks carefully in a line tied with the rope along the crack, the rope tightens, wind blows",
32:"The camera slowly pushes down into the deep blue crevasse, the team grips the rope at the edge, snow falls into the darkness",
33:"The explorer lies with his ear to the ice, a faint blue crack glows and spreads, his eyes widen, the team freezes",
34:"Slow camera descent through the thick blue ice layer toward the dark lake glowing far below, the tiny explorer above",
35:"Faint blue ripples move across the black still water under the ice ceiling, light rays flicker, eerie and slow",
36:"Snow falls into the dark hole, a faint blue glow pulses deep below, slow push-in, ominous",
37:"The drill turns and pulls a long glowing ice core out of the hole, scientists react, steam rises, aurora above",
38:"The scientist looks into the microscope then back at the screen in amazement, tiny microbes glow and wiggle on the screen",
39:"Slow aerial glide over the ice as dozens of hidden lakes glow faintly blue beneath, light pulses",
40:"The explorer looks left at the ice wall, then right at the glowing hole, then turns to the camera, wind blows",
41:"The explorer smiles and waves at the camera by the glowing tent, the aurora dances, snow falls softly",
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
