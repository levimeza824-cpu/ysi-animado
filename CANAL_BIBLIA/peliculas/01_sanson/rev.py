import subprocess,numpy as np,sys
from PIL import Image
f,a,b,st,o=sys.argv[1],*map(float,sys.argv[2:5]),sys.argv[5];c=[]
x=np.frombuffer(subprocess.check_output(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",f,"-vf",f"fps=1/{st},scale=320:180","-pix_fmt","rgb24","-f","rawvideo","-"]),np.uint8).reshape(-1,180,320,3)
n=6;r=-(-len(x)//n);g=np.zeros((r*182,n*322,3),np.uint8)
for i,z in enumerate(x):g[i//n*182:i//n*182+180,i%n*322:i%n*322+320]=z
Image.fromarray(g).save(o,quality=85);print(len(x))
