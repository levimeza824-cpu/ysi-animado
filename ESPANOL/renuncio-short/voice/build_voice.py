# Une las 15 líneas (5 voces) con pausas cortas de comedia; pausa de "adivina" tras la línea 04.
import json,subprocess,numpy as np,wave
ST='/tmp/claude-0/-home-user/69083c37-1bd4-5faf-a7c0-2c8652ec59e2/scratchpad/ren_status.json'
d=json.load(open(ST)); W={m['generation_id']:m['words'] for m in d['media']}
gen=json.load(open('voice/gen_ids.json'))
SP={'NARRADOR':1.18}; DEF=1.17
GAP=0.13; EXTRA={'04':1.3,'05':0.3,'11':0.25,'12':0.3,'14':0.3}
ses=[l.split() for l in open('voice/sessions.txt')]
SR=48000; out=[np.zeros(int(0.25*SR))]; t=0.25; words=[]; segs=[]
for n,sp,_ in ses:
    ws=[];tag=False
    for w in W[gen[n]]:
        if w.get('type','word')!='word': continue
        if w['text'].startswith('['): tag=True
        if not tag: ws.append(w)
        if w['text'].endswith(']'): tag=False
    a=max(0,ws[0]['start']-0.05); b=ws[-1]['end']+0.1; s=SP.get(sp,DEF)
    af=f'atrim={a}:{b},asetpts=PTS-STARTPTS,atempo={s}'
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'voice/lines/{n}.mp3','-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(raw,np.float32).astype(np.float64); x=x/(np.sqrt(np.mean(x**2))+1e-9)*0.08
    for w in ws: words.append({'w':w['text'],'s':round(t+(w['start']-a)/s,3),'e':round(t+(w['end']-a)/s,3),'sp':sp,'line':n})
    dur=len(x)/SR; segs.append({'line':n,'sp':sp,'s':round(t,3),'e':round(t+dur,3)})
    out.append(x); t+=dur; g=GAP+EXTRA.get(n,0); out.append(np.zeros(int(g*SR))); t+=g
y=np.concatenate(out); y=np.clip(y/np.max(np.abs(y))*0.89,-1,1)
w=wave.open('voice/voice_full48.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
json.dump(words,open('voice/words.json','w'),ensure_ascii=False,indent=0)
json.dump(segs,open('voice/segments.json','w'),ensure_ascii=False,indent=1)
json.dump({'words':[{'text':x['w'],'start':x['s'],'end':x['e'],'type':'word'} for x in words]},open('voice/words_scribe.json','w'),ensure_ascii=False)
print('total',round(len(y)/SR,2),'words',len(words))
for s in segs: print(s)
