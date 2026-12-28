"""Planos del caso: (id, inicio, clip, línea o None, palabras de la línea). Cada clip hablado puede dar varios planos."""
import json,os
H=os.path.dirname(os.path.abspath(__file__))
P=[(1,"T1",1),(2,"D1",2),(3,"T2",3),(4,"D2",2),(5,"D3",4),(6,"R1",5),(7,"D4",6),(8,"R2",7,0,9),(9,"R2",8,9),(10,"D5",6),(11,"R3",9),(12,"D6",10),(13,"R4",9),(14,"D7",11),(15,"D8",12),
(16,"M1",13),(17,"D9",14),(18,"M2",13),(19,"D10",14),(20,"M3",15,0,9),(21,"M3",16,9),(22,"R5",17),(23,"T3",19),(24,"D11",20),(25,"T4",21),(26,"D12",20),(27,"T5",22),(28,"D13",23),(29,"T6",24),(30,76.92,25),
(31,"T7",26),(32,"D14",27),(33,"T8",28),(34,"D15",27),(35,"T9",26),(36,"D16",27),(37,"T10",29),(38,"D17",30),(39,"T11",28),(40,"T15",32),(41,"M4",33),(42,"J1",34),(43,"D18",35),(44,"T12",36),(45,"J2",37),(46,"D19",38),(47,"T13",39),(48,"D20",38),(49,"J3",41),(50,"D21",35),(51,"J4",41),(52,"D23",42),(53,"R8",43),(54,"T14",44),(55,"D22",45),(56,"R6",46,0,4),(57,"R6",47,4),(58,"W1",49),(59,151.2,48)]
MUDO={8,16,25,47,48}
S=[(p[0],p[1],None,0,"","clip" if p[2] in MUDO else p[1]) for p in P]
if __name__=="__main__":
    LW=json.load(open(H+"/voice/linea_words.json")); L={}
    for x in json.load(open(H+"/voice/lineas.json")): 
        x=x if isinstance(x,(list,tuple)) else [x["id"],x["ini"],x["fin"]]; L[x[0]]=x[1]
    T=[];PW={}
    for p in P:
        i,l=p[0],p[1]; a,b=(p[3],p[4] if len(p)>4 else None) if len(p)>3 else (0,None)
        t0=l if isinstance(l,float) else L[l]+(LW[l][a][1]-.04 if a else 0)
        T.append([i,round(max(0,t0),3)])
        if p[2] not in MUDO: PW[i]=[[w,round(L[l]+x-t0,3),round(L[l]+y-t0,3)] for w,x,y in LW[l][a:b]]
    T[0][1]=0.0; T.append(["end",155.07]); json.dump(T,open(H+"/times.json","w")); json.dump(PW,open(H+"/voice/plano_words.json","w"),ensure_ascii=False)
    print([ (a[0],round(b[1]-a[1],2)) for a,b in zip(T,T[1:])])
