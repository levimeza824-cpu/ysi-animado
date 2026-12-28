"""zoom.py entrada salida z0 z1 cx cy : acercamiento lento sin saltos (para clips con la cámara quieta) o recorte de un ángulo más cercano"""
import sys,subprocess,numpy as np,cv2
e,s,z0,z1,cx,cy=sys.argv[1:]; z0,z1,cx,cy=map(float,(z0,z1,cx,cy))
F=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-i",e,"-vf","fps=24,scale=720:1280","-f","rawvideo","-pix_fmt","rgb24","-"]),np.uint8).reshape(-1,1280,720,3)
p=subprocess.Popen(["ffmpeg","-y","-v","error","-f","rawvideo","-pix_fmt","rgb24","-s","720x1280","-r","24","-i","-","-c:v","libx264","-crf","13","-preset","veryfast","-pix_fmt","yuv420p",s],stdin=subprocess.PIPE)
for i,f in enumerate(F):
    z=z0+(z1-z0)*i/len(F); x=min(max(cx*720,360/z),720-360/z); y=min(max(cy*1280,640/z),1280-640/z)
    p.stdin.write(cv2.warpAffine(f,np.float32([[z,0,360-z*x],[0,z,640-z*y]]),(720,1280),flags=cv2.INTER_CUBIC).tobytes())
p.stdin.close();p.wait()
