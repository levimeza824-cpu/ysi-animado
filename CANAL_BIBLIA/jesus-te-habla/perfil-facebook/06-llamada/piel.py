"""piel.py: baja el rojo exagerado alrededor de los ojos en b5"""
import cv2,numpy as np,subprocess
c=cv2.VideoCapture("vid/b5.mp4"); p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s","720x1280","-r","24","-i","-","-c:v","libx264","-crf","12","-preset","veryfast","-pix_fmt","yuv420p","tmp/b5p.mp4"],stdin=subprocess.PIPE)
while 1:
    ok,f=c.read()
    if not ok: break
    l=cv2.cvtColor(f.astype(np.float32)/255,cv2.COLOR_BGR2LAB); A=l[...,1]; ex=np.clip(A-17,0,None); l[...,1]=A-ex*.85; l[...,0]+=cv2.GaussianBlur(ex,(0,0),2)*.35
    p.stdin.write((np.clip(cv2.cvtColor(l,cv2.COLOR_LAB2BGR),0,1)*255).astype(np.uint8).tobytes())
p.stdin.close(); p.wait()
