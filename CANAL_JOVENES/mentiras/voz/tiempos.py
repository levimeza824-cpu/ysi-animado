# recorta pausas (>max) y saca el tiempo de cada palabra. python tiempos.py carpeta_modelo
import numpy as np,subprocess,sys,json,glob,wave,sherpa_onnx as so
R=48000;x=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','original.mp3','-f','f32le','-ac','1','-ar',str(R),'-'],capture_output=True).stdout,np.float32).copy()
h=480;e=np.array([np.sqrt((x[i:i+h]**2).mean()) for i in range(0,len(x)-h,h)]);q=e<e.max()*.022
MX=26;out=[];i=0
while i<len(q):
    j=i
    while j<len(q) and q[j]==q[i]:j+=1
    s=x[i*h:j*h]
    if q[i] and j-i>MX:
        k=MX*h//2;a,b=s[:k].copy(),s[-k:].copy();f=480;a[-f:]*=np.linspace(1,0,f);b[:f]*=np.linspace(0,1,f);s=np.r_[a,b]
    out.append(s);i=j
y=np.concatenate(out);y=y/np.abs(y).max()*.9;print('antes',len(x)/R,'ahora',len(y)/R)
w=wave.open('voz.wav','wb');w.setparams((1,2,R,0,'NONE',''));w.writeframes((y*32767).astype(np.int16).tobytes());w.close()
z=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i','voz.wav','-f','f32le','-ac','1','-ar','16000','-'],capture_output=True).stdout,np.float32)
g=lambda p:glob.glob(sys.argv[1]+'/*/'+p)[0]
r=so.OfflineRecognizer.from_transducer(encoder=g('enc*'),decoder=g('dec*'),joiner=g('join*'),tokens=g('tokens.txt'),num_threads=4)
W=[]
for a in range(0,int(len(z)/16000)+1,10):
    s0=max(0,a-1.5);s=r.create_stream();s.accept_waveform(16000,z[int(s0*16000):int((a+11.5)*16000)]);r.decode_stream(s)
    for tk,t in zip(s.result.tokens,s.result.timestamps):
        T=t+s0
        if a<=T<a+10:
            if tk.startswith(' ') or not W or tk.startswith('▁'):W.append([tk.strip(' ▁'),round(T,2)])
            else:W[-1][0]+=tk
json.dump(W,open('palabras.json','w'));print(' '.join(f'{a}@{b}' for a,b in W))
