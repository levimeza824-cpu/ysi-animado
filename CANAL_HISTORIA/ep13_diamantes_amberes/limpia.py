"""Pedido de limpieza: quita los personajes que se colaron (FLUX 3.1 fast, 0,5 créditos c/u) -> limpia_req.json"""
import json
J=json.load(open("img_jobs.json")); g=lambda v: v if isinstance(v,str) else v.get("job_id")
L,N,G,O,D="the man in the camel coat with the burgundy scarf","the skinny man with the grey beanie","the young guard with the navy cap","the old man with the white beard","the man with the grey moustache and the dark blue raincoat"
def quita(q,extra=""): return ("Remove these people completely from the picture and fill the space with the natural background behind them: "+"; ".join(q)+". "+extra+
  " Keep everything else exactly identical: same art style, same remaining characters, faces, poses, objects, lighting, framing.")
E={1:quita([G,N,O,D],f"Only {L} with the bag remains behind the giant sandwich. A soft flashlight beam still lights the sandwich."),
 6:f"Replace {G} by a big strong bald man dressed in black, and replace {O} by a short thief with a black balaclava and black clothes. Keep everything else exactly identical: same art style, {L}, {N}, the big black silhouette with hat and keys on the right, lighting, framing.",
 11:quita([L,N,O,D],f"Only {G} with his flashlight remains, tiny in front of the gigantic door."),
 12:quita([D,O,G,N],f"Only {L} walking out of the revolving door remains, plus the receptionist in the foreground."),
 15:quita([N,G,O,D],f"Only {L} remains, looking into the briefcase."),
 20:quita([L,G,D,O],f"Only {N} remains, the light beam stays."),
 21:quita([N,G,O,D],f"Only {L} with the flashlight remains."),
 23:quita([D,G,N,O],f"Only {L} spraying the sensor remains."),
 26:quita([N,D,G,O],f"Only {L} in the doorway in the background, the brooms and the enormous hanging key remain."),
 28:quita([G,O,D],f"Only {L} and {N} remain among the open boxes and the jewels on the floor."),
 37:quita([G,O,D],f"Only {L} getting out of the car and {N} remain."),
 38:quita([L,G,O,D],f"Only {N} jumping with the garbage bags and the owl in the foreground remain."),
 39:quita([L,G,O,D],f"Only {N} holding the garbage bag beside the car remains."),
 40:quita(["all three people"],"Only the garbage bags, papers, tape reels and the car lights remain in the forest."),
 42:quita([L,N,G,D],f"Only {O} stomping toward the camera remains."),
 43:quita([L,N,G,D],f"Only {O} shaking his stick remains."),
 45:quita([L,N,G,D],f"Only {O} holding the envelope remains."),
 47:quita([L,N,G,O],f"Only {D} with the magnifying glass, the police cars and the two distant officers remain."),
 51:quita([N,G,O],f"Only {L} walking and the hidden man from behind in the foreground remain."),
 52:quita([N,O],f"{L} with raised hands stays in the middle, surrounded by {D} and the officers."),
 53:quita([D,"the faces looking out of the other cells"],f"Only {L} sitting in his cell remains, the corridor is empty."),
 55:quita([N,G,O,D],"Only the elegant man with silver hair in the armchair remains."),
 56:quita([G,N,O,D],f"Only {L} at the desk and the black silhouette with the hat remain.")}
R=[{"index":i,"params":{"model":"flux_3_1_image","mode":"fast","resolution":"1k","aspect_ratio":"9:16","output_format":"png","use_case":"edit","prompt":p,"medias":[{"value":g(J[str(i)]),"role":"image_references"}]}} for i,p in E.items()]
json.dump({"b1":R[:12],"b2":R[12:]},open("limpia_req.json","w"),ensure_ascii=False); print(len(R),R[0]["params"]["medias"])
