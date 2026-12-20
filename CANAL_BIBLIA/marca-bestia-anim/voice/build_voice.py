# Une las 20 líneas (8 voces) con pausas, efectos para ÁNGEL / FALSO PROFETA, y guarda tiempos por palabra.
import json,subprocess,re,numpy as np,wave
ST='/tmp/claude-0/-home-user/69083c37-1bd4-5faf-a7c0-2c8652ec59e2/scratchpad/mb_status.json'
d=json.load(open(ST)); W={m['generation_id']:m['words'] for m in d['media']}
ids=[l.strip() for l in open('voice/gen_ids.txt')]
L=json.load(open('voice/lines.json'))
SR=48000; SP=1.07
FX={'FALSO PROFETA':'asetrate=48000*0.90,aresample=48000,atempo=1.111,aecho=0.8:0.6:120|260:0.35|0.2',
    'ÁNGEL':'aecho=0.8:0.7:90|180|320:0.4|0.28|0.16',
    'ANTICRISTO':'aecho=0.8:0.5:70:0.2'}
GAP=0.4
out=[];words=[];segs=[];t=0.4
out.append(np.zeros(int(0.4*SR)))
for i,(l,g) in enumerate(zip(L,ids),1):
    ws=[];tag=False
    for w in W[g]:
        if w.get('type','word')!='word': continue
        if w['text'].startswith('['): tag=True
        if not tag: ws.append(w)
        if w['text'].endswith(']'): tag=False
    a=max(0,ws[0]['start']-0.06); b=ws[-1]['end']+0.12
    af=f'atrim={a}:{b},asetpts=PTS-STARTPTS'
    if l['sp'] in FX: af+=','+FX[l['sp']]
    if l['sp'] in ('FALSO PROFETA','ÁNGEL'): af+=',apad=pad_dur=0.35'
    if SP!=1.0: af+=f',atempo={SP}'
    raw=subprocess.run(['ffmpeg','-v','error','-i',f'voice/lines/{i:02d}.mp3','-af',af,'-ac','1','-ar',str(SR),'-f','f32le','-'],capture_output=True,check=True).stdout
    x=np.frombuffer(raw,np.float32).astype(np.float64)
    x=x/ (np.sqrt(np.mean(x**2))+1e-9)*0.08
    dur=len(x)/SR
    for w in ws:
        words.append({'w':w['text'],'s':round(t+(w['start']-a)/SP,3),'e':round(t+(w['end']-a)/SP,3),'sp':l['sp'],'line':i})
    segs.append({'line':i,'sp':l['sp'],'s':round(t,3),'e':round(t+dur,3)})
    out.append(x); t+=dur
    out.append(np.zeros(int(GAP*SR))); t+=GAP
y=np.concatenate(out); y=np.clip(y/np.max(np.abs(y))*0.89,-1,1)
w=wave.open('voice/voice_full48.wav','wb');w.setnchannels(1);w.setsampwidth(2);w.setframerate(SR);w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
json.dump(words,open('voice/words.json','w'),ensure_ascii=False,indent=0)
json.dump(segs,open('voice/segments.json','w'),ensure_ascii=False,indent=1)
print('total',round(len(y)/SR,2),'words',len(words))
for s in segs: print(s)
