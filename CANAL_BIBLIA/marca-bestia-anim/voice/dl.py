import json,sys,subprocess,os
F=sys.argv[1]; d=json.load(open(F))
ids=[l.strip() for l in open('voice/gen_ids.txt')]
links={g['generation_id']:g['download_url'] for g in d.get('generation_links',[])}
st={g['id']:g.get('status') for g in d.get('generations',[])}
for i,g in enumerate(ids,1):
    out=f'voice/lines/{i:02d}.mp3'
    if os.path.exists(out): continue
    if g in links:
        subprocess.run(['curl','-sSL','-o',out,links[g]],check=True); print('ok',i)
    else: print('pending',i,st.get(g))
