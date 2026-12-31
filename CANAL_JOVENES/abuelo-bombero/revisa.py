import json,re,subprocess,sys,numpy as np
from concurrent.futures import ProcessPoolExecutor
from alinea import EXTRA,limpia
def rev(k):
    from pocketsphinx import Decoder
    f='' if k=='voz' else '_fb'; T=json.load(open(f'voz/tiempos{f}.json'))
    pcm=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f'voz/{k}.mp3','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16)
    mal=[];n=0
    for t in T:
        a=pcm[int(max(0,t['ini']-.1)*16000):int((t['fin']+.1)*16000)]
        w=[limpia(x) for p,_,_ in t['palabras'] for x in p.split('-') if limpia(x)]
        if any('-' in p for p,_,_ in t['palabras']):  # cada mitad ya viene aparte
            w=[];pp=None
            for p,_,_ in t['palabras']:
                if '-' in p:
                    if pp==p: pp=None; continue
                    w+= [limpia(x) for x in p.split('-') if limpia(x)]; pp=p
                else: w.append(limpia(p)); pp=None
        d=Decoder(lm=None,loglevel='FATAL')
        for x in set(w):
            if d.lookup_word(x) is None: d.add_word(x,EXTRA[x],True)
        d.set_align_text(' '.join(w)); d.start_utt(); d.process_raw(a.tobytes(),full_utt=True); d.end_utt()
        s=[x for x in d.seg() if x.word[0] not in '<[('] if d.hyp() else []; n+=len(s)
        if len(s)!=len(w): mal.append((t['ini'],t['quien'],len(s),len(w)))
        fin=abs(a[int((t['fin']-t['ini']+.095)*16000):][:240].astype(int)).max() if len(a) else 0
        if fin>1500: mal.append((t['fin'],'corte brusco',int(fin)))
    return k,n,mal
if __name__=='__main__':
    with ProcessPoolExecutor(2) as e: [print(*r) for r in e.map(rev,['voz','voz_fb'])]
