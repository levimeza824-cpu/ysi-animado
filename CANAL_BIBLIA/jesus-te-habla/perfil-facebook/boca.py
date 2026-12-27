"""boca.py clip.mp4 "palabra@a-b …(clip)" "palabra@a-b …(voz)" fin salida.mp4 : ajusta la boca del clip a la voz real, palabra por palabra (24 cuadros/s, 'fin' = segundos de salida)."""
import sys,re,subprocess,difflib,numpy as np,cv2
from scipy.ndimage import gaussian_filter1d
o,cw,vw,fin,sal=sys.argv[1:]; fin=float(fin)
P=lambda s:[(re.sub(r"\W","",a).lower(),float(b),float(c)) for a,b,c in re.findall(r"(\S+)@([\d.]+)-([\d.]+)",s)]
c,v=P(cw),P(vw); X,Y=[],[]
for t,i1,i2,j1,j2 in difflib.SequenceMatcher(None,[w[0] for w in v],[w[0] for w in c],autojunk=False).get_opcodes():
    if t=="equal": X+=[w[k] for w in v[i1:i2] for k in(1,2)]; Y+=[w[k] for w in c[j1:j2] for k in(1,2)]
    else: print("OJO",t,v[i1:i2],c[j1:j2])
x,y=[X[1]],[Y[1]]                 # la 1.ª palabra se alinea por su final (whisper la pone en 0)
for a,b in zip(X[2:],Y[2:]):
    if a>x[-1]+.06 and b>y[-1]+.02: x.append(a);y.append(b)
x=[x[0]-9]+x+[x[-1]+9]; y=[y[0]-9]+y+[y[-1]+9]
F=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",o,"-vf","fps=24,scale=720:1280","-f","rawvideo","-pix_fmt","rgb24","-"]),np.uint8).reshape(-1,1280,720,3)
n=int(round(fin*24)); m=gaussian_filter1d(np.interp(np.arange(-24,n+24)/24,x,y),1.6)[24:-24]*24; L=len(F)-1
m=np.abs(m); m=np.where(m>L,2*L-m,m)
d=cv2.DISOpticalFlow_create(1); G=lambda i:cv2.cvtColor(F[i],cv2.COLOR_RGB2GRAY); yy,xx=np.mgrid[0:1280,0:720].astype(np.float32)
R=lambda im,f,k:cv2.remap(im,xx+f[...,0]*k,yy+f[...,1]*k,1,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","720x1280","-r","24","-i","-","-c:v","libx264","-crf","13","-preset","veryfast","-pix_fmt","yuv420p",sal],stdin=subprocess.PIPE)
for u in m:
    i=min(int(u),L-1); w=float(u-i)
    if w<.06: z=F[i]
    elif w>.94: z=F[i+1]
    else: a,b=G(i),G(i+1); z=np.clip(R(F[i],d.calc(a,b,None),-w)*(1-w)+R(F[i+1],d.calc(b,a,None),-(1-w))*w,0,255).astype(np.uint8)
    p.stdin.write(z.tobytes())
p.stdin.close();p.wait(); q=np.diff(m); print(sal,n,"cuadros; velocidad",q.min().round(2),"a",q.max().round(2),"| clip usado",(m.min()/24).round(2),"-",(m.max()/24).round(2),"de",round(L/24,2))
