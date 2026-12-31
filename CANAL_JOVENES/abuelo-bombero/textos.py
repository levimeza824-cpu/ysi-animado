# saca del guion los textos por voz -> voz/<nombre>.txt
import re,os
os.makedirs('voz',exist_ok=True)
t=open('GUION.md').read().split('\n---\n')[1];esc=re.split(r'\n## ','\n'+t)[1:]
L=[];n=None
for e in esc:
    n=int(e.split('.')[0]);who=None
    for l in e.split('\n')[1:]:
        if not l or l[0]=='>' or (l[0]=='*' and l[1]!='*'):continue
        m=re.match(r'\*\*(\w+):\*\* (.*)',l)
        if m:who,l=m.groups()
        L.append((n,who,l))
P={'n1':(1,3),'n2':(4,7),'n3':(8,9),'n4':(10,12)}
X={'n2':"If you've ever been laughed at for being different, follow me right up here.",'n4':"Follow for more."}
for k,(a,b) in P.items():
    s='\n\n'.join(x for n,w,x in L if w=='Narrator' and a<=n<=b)
    if k in X:s+='\n\n'+X[k]
    open(f'voz/{k}.txt','w').write(s)
for w in ('Grandpa','Brad','Captain'):open(f'voz/{w.lower()}.txt','w').write('\n\n'.join(x for n,v,x in L if v==w))
open('voz/orden.txt','w').write('\n'.join(f'{n}|{w}|{x}' for n,w,x in L))
tot=0
for f in sorted(os.listdir('voz')):
    if f!='orden.txt':
        s=open('voz/'+f).read();tot+=len(s);print('=====',f,len(s));print(s)
print(tot)
