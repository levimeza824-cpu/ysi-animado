# Anima los 13 planos que eran foto fija (autorizado por el usuario: hasta 60 créditos, 25 dic 2026)
import json, sys; sys.path[:0] = [".", "../_motor/serie"]
from base import MOV, MEND
J = json.load(open("img_jobs.json"))
A = {
3: "Low angle camera cranes and orbits quickly around the row of men while they turn their heads one after another toward the dark man in the center; his mantle whips in the wind, red light pulses behind him, he slowly raises his head, his face stays hidden in shadow, leaves and dust fly past the camera.",
5: "The two hands press and rub the dark cloth, the fingers open a little and golden light bursts out between them, then the hands quickly pull the cloth to cover it again; the lamp flame dances, light moves on the walls, the camera pushes in and arcs around the hands.",
6: "The tired fisherman drags the empty net from the water, lifts it, shakes it and lets his arms fall while he shakes his head; mist drifts, reeds sway, water ripples, the camera flies from the left around him toward the lake.",
8: "Jesus steps from the shore into the rocking boat and sits down, his mantle swings; the fisherman moves back to give him room and looks at him surprised, the boat sways, water splashes, the camera orbits around the boat.",
12: "Violent action: the boat full of jumping silver fish tilts and sinks deeper, waves crash over the edge, the two fishermen pull the mast with all their strength and slip, the sail whips, water drops hit the lens, the camera at water level rises and falls with the waves.",
13: "The kneeling fisherman bends down deeply, puts one hand on his chest and lowers his head among the jumping fish; Jesus takes a step toward him and stretches his hand to him, the boat rocks, sun rays move, the camera orbits around both.",
16: "Jesus and the fisherman walk toward the camera along the shore with long natural steps, arms and robes swinging; the fisherman looks back at his boat for a moment and then looks ahead smiling, small waves wash over the footprints, the camera travels backward in front of them.",
22: "The bearded teacher in front unfolds his arms, leans toward the window and points inside with indignation, the two men behind him whisper to each other and shake their heads, warm light flickers on their faces, shawls move in the night wind, the camera glides from left to right.",
26: "Jesus kneels praying, raises his open hands and his face higher to the sky, his mantle and hair move in the night wind, the stars turn quickly in circles, clouds cross the moon, branches sway, the camera rises and orbits around him.",
28: "The three fishermen laugh, the two young men pat the older one on the shoulders and lift the nets higher, the older one nods proudly, nets swing, the sun rises behind, the camera arcs around them at a low angle.",
29: "The man in the striped robe breathes deeply with emotion, presses his cap against his chest, wipes a tear with his hand and nods smiling, the men behind him turn to look at him, flowers and robe move in the wind, the camera pushes in and orbits.",
34: "The man in the grey cloak walks behind the group, looks over his shoulder to both sides and quickly hides the leather bag under his cloak with his hand, the group keeps walking away, dust rises, his long shadow moves, the camera tracks backward beside him.",
38: "The man in the background walks away through the stone gate getting smaller; the man in front clenches his jaw, turns his face away from him, crosses his arms and lowers his head, ivy and robes move in the cold wind, the camera slides sideways with strong parallax.",
}
R = [{"index": i, "params": {"model": "seedance_2_0_mini", "resolution": "720p", "aspect_ratio": "9:16", "duration": 4, "generate_audio": False,
      "prompt": MOV+p+" Nobody speaks, mouths closed."+MEND, "medias": [{"role": "start_image", "value": J[str(i)]}]}} for i, p in A.items()]
json.dump({"c1": R[:7], "c2": R[7:]}, open("clip_req2.json", "w"), ensure_ascii=False)
B = {6: "The tired fisherman walks slowly along the shore toward the camera, dragging the fishing net that he holds firmly with both hands; the net always stays in his hands, keeps its shape and is empty; he lowers his head and sighs. Mist drifts over the lake, reeds sway, water ripples, the camera moves from the left around him with strong parallax.",
8: "Jesus finishes stepping into the rocking boat and stands upright on his side of the boat, keeping his balance, one arm open pointing to the lake; his red mantle stays draped over his shoulder exactly as in the first image. The seated fisherman stays on his own side at a clear distance, holding the net, and looks up at him surprised. The boat rocks, water splashes, the camera glides slowly around the boat."}
R2 = [dict(r, params=dict(r["params"], prompt=MOV+B[r["index"]]+" Nobody speaks, mouths closed."+MEND)) for r in R if r["index"] in B]
json.dump({"c1": R[:7], "c2": R[7:], "c3": R2}, open("clip_req2.json", "w"), ensure_ascii=False); print(json.dumps(R2, ensure_ascii=False))
