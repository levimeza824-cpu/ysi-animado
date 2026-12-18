import json, sys
M = {
1:"The water slowly rises around the rock ledge, the boys huddle closer, flashlight beam trembles, drops fall from stalactites",
2:"Muddy water rushes forward through the tunnel toward the camera, foam and ripples, light flickers on the wet walls",
3:"Rain falls, the mothers lean forward worried looking into the cave, umbrellas sway, flashlights sweep",
4:"The boys and the coach smile at the camera, the ball bounces lightly in one boy's hands, grass and leaves sway in a gentle breeze",
5:"The boys sit still in the dark, flashlight dims and flickers, water drips, slow push-in on their tired faces",
6:"The diver glides slowly through murky water holding the bundle, bubbles rise, the headlamp beam cuts through the haze",
7:"Slow aerial drift over the jungle mountains toward the cave entrance, mist moves between the peaks",
8:"The boys pedal their bicycles happily along the road, wheels turning, sunlight flickering through the trees",
9:"The boys follow the coach into the cave with flashlights, beams sweep across the rocks, slow tracking shot",
10:"Heavy monsoon rain pours down, lightning flashes, water starts to flow into the cave entrance",
11:"A wave of muddy water rushes in, the boys turn around in surprise and climb higher on the rocks",
12:"Slow camera glide along the flooded passage, water ripples, light reflections dance on the ceiling",
13:"The boys and the coach run deeper into the cave splashing through water, flashlights bouncing",
14:"Slow push-in into the vast dark chamber, the tiny group huddles on the slope, a single flashlight beam",
15:"The mothers hug each other crying softly, rain drips, the parked bicycles stand still by the cave",
16:"The rescue camp bustles at night, rescuers walk, lights glow, rain falls, slow pan",
17:"The diver swims slowly through murky brown water, bubbles rise, very low visibility, headlamp glow",
18:"Families pray with candles, flames flicker, they bow their heads, gentle evening light",
19:"The coach meditates calmly with eyes closed, the boys copy him breathing slowly, drops glitter in the light rays",
20:"The boys drink water drops from the rock with cupped hands, the coach shares a tiny piece of food",
21:"Two divers swim forward through clear blue-green water along a guide rope, bubbles rise, headlamps glow",
22:"The diver's head emerges from the water with his light, the boys on the ledge lean forward amazed",
23:"One boy raises his hand high and answers, the others smile, the coach nods",
24:"A boy gives a thumbs up, the diver in the water gives a thumbs up back, everyone smiles",
25:"The crowd cheers and hugs in front of the big screen, people raise their arms in joy",
26:"Storm clouds and lightning outside, the water rises against the measuring stick, the rescuers look worried",
27:"The coach gently puts his hand on the shoulder of the scared boy, water ripples nearby, calm comforting moment",
28:"Candles flicker softly beside the flowers and the diving mask, gentle sunset light, very slow push-in, no people",
29:"The bearded doctor points at the map explaining the plan, the rescuers lean in and nod",
30:"The diver gently checks the sleeping boy in the orange stretcher, the boy breathes calmly, water ripples",
31:"The diver swims slowly carrying the orange stretcher underwater along the rope, bubbles rise",
32:"The rescuers carry the stretcher out at night, ambulance lights flash, people clap and wave",
33:"The families hug the boys joyfully, balloons sway, flowers in the foreground, warm sunlight",
34:"The water pump breaks and sprays water, the water surges and rises fast, the last rescuers swim out toward the light",
35:"Slow push-in down the dark mine tunnel, the trapped miners sit in the light of their helmet lamps, dust floats",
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
