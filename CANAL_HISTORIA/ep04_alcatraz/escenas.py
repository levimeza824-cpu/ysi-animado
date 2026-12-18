# Escenas del ep04 (Alcatraz 1962). A = ficha Morris + Anglin, G = ficha guardia + Allen West, S = escena de Alcatraz del ep03 (estilo/lugar).
import json, sys
A, G, S = sys.argv[1], sys.argv[2], "3611cc8f-9c38-4d2e-b3b6-219a5f33ed09"
P = ("Vertical 9:16 frame in EXACTLY the same 2.5D style as the references: flat chibi cartoon characters with thick black outlines, "
     "dot eyes, rosy cheeks, inside a highly detailed cinematic 3D-rendered world with volumetric light, haze and rich colors. "
     "Setting: Alcatraz federal prison, San Francisco Bay, 1962. Suspenseful prison-escape movie tone, no blood, no violence. "
     "No text, no letters, no logos, no numbers. Scene: ")
E = [
 (1, [S], "Dark prison cell at night, extreme close-up of a metal spoon lying on the concrete floor in a beam of moonlight through the bars; tense."),
 (2, [A, S], "Night, thick fog over black water: three tiny prisoner figures seen from behind paddle a small yellow raft away from Alcatraz island; mysterious."),
 (3, [S], "A lone wooden paddle floating on dark choppy water under the moon, fog all around, Alcatraz island lights far away; eerie, empty."),
 (4, [S], "Aerial view of Alcatraz island prison on its rock in the middle of the gray foggy bay, lighthouse, San Francisco skyline far behind, seagulls."),
 (5, [S], "Icy cold dark water churning violently around sharp rocks at the base of Alcatraz, strong currents and foam, cold blue light."),
 (6, [A, G], "Frank Morris (slim, slicked-back dark hair, blue-gray prison shirt) walks handcuffed along a long three-tier cellblock corridor escorted by the guard; other prisoners watch from behind bars."),
 (7, [A], "The two Anglin brothers (John with wavy blond hair, Clarence with darker short hair) grin through the bars of neighboring cells, leaning toward each other, plotting."),
 (8, [S], "Close-up inside a small prison cell: a rusty rectangular ventilation grille in the wall below a small white sink, the cement around it cracked, crumbling and damp."),
 (9, [A], "Night in the cell: Frank Morris crouches below the sink scraping the cement around the grille with a spoon, dust falling, a guard's shadow far away; tense."),
 (10, [A], "Frank Morris sits on his bunk playing an accordion with a sly smile while in the background his cellmate area shows dust from digging; other inmates nod along."),
 (11, [A], "Close-up: Frank Morris's hands placing a fake grille made of painted cardboard over the hole under the sink; it looks identical to the wall."),
 (12, [G], "Night: the prison guard with cap walks slowly down the dark row of cells shining his flashlight into each one, counting; long shadows."),
 (13, [G], "Over-the-guard's-shoulder: the flashlight beam lands on a sleeping shape under a gray blanket on a prison bunk; silence."),
 (14, [A], "Night at a tiny cell table: John Anglin carefully sculpts a life-size fake human head from soap and wet toilet paper, chips of soap everywhere, eyes focused."),
 (15, [A], "Clarence Anglin paints the fake head with skin-colored paint and glues on real hair from a small pile of barbershop clippings; the head looks almost real; comical and creepy."),
 (16, [A], "A dark utility corridor full of pipes above the cells: Morris and the Anglin brothers glue dozens of blue raincoats together into a raft and life vests, a dim lamp."),
 (17, [S], "Moonlit prison cell: a fake head with real hair rests on the pillow, blanket pulled up to its chin, the bed looks occupied; the cell is otherwise empty."),
 (18, [A], "Frank Morris squeezes through the hole under the sink into the dark pipe corridor behind the cells, carrying a small bag; flashlight glow."),
 (19, [A], "Inside a narrow vertical ventilation shaft, the three prisoners climb up toward a vent grate on the roof, moonlight above them."),
 (20, [A, S], "Night on the prison roof: the three slide down a tall vertical pipe to the ground; a searchlight sweeps the fog behind them."),
 (21, [A, S], "Night: the three run across wet rocks toward the shoreline carrying the folded yellow raft, crouching low, the prison lit behind them."),
 (22, [G], "Allen West (stocky, short black hair, blue-gray prison shirt) in his cell pulls desperately at a grille under the sink that will not move, sweating, panicking."),
 (23, [G], "Allen West finally crawls into the dark pipe corridor and finds it empty, only scraps of raincoat on the floor; his face falls in shock."),
 (24, [A, S], "At the water's edge at night, the three inflate the raincoat raft using an accordion as a bellows, waves splashing, fog."),
 (25, [A, S], "The three push the raft into the black water and paddle into the fog; behind them the dark silhouette of Alcatraz; very tense."),
 (26, [G], "Morning in the cellblock: the guard reaches through the bars and touches the sleeping head on the pillow, and the fake head rolls off onto the floor; the guard's eyes go wide in shock."),
 (27, [G, S], "Alarm: red warning lights flash, sirens, guards running along the cellblock tiers with flashlights; chaos."),
 (28, [S], "Daytime bay: Coast Guard boats and a 1960s helicopter search the choppy gray water around Alcatraz, searchlights, fog."),
 (29, [S], "A rocky beach in the morning: a wooden paddle and a small bag wrapped in plastic containing old family photographs washed up on the sand; seagulls."),
 (30, [S], "The empty Alcatraz cellblock, all cell doors open, dust floating in sunbeams, abandoned and silent; the prison is closed forever."),
 (31, [G], "1979 FBI office with wood panels: an agent in a suit closes a thick case folder and puts it into a metal filing cabinet, lamp light, finality."),
 (32, [G], "2013 San Francisco police office: a police officer at a desk holds an old envelope that just arrived, puzzled, computer screens behind him."),
 (33, [S], "Close-up of a handwritten letter on lined paper on a desk, shaky handwriting (illegible scribbles, no readable words), dramatic desk lamp light."),
 (34, [A], "A worn 'wanted' poster pinned on a cork board with three hand-drawn portraits of the escaped men (no readable text), a magnifying glass in front."),
 (35, [A], "Sunset on a quiet tropical beach: three very old men with white hair seen from behind sit on a bench looking at the sea; mysterious, ambiguous."),
 (36, [S], "Teaser: night, rain, an old 1970s passenger jet flies above dark clouds; a man in a dark suit and tie jumps from the rear stairs with a parachute; mysterious."),
]
reqs = [{"index": n, "params": {"model": "gpt_image_2_6", "quality": "high", "resolution": "1k", "aspect_ratio": "9:16", "use_case": "film_story",
         "medias": [{"value": r, "role": "image_references"} for r in refs], "prompt": P + t}} for n, refs, t in E]
json.dump(reqs, open("escenas.json", "w"), ensure_ascii=False, indent=1)
print(len(reqs))
