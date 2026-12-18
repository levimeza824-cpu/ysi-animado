import json, sys
M = {
1:"The passengers stare out of the window in shock, the engine outside trails thin grey smoke, the cabin shakes slightly, slow push-in",
2:"The white jet glides silently past the skyscrapers, the people at the railing look up and point, snow falls gently",
3:"The captain grips the controls firmly and looks ahead focused, the icy river and city shift slowly outside the windshield",
4:"The airplane floats on the icy river, passengers on the wings sway slightly, a small boat approaches, ice pieces drift",
5:"The flight simulator moves slowly on its legs, screens glow and flicker, the two flight attendants watch, mysterious blue light",
6:"Snow falls on the cold New York street, people breathe out steam and rub their hands, a taxi drives by, a plane passes overhead",
7:"The white jet takes off from the snowy runway and climbs into the sky, a ground worker waves light sticks, snow swirls",
8:"The young mother smiles and gently bounces her baby, passengers buckle their seatbelts, warm cabin light",
9:"The captain and first officer smile and check the instruments, flip switches, sunlight moves across the cockpit",
10:"The white jet climbs smoothly over the frozen river and the city, birds fly far away, people at the railing watch",
11:"The huge flock of geese flies straight toward the windshield, the captain's eyes go wide and he leans back in surprise",
12:"Geese fly into the jet engine, feathers burst out, grey smoke puffs from the engine and the fan slows down, no fire",
13:"The passengers sniff and look around worried as a faint grey haze drifts through the cabin, the businessman grips his armrests",
14:"The white jet glides silently over the icy river with no engine sound, very slow camera drift, cold light, total calm",
15:"The captain speaks into his headset microphone calmly, red warning lights blink, the first officer flips through a checklist",
16:"The air traffic controller talks into his headset and points at the radar screen, worried, steam rises from his coffee cup",
17:"The captain looks out at the river and the skyscrapers, thinks for a moment, then nods with determination",
18:"The controller freezes with his mouth open holding his headset, the other controllers turn around in shock",
19:"The passengers press their faces to the windows as the buildings below get closer, the wing tilts slightly",
20:"The captain holds the handset microphone to his mouth and speaks very seriously, the first officer looks at him",
21:"The two flight attendants shout and wave their arms, the passengers bend forward with their heads down",
22:"The grandmother prays with folded hands, the man types on his phone, the mother hugs her baby tightly, the cabin shakes",
23:"The white jet descends very low over the icy river with its nose up, its shadow on the water, people on the shore watch",
24:"The jet touches the river with a huge splash of water spray, waves spread, the people on the shore gasp",
25:"The jet floats calmly on the river after landing, ripples spread, small ice pieces drift, steam rises in the cold air",
26:"Icy water rises slowly around the seats, the passengers stand up and move carefully toward the exit, helping each other",
27:"The orange slide inflates, passengers walk carefully out onto the wing and slide down, ice pieces float around",
28:"The passengers stand on the wings of the floating jet, holding each other, the city behind them, snow falls slowly",
29:"The ferry boats turn and speed toward the floating airplane leaving white wakes, people on the shore cheer",
30:"The ferry crew throws a rope and pulls passengers up the ladder one by one, everyone helps, water splashes",
31:"The captain walks slowly down the flooded aisle checking each row of seats, water ripples around his legs",
32:"The captain steps out of the airplane door onto the orange raft, the rescuers reach out to help him, ferries wait",
33:"The rescued passengers wrapped in blankets hug and cry with joy, the mother kisses her baby, steam rises from hot drinks",
34:"In the simulator, the pilots watch the airplane on the screen fly too low and miss the far runway, they shake their heads",
35:"Families walk around the airplane displayed in the bright museum hall, children point at it amazed, slow pan",
36:"The kind townspeople carry trays of food and blankets toward the crowd of travelers, everyone smiles, golden autumn light",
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
