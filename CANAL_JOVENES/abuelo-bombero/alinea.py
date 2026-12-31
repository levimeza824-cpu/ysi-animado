"""Ubica cada palabra del guion en los audios (gratis, sin internet): voz/<pista>.json = [parrafo, palabra, inicio, fin]
uso: PYTHONPATH=<carpeta con pocketsphinx> python3 alinea.py"""
import json,re,subprocess,sys
from concurrent.futures import ProcessPoolExecutor
EXTRA={'doorknob':'D AO R N AA B','blindfolded':'B L AY N D F OW L D IH D',"bravo's":'B R AA V OW Z','coughing':'K AO F IH NG','slippers':'S L IH P ER Z','mailbox':'M EY L B AA K S','mailman':'M EY L M AE N','weirder':'W IH R D ER','doorway':'D AO R W EY','hallway':'HH AO L W EY'}
def limpia(w): return re.sub(r"[^a-z']",'',w.lower()).strip("'")
def pista(p):
    from pocketsphinx import Decoder,get_model_path
    par=[x for x in open(f'voz/{p}.txt').read().split('\n') if x.strip()]
    pal=[(i,w,limpia(t)) for i,l in enumerate(par) for w in l.replace('—',' ').split() for t in w.replace('-',' ').split() if limpia(t)]
    pcm=subprocess.run(['ffmpeg','-v','error','-i',f'voz/{p}.mp3','-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout
    d=Decoder(lm=None,loglevel='FATAL',beam=1e-80,wbeam=1e-60,pbeam=1e-80)
    falta=[]
    for w in {x[2] for x in pal}:
        if d.lookup_word(w) is None:
            if w in EXTRA: d.add_word(w,EXTRA[w],True)
            else: falta.append(w)
    if falta: return p,'FALTAN '+str(falta)
    d.set_align_text(' '.join(x[2] for x in pal))
    d.start_utt(); d.process_raw(pcm,full_utt=True); d.end_utt()
    seg=[(s.word,s.start_frame/100,(s.end_frame+1)/100) for s in d.seg() if s.word[0] not in '<[(']
    if len(seg)!=len(pal): return p,f'DISTINTO {len(seg)} {len(pal)}'
    json.dump([[a[0],a[1],b[1],b[2]] for a,b in zip(pal,seg)],open(f'voz/{p}.json','w'))
    return p,f'ok {len(seg)} palabras, la mas larga {max(b[2]-b[1] for b in seg):.2f}s'
if __name__=='__main__':
    with ProcessPoolExecutor(4) as e:
        for r in e.map(pista,sys.argv[1:] or ['n1','n2','n3','n4','grandpa','brad','captain']): print(*r,flush=True)
