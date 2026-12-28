"""Clips del caso: cada uno con su imagen, sus frases (la voz de referencia lleva todas) y su cámara. uso: clips.py audio | pedido"""
import json,sys,subprocess,os,math
# id: (imagen, [(línea, palabra ini, palabra fin)], segundos, quién, actuación y cámara)
C={
1:(1,["T1"],4,"the man","Shocked and hurt, papers rain down around him, low angle camera pushes in fast and orbits slightly to the right."),
2:(2,["D1","D2"],5,"the woman","Ice cold, she pushes the paper forward, then shakes her head. Camera glides low over the table toward her face."),
3:(1,["T2"],4,"the man","New camera angle: from his left side, handheld, he shouts, throws the papers in the air and opens his arms, camera circles him."),
4:(3,["D3"],4,"the woman in front","She whispers directly to the camera, looks back once over her shoulder, hides the glowing ticket against her chest. The man behind stays blurred, silent, turning around slowly. Slow push-in."),
5:(4,["R1"],4,"the woman","She screams with joy, jumps and waves the ticket, confetti flies, low camera swings around her."),
6:(6,["D4","D5"],4,"the woman","First she shakes her head in disbelief, then she leans forward and lowers her hand to calm her friend, whispering. Camera slides sideways behind the monitor."),
7:(5,["R2a"],5,"the woman","Ecstatic, she shows the ticket and waves it before the camera, bounces up and down, fast push-in."),
9:(5,["R3","R4"],5,"the woman","Curious and gossipy, then shocked with a hand on her cheek, she leans closer to the camera. New angle from the side, camera arcs around her."),
10:(7,["D6"],4,"the woman","Very serious, low voice, slowly shakes her head, stripes of shadow move over her face, slow push-in to her eyes."),
11:(7,["D7"],4,"the woman","New camera angle: profile view close to the window blinds, she looks out through the blinds, cold and calculating, then turns her eyes to the camera, camera orbits."),
12:(9,["D8"],4,"the woman","Nervous, speaks low and urgent, looks toward the door, leans over the table, camera slides past the coffee cup, steam moves."),
13:(10,["M1","M2"],4,"the old woman","Puzzled, then worried, she stops stirring and lifts the wooden spoon, camera moves in a slow arc."),
14:(9,["D9","D10"],5,"the woman","New camera angle: from her other side, first she looks down ashamed, then points a finger and speaks firmly, camera rises."),
15:(10,["M3a"],4,"the old woman","Hurt and disappointed, she slowly shakes her head and puts a hand on her heart, slow push-in to her face, steam drifts."),
17:(12,["R5"],6,"the woman","Playful gossipy whisper straight to the viewer, she points up to the empty space above with her finger twice, winks, then slowly closes the curtain a little. Camera gently floats."),
18:(12,["R5F"],6,"the woman","Playful gossipy whisper straight to the viewer, she points up to the empty space above with her finger twice, winks, then slowly closes the curtain a little. Camera gently floats."),
19:(13,["T3"],4,"the man","Sad and tired, he puts down the pen, then looks up suspicious, rain runs down the window, camera slides over the desk."),
20:(14,["D11","D12"],6,"the woman","First cold and short, then fake innocent with a hand on her chest and a nervous little laugh, rain shadows on her face, camera circles slowly from low."),
21:(13,["T4"],4,"the man","New camera angle: extreme close-up from slightly below, he leans in and stares hard, lightning flashes once behind the window, slow push-in to his eyes."),
22:(15,["T5"],4,"the man","Sad, heavy rain falls on him, he looks at the camera one last time, then starts to turn away, camera cranes up."),
23:(16,["D13"],4,"the woman","She smiles slowly and satisfied, touches her earring, the golden reflections move, camera pushes in between the mirrors."),
24:(17,["T6"],6,"the man","Confused, he turns the letter, then reads it slowly with his eyes on the paper, then looks up stunned with wide eyes. Camera orbits around him, the bulb swings."),
26:(19,["T7","T9"],4,"the man","Cold controlled anger on the telephone, he clenches his jaw, camera creeps in from a low angle, the bulb swings light and shadow over him."),
27:(20,["D14","D15","D16"],5,"the woman","Three short sentences on the telephone with silence in between: frightened, then ashamed, then very quiet looking down. Camera slides sideways, pool light ripples on her face."),
28:(19,["T8","T11"],5,"the man","New camera angle: from the side. First he shouts into the telephone, then he becomes ice cold and determined. Handheld camera shakes, then stops."),
29:(19,["T10"],5,"the man","New camera angle: frontal close-up at eye level, deeply hurt, eyes full of tears, his voice breaks, he looks down and up again, very slow push-in."),
30:(20,["D17"],4,"the woman","New camera angle: from below, she shouts into the telephone, defensive, and slams her hand on the table, the glass falls over, fast push-in."),
32:(21,["T15"],4,"the man","Hurt and serious, he shows the letter, leans down, sun beams with dust, camera arcs around his shoulder."),
33:(22,["M4"],6,"the old woman","Ashamed and almost crying, she wipes a tear with the handkerchief, then looks up, slow camera descent to her eye level."),
34:(23,["J1"],4,"the judge","Stern, he leans forward over the bench, points with his gavel, camera looks up and pushes in."),
35:(24,["D18","D21"],4,"the woman","First desperate and loud, then suddenly frozen in horror with wide eyes, one hand to her mouth. Camera orbits around the railing."),
36:(25,["T12"],4,"the man","Furious, he shouts and points with his finger, slams the table, papers fly, handheld camera whips toward him."),
37:(23,["J2"],6,"the judge","He slams the gavel down hard once and shouts the first word, then speaks severe and dry, taking off his glasses. Camera shakes with the hit, then arcs around him."),
38:(24,["D19","D20"],6,"the woman","First crying and desperate, both hands on the railing, then defeated, she lowers her head and speaks quietly. Camera circles slowly from the side."),
39:(25,["T13"],4,"the man","New camera angle: from the front at eye level, furious and hurt, he beats his chest with his hand, voice breaks, push-in."),
41:(23,["J3","J4"],6,"the judge","New camera angle: frontal extreme close-up, grave and calm, short silence, then dry final words with a small nod. Very slow push-in."),
42:(26,["D23"],4,"the woman with brown hair sitting in front","She cries softly, her empty handbag falls from her hand, leaves blow past. The red-haired woman behind her stays silent with closed mouth. Camera glides low up the steps."),
43:(26,["R8"],6,"the red-haired woman with pink glasses standing behind","She waves her hands, shocked and gossipy, and leans over her friend. The brown-haired woman in front stays silent, crying with closed mouth. Camera cranes up to the red-haired woman."),
44:(27,["T14"],4,"the man on the left","He speaks firmly to the viewer and raises one finger, the two women stay silent with closed mouths and look at him, camera moves toward the left side."),
45:(27,["D22"],4,"the brown-haired woman on the right","Hurt and firm, she speaks to the viewer with a hand on her chest, the man and the red-haired woman stay silent with closed mouths and look at her, camera moves toward the right side."),
46:(27,["R6a"],4,"the red-haired woman in the middle","Playful, she points left and right with both hands and pushes the other two aside, they stay silent with closed mouths, camera pushes in to her."),
49:(29,["W1"],4,"the woman","Calm and chilling with a small cold smile, she takes off her sunglasses, mourners behind her turn around in shock, fog drifts, slow push-in."),
}
# acción sin diálogo: (imagen, segundos, movimiento)
A={8:(8,4,"Twenty green cheques spiral down past the camera like birds, gold coins and confetti spin, the camera rises through them turning toward the golden light."),
16:(11,4,"The white envelope slides in fast under the door toward the lens, golden light bursts through the gap, dust whirls, then two more envelopes slide in, camera glides back at floor level."),
25:(18,4,"The cup hits the wooden floor and shatters, coffee and porcelain pieces fly in slow motion toward the lens, the letter flutters down glowing, the bulb swings, camera orbits low."),
47:(28,4,"The glowing green paper plane shoots out of the phone, loops over the bed with a trail of light and lands in the second phone, which lights up the dark room, the camera flies behind it."),
48:(29,4,"The black car door opens wider, the woman in the red coat takes a slow step forward, all the mourners behind her turn around in shock and drop their flowers, one umbrella flies away, the camera cranes down and around her. She stays silent with closed mouth.")}
if __name__=="__main__":
    LW=json.load(open("voice/linea_words.json")); LF=json.load(open("fb/voice/linea_words.json")); TX={l[0]:l[2] for l in json.load(open("guion.json"))["lineas"]}
    TX["R5F"]=json.load(open("fb/guion.json"))["lineas"][0][2]
    PART={"R2a":("R2",0,9),"M3a":("M3",0,9),"R6a":("R6",0,4)}
    O={}; LAY={}
    for c,(im,ls,d,who,act) in C.items():
        t=.12 ; f=[];n=0; inp=[]; lay=[]; tx=[]
        for k,l in enumerate(ls):
            b,i,j=PART.get(l,(l,0,None)); src=("fb/voice/linea_R5.mp3" if l=="R5F" else f"voice/linea_{b}.mp3"); w=(LF["R5"] if l=="R5F" else LW[b])[i:j]
            e=w[-1][2]+.12; inp+=["-t",f"{e:.2f}","-i",src]; f.append(f"[{k}]aresample=48000,adelay={int(t*1000)}:all=1[a{k}]"); lay.append([b if l!="R5F" else "R5F",round(t,3),round(t+e,3)]); t+=e+(.18 if c in (28,41) else .45 if len(ls)<3 else .5)
            words=TX[l if l=="R5F" else b].split()[i:j]; tx.append(" ".join(words))
        T=max(d-.1,2.7); end=lay[-1][2]
        if end>d: print("LARGO",c,round(end,2),d)
        fl=";".join(f)+";"+"".join(f"[a{k}]" for k in range(len(ls)))+f"amix=inputs={len(ls)}:normalize=0,apad,atrim=0:{T}[o]"
        if sys.argv[1]=="audio": subprocess.run(["ffmpeg","-v","error","-y",*inp,"-filter_complex",fl,"-map","[o]","-ac","1","-b:a","160k",f"voice/ref/c{c}.mp3"],check=True)
        LAY[c]=lay; O[c]=(im,d," … ".join(tx),who,act)
    json.dump(LAY,open("voice/ref/lay.json","w"))
    print("segundos",sum(x[2] for x in C.values())+sum(x[1] for x in A.values()),"clips",len(C)+len(A))
    if sys.argv[1]=="pedido":
        J=json.load(open("img_jobs.json")); AU=json.load(open("aud.json")); B={"model":"seedance_2_0_mini","resolution":"720p","aspect_ratio":"9:16"}; q=[]
        for c,(im,d,tx,who,act) in O.items():
            P=("she","her") if "woman" in who else ("he","his")
            q.append({"index":c,"params":{**B,"duration":d,"generate_audio":True,"prompt":f"2.5D animated film shot. Keep exactly the same drawn characters, clothes, art style and place as the reference image. Face and mouth large and clearly visible. Only {who} speaks. {P[0].capitalize()} says in Spanish exactly the voice line of the reference audio: \"{tx}\" Precise lip sync: {P[1]} mouth starts moving at the very first instant, opens and closes with every word at the same rhythm as the reference audio, stays closed in the silences, and closes when the voice stops. Nobody else speaks. {act} The body, hands and hair move from the first to the last frame, never frozen. One continuous shot, no cuts, no text, no music.","medias":[{"role":"image_references","value":J[str(im)]},{"role":"audio_references","value":AU[str(c)]}]}})
        for c,(im,d,act) in A.items():
            q.append({"index":c,"params":{**B,"duration":d,"generate_audio":False,"prompt":"2.5D cartoon inside a true three-dimensional world, cinematic animated film, dynamic 3D camera with strong depth parallax. Keep the exact art style. "+act+" The movement starts in the very first frame and never stops until the last frame. Smooth natural motion, one single continuous take, no cuts, no scene change, no text.","medias":[{"role":"start_image","value":J[str(im)]}]}})
        q.sort(key=lambda x:x["index"]); json.dump({f"c{k//12+1}":q[k:k+12] for k in range(0,len(q),12)},open("clip_req.json","w"),ensure_ascii=False)
