import subprocess,numpy as np,json
R=lambda f:np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",f,"-ar","48000","-ac","1","-f","f32le","-"]),np.float32).copy()
def lufs(f):
    o=subprocess.run(["ffmpeg","-hide_banner","-i",f,"-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr
    return float([l for l in o.splitlines() if "I:" in l][-1].split()[1])
g={"n":10**((-18-lufs("voice/nina_orig.mp3"))/20),"j":10**((-18-lufs("voice/jesus_orig.mp3"))/20)}
t=0;y=[];T={}
for k in "n1 j1 n2 j2 j3 n3 j4 j5 n4 j6 j7 j8 j9".split():
    x=R(f"voice/t/{k}.mp3"); a=np.abs(x); i=np.where(a>a.max()*.03)[0]; x=x[max(0,i[0]-2400):i[-1]+3800]*g[k[0]]
    T[k]=[round(t,2),round(t+len(x)/48000,2)]; y.append(x); p=np.zeros(int(.1*48000),np.float32); y.append(p); t+=len(x)/48000+.1
y=np.concatenate(y+[np.zeros(48000,np.float32)]); json.dump(T,open("voice/turnos.json","w")); print(T,round(len(y)/48000,2),abs(y).max())
subprocess.run(["ffmpeg","-y","-v","error","-f","f32le","-ar","48000","-ac","1","-i","-","-af","alimiter=limit=0.9:level=false","voice/voice.wav"],input=y.astype(np.float32).tobytes())
