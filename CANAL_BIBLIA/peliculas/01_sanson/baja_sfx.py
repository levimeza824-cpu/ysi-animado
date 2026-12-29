import re,glob,os,subprocess
t=open(max(glob.glob("/root/.claude/projects/*/*.jsonl"),key=os.path.getmtime)).read().replace('\\"','"').replace('\\u0026','&')
N=dict(zip("8a07bf38 6b858452 5ca6acbc 7c4ae63a c1d40f90 1ae37538 78e1434f b4874d75 d3d378c9 19d76441 358beccb 2dbaabf2 ca5d12e4 a09265bf 389f27d2 7f3d4ae0 01d9af1d 52683831 774a2b22 cecd5f2b fc8a4350 d41aefbc".split(),"rugido leon zorro fuego derrumbe grieta risas panico fiesta madera cadenas molino soga batalla viento grillos tijeras monedas abejas trueno agua marcha".split()))
os.makedirs("sound",exist_ok=True)
for i,u in re.findall(r'"id":"epidemic_sound:([0-9a-f]{8})[^"]*","provider":"epidemic_sound","url":"([^"]+)"',t):
    if i in N and not os.path.exists(f"sound/{N[i]}.mp3"):subprocess.run(["curl","-sf","-o",f"sound/{N[i]}.mp3",u])
for n in N.values():print(n,subprocess.run(f"ffprobe -v error -show_entries format=duration -of csv=p=0 sound/{n}.mp3",shell=True,capture_output=True,text=True).stdout.strip(),end=" ")
