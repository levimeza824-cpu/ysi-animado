import numpy as np
from scipy.io import wavfile
r,v=wavfile.read('voice/voice_full48.wav');v=v.astype(float)/32768
n=240;e=20*np.log10(np.sqrt(np.mean(v[:len(v)//n*n].reshape(-1,n)**2,1))+1e-6)
print('caídas',[(round((i+1)*.005,2),round(e[i-1]),round(e[i+3])) for i in range(2,len(e)-5) if min(e[i-2:i+1])>-38 and max(e[i+2:i+5])<-55])
q=e<-38;i0=None;o=[]
for i,z in enumerate(list(q)+[False]):
    if z and i0 is None:i0=i
    if not z and i0 is not None:
        if i-i0>58:o.append((round(i0*.005,2),round((i-i0)*.005,2)))
        i0=None
print('silencios>.29',o)
