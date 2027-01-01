"""dtw.py: compara la voz que trae cada clip con la voz real y saca el mapa tiempo de voz -> tiempo del clip (mapa.json)."""
import json,glob,subprocess,sys,numpy as np
from scipy.signal import stft
from scipy.ndimage import median_filter,gaussian_filter1d
SR=16000;HOP=160
def au(f): return np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-ac","1","-ar",str(SR),"-f","f32le","-"]),np.float32)
def feat(x):
    _,_,Z=stft(x,SR,nperseg=512,noverlap=512-HOP);P=np.abs(Z)**2;fq=np.linspace(0,SR/2,257);m=lambda f:2595*np.log10(1+f/700)
    e=np.linspace(m(100),m(7500),27);B=np.array([np.interp(m(fq),[e[i],e[i+1],e[i+2]],[0,1,0]) for i in range(25)]);M=np.log(B@P+1e-7)
    M=np.maximum(M,M.max()-9);return ((M-M.mean())/M.std()).T
L={1:"J1",2:"R1",4:"R2",6:"D1",7:"R3",8:"A1",9:"R4",11:"A2",12:"R5",13:"A3",15:"R6",18:"J3",19:"J4",21:"R7",22:"R8"};R={}
R=json.load(open('mapa.json')) if len(sys.argv)>1 else {}   # dtw.py 21 22: solo esos clips
for i,l in L.items():
    if len(sys.argv)>1 and str(i) not in sys.argv[1:]: continue
    fs=sorted(glob.glob(f"vid/{i}_*.mp4"),key=lambda f:__import__('os').path.getmtime(f))
    a=feat(au("voice/linea_%s.mp3"%("H" if l=="R8" else l)));W=json.load(open("voice/linea_words.json"))[l];end=470 if l=="R8" else int(W[-1][2]*100)+4;a=a[:end]
    b=feat(au(fs[-1]));n,m=len(a),len(b);C=((a[:,None]-b[None])**2).mean(2)**.5
    D=np.full((n+1,m+1),1e9);D[0,:60]=np.arange(60)*.05
    bt=np.zeros((n+1,m+1),int)
    for x in range(1,n+1):
        for y in range(max(1,x-60),min(m,x+120)+1):
            o=(D[x-1,y-1],D[x-1,y]+.25,D[x,y-1]+.25);k=int(np.argmin(o));D[x,y]=o[k]+C[x-1,y-1];bt[x,y]=k
    y=int(np.argmin(D[n]));x=n;P=[]
    while x>0 and y>0:
        P.append((x-1,y-1));k=bt[x,y];x,y=(x-1,y-1) if k==0 else (x-1,y) if k==1 else (x,y-1)
    P=np.array(P[::-1]);ux=np.unique(P[:,0]);yy=np.array([P[P[:,0]==u,1].mean() for u in ux]);off=(yy-ux)/100
    off=gaussian_filter1d(median_filter(off,15),8);cs=np.mean([C[p[0],p[1]] for p in P])
    R[i]=dict(clip=fs[-1],linea=l,off=[round(float(v),3) for v in off[::5]])
    print(i,l,"costo %.2f"%cs,"desfase",[round(float(v),2) for v in off[::25]],"fin voz %.2f"%(end/100))
json.dump(R,open("mapa.json","w"))
