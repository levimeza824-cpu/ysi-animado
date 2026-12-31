import * as T from 'three';import {V,habla,figura,piedra,cielo,bone,ball,mat,cara} from './mundo.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||720),q=+Q.get('e');
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,W*16/9);document.body.style.margin=0;document.body.append(R.domElement);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;
const S=new T.Scene(),cam=new T.PerspectiveCamera(40,9/16,.05,900);let vivos=[];const pon=o=>{S.add(o);vivos.push(o);return o};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sv=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},mz=(a,b,t)=>a.clone().lerp(b,t),mx=(a,b,t)=>a+(b-a)*t;
const NAR=0xf07a1c,COL=[NAR,0x17a398,0xf2bf2b,0x8a5bd6,0x4caf50,0xe85d8f],PIEL=0xf6f3ec;
const pest=t=>{const u=t%3.1;return u>2.94&&u<3.06?.1:1};
// ---- cielo, suelo y luz: mood 0 atardecer, 1 noche, 2 amanecer
const mood=q>=6?(q===7?2:1):0;
const sky=mood===2?cielo([92,150,226],[255,196,150],[255,226,150],[255,244,222],[250,176,150],.5,[.25,.44]):mood===1?cielo([8,12,40],[24,32,88],[62,62,130],[70,74,140],[30,36,84],.56):cielo([58,60,132],[212,122,122],[255,190,110],[255,222,170],[186,108,132],.5,[.25,.455]);S.add(sky);
let noche=null;if(q===5||mood===1){if(q===5){noche=cielo([8,12,40],[24,32,88],[62,62,130],[70,74,140],[30,36,84],.56);noche.scale.setScalar(.95);noche.material.transparent=true;S.add(noche)}
  const p=[];let s=7;const r=()=>(s=s*16807%2147483647)/2147483647;for(let i=0;i<900;i++){const a=r()*6.283,h=r()*r()*1.4+.03;p.push(Math.cos(a)*Math.cos(h)*350,Math.sin(h)*350,Math.sin(a)*Math.cos(h)*350)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));var est=new T.Points(g,new T.PointsMaterial({color:0xffffff,size:2.2*W/720,sizeAttenuation:false,transparent:true,fog:false,toneMapped:false}));S.add(est)}
const st=piedra(mood===1?[104,108,140]:mood===2?[186,160,138]:[168,138,126],2048,true);st.repeat.set(9,9);const suelo=new T.Mesh(new T.PlaneGeometry(70,70),new T.MeshStandardMaterial({map:st,roughness:.95}));suelo.rotation.x=-Math.PI/2;suelo.receiveShadow=true;S.add(suelo);
S.fog=new T.Fog([0xf6b98a,0x2a3068,0xffdcae][mood],16,62);
const sol=new T.DirectionalLight([0xffbd78,0x8fa4ff,0xffdc9a][mood],[4.2,1.1,4.2][mood]);sol.position.set(-3.6,4,-6);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);Object.assign(sol.shadow.camera,{left:-7,right:7,top:7,bottom:-7,near:.1,far:40});sol.shadow.bias=-.0006;sol.shadow.normalBias=.015;sol.shadow.radius=5;S.add(sol,sol.target);
const hem=new T.HemisphereLight([0xffdcc4,0x97a4ff,0xfff0dc][mood],[0x8a6a80,0x363a66,0xa88a86][mood],[1.9,1.25,2.2][mood]);S.add(hem);
const fr=new T.DirectionalLight([0xf4e2ff,0xffdc9c,0xfff4e6][mood],[1.7,1.3,1.8][mood]);fr.position.set(2.5,3,7);S.add(fr);
// ---- particulas de luz
const GL=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,252,225,1)');g.addColorStop(.22,'rgba(255,205,90,.95)');g.addColorStop(1,'rgba(255,140,30,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return new T.CanvasTexture(c)})();
function luces(P,size=.16,o=1){if(!P.length)return;const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));pon(new T.Points(g,new T.PointsMaterial({map:GL,size,transparent:true,opacity:o,depthWrite:false,toneMapped:false,fog:false})))}
// ---- numeros gigantes con cara, brazos y piernas
const arc=(cx,cy,rx,ry,a,b,n)=>[...Array(n+1)].map((_,i)=>{const t=(a+(b-a)*i/n)*Math.PI/180;return [cx+rx*Math.cos(t),cy+ry*Math.sin(t)]});
const DIG={'0':[arc(0,.46,.2,.42,90,450,20)],'2':[[...arc(0,.66,.21,.22,165,-38,9),[-.2,.04],[.21,.04]]],'6':[arc(0,.28,.2,.24,0,360,16),[[.15,.88],[-.03,.82],[-.15,.62],[-.2,.3]]],'7':[[[-.21,.88],[.21,.88],[-.05,.04]]]};
const PIT=.6,RAD=.112;function rn(i){const x=Math.sin(i*127.1+3)*43758.5;return x-Math.floor(x)}
const pMat=(()=>{const t=piedra([176,168,170],1024,false);t.repeat.set(1,1);const x=t.image.getContext('2d');let s=5;const r=()=>(s=s*16807%2147483647)/2147483647;x.strokeStyle='#241f2c';for(let i=0;i<26;i++){let a=r()*1024,b=r()*1024;x.lineWidth=5+r()*7;x.beginPath();x.moveTo(a,b);for(let j=0;j<5;j++){a+=(r()-.5)*190;b+=(r()-.3)*150;x.lineTo(a,b)}x.stroke()}return new T.MeshStandardMaterial({map:t,roughness:.95})})();
const oMat=new T.MeshStandardMaterial({color:0xffc62e,roughness:.35,emissive:0xff9d00,emissiveIntensity:.42});
function numero(str,m){const g=new T.Group();g.userData.b=[];[...str].forEach((d,i)=>{const cx=(i-(str.length-1)/2)*PIT;DIG[d].forEach(l=>{for(let j=0;j<l.length-1;j++){const k=new T.Group(),a=V(cx+l[j][0],l[j][1]+RAD,0),b=V(cx+l[j+1][0],l[j+1][1]+RAD,0);bone(k,a,b,RAD,RAD,m,.016);k.userData.c=a.lerp(b,.5);k.userData.r=rn(g.userData.b.length);g.add(k);g.userData.b.push(k)}})});return g}
const N26=numero('2026',pMat),N27=numero('2027',oMat);
function ncara(g,k){const f=new T.Group();cara(f,V(0,.62,RAD+.015),.76,V(0,0,1),{plano:1,blanco:1,boca:1.35,...k});g.add(f);g.userData.f=f}
function usa(N,k){if(N.userData.f){N.remove(N.userData.f);N.userData.f.traverse(m=>m.geometry&&m.geometry.dispose())}N.userData.f=null;if(k)ncara(N,k);if(!N.parent)S.add(N);return N}
// ---- persona en coordenadas propias: mira a +z, luego se gira y se ubica
function P(o){const s=o.s||1,h=o.head||1.08,ph=o.ph||0,an=o.anda??0,b=an*Math.abs(Math.sin(ph))*.03*s,hy=(o.hy??.84)*s+b,le=o.incl||0,nk=V(0,hy+.55*s*Math.cos(le),.55*s*Math.sin(le));
 const pie=k=>V((k?.07:-.07)*s,.07*s+Math.max(0,-Math.sin(ph+(k?Math.PI:0)))*.12*s*an,Math.cos(ph+(k?Math.PI:0))*.2*s*an);const sw=Math.sin(ph)*.2*s*an;
 const g=figura({color:PIEL,scarf:o.col??NAR,s,head:h,hip:V(0,hy,0),neck:nk,right:V(1,0,0),fL:pie(0),fR:pie(1),hL:V(-.2*s,hy+.02*s,.05*s-sw),hR:V(.2*s,hy+.02*s,.05*s+sw),dL:V(0,-1,.2),dR:V(0,-1,.2),sL:V(0,0,1),sR:V(0,0,1),tail:.6,wind:V(o.wx??-.5,.02,-.7),t:o.t,mira:o.mira||V(0,-.1,1),...o.x,cara:o.cara});
 if(o.giro)g.rotation.x=o.giro;const G=new T.Group();G.add(g);G.position.set(o.px||0,o.py||0,o.pz||0);G.rotation.y=o.yaw||0;return pon(G)}
const triste=(t,k={})=>({ojo:.8*pest(t),ceja:.1,tri:1.15,son:-1.05,ancho:.8,llora:t,...k}),feliz=(t,k={})=>({ojo:1.05*pest(t),ceja:.7,son:1.15,ancho:1.15,...k});
const MAD=mat(0x8a5a30,.85),MA2=mat(0xb07a42,.85);
function caja(g,w,h,d,y,m){const a=new T.Mesh(new T.BoxGeometry(w,h,d),m);a.position.y=y;a.castShadow=a.receiveShadow=true;const e=new T.Mesh(new T.BoxGeometry(w+.03,h+.03,d+.03),new T.MeshBasicMaterial({color:0x10131c,side:T.BackSide}));e.position.y=y;g.add(a,e)}
const CS=.86,PY=1.41*CS;
function andas(x,y,z,rz=0,rx=0){const g=new T.Group();for(const s of [-1,1])bone(g,V(s*.46,0,-1.35),V(s*.46,0,1.35),.045,.045,MA2,.01);caja(g,1.15,.08,.8,.08,MAD);caja(g,.95,.34,.55,.28,MA2);g.position.set(x,y,z);g.rotation.set(rx,0,rz);pon(g);return g}
function cortejo(t,z0,v,o={}){const z=z0+v*t,w=6.2,tr=o.trop?Math.exp(-(((t-o.trop)/.28)**2)):0,by=Math.abs(Math.sin(t*w))*.024-tr*.13,rz=Math.sin(t*w)*.016+tr*.09;
 andas(0,PY+by,z,rz);const N=usa(N26,{ojo:.05,ceja:-.2,tri:.9,son:-.45});N.position.set(Math.sin(-rz)*.45,PY+.46+by,z);N.rotation.set(0,0,rz*1.6);N.scale.setScalar(1);
 for(let i=0;i<6;i++){const s=i%2?1:-1,k=(i>>1)-1,px=s*.63;const c=o.cae===i?tr:0;P({s:CS,col:COL[i],px,pz:z+k*.82,ph:t*w+(i>>1)*.5+(s>0?.35:0),anda:1,t:t+i*.7,incl:.1+c*.25,hy:.84-c*.08,
   x:{[s<0?'hR':'hL']:V(-s*.17*CS,1.41*CS+by,.2),[s<0?'eR':'eL']:V(-s*.6,-1,.3),[s<0?'dR':'dL']:V(-s*.2,.3,.7),[s<0?'cR':'cL']:.8},mira:V(s*.12,-.32+Math.sin(t*2+i)*.05,1),cara:triste(t+i*.37,{abre:i%3===0?.32+.15*Math.sin(t*7+i):0})})}
 return z}
function nino(o){return P({s:.55,head:1.24,...o})}
let cuadro;const vis=N=>N.userData.b.forEach(b=>b.visible=true);
if(q===1){vis(N26);cuadro=t=>{const z=cortejo(t,0,.62);nino({pz:z+2.05,t,ph:t*8,anda:1,cara:triste(t+.2,{abre:.3+.2*Math.sin(t*6)}),mira:V(.1,-.15,1),x:{hL:V(-.06,.93,.2),dL:V(.4,.8,-.2),eL:V(-1,-.5,.3)}});
  cam.fov=44;cam.position.set(1.0-t*.12,1.0,z+7.0-t*.25);cam.lookAt(0,1.5,z)}}
if(q===2){vis(N26);cuadro=t=>{const z=cortejo(t,0,.62,{trop:1.9,cae:1});nino({pz:z+2.05,t,ph:t*8,anda:1,cara:triste(t)});
  cam.fov=36;cam.position.set(4.7-t*.1,1.05,z+2.9-t*.75);cam.lookAt(.35,1.42,z+.35-t*.1)}}
if(q===3){vis(N26);cuadro=t=>{const w=sv(1.2,1.7,t)*(1-sv(3.0,3.5,t)),y=Math.sin(t*9)*.02*w; // el niño se seca las lagrimas
  andas(.1,.14,-2.9);const N=usa(N26,{ojo:.05,ceja:-.2,tri:.8,son:-.3});N.position.set(.1,.6,-2.9);N.rotation.set(0,0,0);
  nino({t,hy:.84,incl:.06,cara:triste(t,{ojo:w>.5?.1:.8*pest(t),abre:.18+.12*Math.sin(t*5),son:-1.2}),mira:V(.18,-.12,1),x:{hR:mz(V(.2,.42,.1),V(.13+y,.90,.27),w),dR:mz(V(0,-1,.2),V(-.6,.5,-.1),w),eR:V(1,-.5,.2)}});
  for(let i=0;i<4;i++)P({s:CS,col:COL[i],px:[-.62,.66,-1.0,1.05][i],pz:[-1.0,-1.1,-1.9,-2.0][i],yaw:[.5,-.5,.7,-.7][i],t:t+i,incl:.12,mira:V(0,-.45,1),cara:triste(t+i*.4)});
  cam.fov=33;cam.position.set(.45-t*.1,1.0,3.5-t*.17);cam.lookAt(.02,.98,0)}}
const GR=(t,dl=0)=>{for(let i=0;i<6;i++){const s=i%2?1:-1,k=i>>1;P({s:CS,col:COL[i],px:s*(1.36+k*.16),pz:.95-k*.78,yaw:-s*(1.15-k*.1),t:t+i*.6,incl:.1,hy:.84,mira:V(0,-.05,1),cara:triste(t+i*.4,dl?{son:-.5}:{})})}};
if(q===4){vis(N26);cuadro=t=>{ // "No te vayas" -> abrazo -> habla el 2026
  const ab=sv(.2,1,t),ap=sv(2.1,3.0,t),hb=t>4.0&&t<10.2,m=habla(t*.62,hb)*(t>7.3&&t<7.9?.05:1);andas(0,.14,0);
  const N=usa(N26,{ojo:.05+.75*ab*pest(t),ceja:.2,tri:.85,son:.55,abre:m,ancho:.95,mx:-.1+.1*Math.sin(t*.7),my:-.7});N.position.set(0,.6,0);N.rotation.set(sv(2.4,3.6,t)*.12,0,Math.sin(t*1.3)*.012);
  const ar=sv(2.8,3.9,t),br=new T.Group();for(const s of [-1,1]){const a=V(s*.95,1.02,.08),h=mz(V(s*1.12,.62,.35),s<0?V(-.5,.86,1.2):V(.95,.95+Math.sin(t*2.6)*.07*(hb?1:.2),.62),ar),c=a.clone().lerp(h,.5).add(V(s*.3,-.08,.12));bone(br,a,c,.062,.056,pMat,.012);bone(br,c,h,.056,.05,pMat,.012);ball(br,h,.085,pMat,.012)}pon(br);
  const kz=mx(1.85,.95,ap),mv=ap>0&&ap<1;nino({px:-.66*ap,pz:kz,yaw:Math.PI-.25*ap,ph:t*10,anda:mv?1:0,t,incl:.08,mira:V(mx(-.3,-.95,ar),mx(.4,.3,ap),1),cara:triste(t,{abre:habla(t,t>.95&&t<1.9)||.02}),x:{hL:mz(V(-.13,.5,.1),V(-.34,.72,.38),ap),hR:mz(V(.13,.5,.1),V(.34,.72,.38),ap),dL:V(-.5,.4,1),dR:V(.5,.4,1)}});GR(t);
  const c2=t>=4;if(!c2){cam.fov=50;cam.position.set(-.9+t*.08,1.25,6.2-t*.14);cam.lookAt(0,1.12,.3)}else{const u=t-4;cam.fov=46;cam.position.set(.75-u*.08,1.2,4.9-u*.1);cam.lookAt(-.2,1.1,.2)}}}
if(q===5){cuadro=t=>{ // se vuelve luz
  const n=sv(.8,4.6,t);noche.material.opacity=n;est.material.opacity=n;sol.intensity=mx(4.2,.9,n);sol.color.set(0xffbd78).lerp(new T.Color(0x8fa4ff),n);hem.intensity=mx(1.9,1.1,n);hem.color.set(0xffdcc4).lerp(new T.Color(0x97a4ff),n);S.fog.color.set(0xf6b98a).lerp(new T.Color(0x2a3068),n);fr.intensity=mx(1.7,1.0,n);
  andas(0,.14,0);const pr=sv(.4,3.6,t)*1.35,N=usa(N26,pr<.42?{ojo:.8*pest(t),ceja:.4,tri:.6,son:1.1,my:-.5}:null);N.position.set(0,.6,0);N.rotation.set(.05,0,0);const L=[];
  N.userData.b.forEach((b,i)=>{const th=(1-b.userData.c.y)*.6+b.userData.r*.4;b.visible=pr<th;if(!b.visible){const age=t-(.4+3.2*cl(th/1.35));for(let j=0;j<4;j++){const a=age*(.8+rn(i*9+j)*.7),c=b.userData.c;L.push(c.x+Math.sin(a*1.6+i+j)*.22*a+(rn(i*5+j)-.5)*.25,.6+c.y+a*a*.05+a*.3+(rn(i*3+j)-.5)*.2,Math.cos(a*1.3+j*2+i)*.2*a)}}});luces(L,.3);
  if(L.length){const p=pon(new T.PointLight(0xffc860,6*Math.sin(cl(t/5.6)*Math.PI),9));p.position.set(0,1.6+t*.3,.8)}
  nino({px:-.66,pz:1.25,yaw:Math.PI-1.0*sv(3.2,4.0,t),t,mira:V(-.35,mx(.35,.75,sv(1,3.4,t)),1),cara:triste(t,{son:mx(-.9,.35,sv(3,4,t)),abre:habla(t,t>4.1&&t<4.9)}),x:{hR:mz(V(.13,.5,.1),V(.28,1.05,.22),sv(1.4,2.2,t)),dR:V(.1,1,.1),cR:.05}});GR(t,1);
  cam.fov=50;cam.position.set(.7-t*.08,.85+t*.02,6.0-t*.14);cam.lookAt(0,1.25+sv(1,4.5,t)*.35,.2)}}
if(q===6){cuadro=t=>{ // nace el 2027
  const pr=sv(.3,1.7,t),N=usa(N27,t>1.75?{ojo:cl((t-1.75)*5)*1.05*pest(t+.4),ceja:1,son:1.25,ancho:1.15,abre:t>1.95&&t<2.9?.75:.12,mx:-.05,my:-.8}:null);const pop=t>1.6?1+Math.exp(-(t-1.6)*5)*Math.sin((t-1.6)*16)*.16:1,sa=t>1.95&&t<3.2?Math.abs(Math.sin((t-1.95)*7.5))*.16:0;
  N.scale.set(1/Math.sqrt(pop),pop,1);N.position.set(0,.08+sa,0);N.rotation.set(0,0,Math.sin(t*3)*.03*(t>1.8));const L=[];
  N.userData.b.forEach((b,i)=>{const th=b.userData.c.y*.6+b.userData.r*.4;b.visible=pr>=th;for(let j=0;j<3;j++){const k=1-sv(th*1.4-.35,th*1.4+.3,t),c=b.userData.c;if(k>.01||j===0){const a=t*1.3+i+j*2,rr=k*2.2+(k<=.01?.55+.5*rn(i):0);L.push(c.x+Math.cos(a)*rr,c.y+.1+k*1.6+(k<=.01?Math.sin(t*2+i)*.35+.15:0),Math.sin(a)*rr+.1)}}});luces(L,.17,.95);
  const p=pon(new T.PointLight(0xffc24a,5+9*pr,10));p.position.set(0,1.3,1.5);const rs=sv(3.0,3.6,t),j=sv(1.9,2.3,t);
  nino({pz:1.45,px:-.8,yaw:Math.PI-.35*sv(2.3,2.9,t),t,mira:V(-.75,.25,1),cara:t<1.9?triste(t,{son:.0,ojo:1.1,ceja:1,tri:.7,abre:.25}):feliz(t,{abre:habla(t,t>3.5&&t<4.6)||(t<2.8?.5:.05),llora:undefined}),x:{hL:mz(V(-.13,.5,.1),V(-.27,1.08,.25),rs),hR:mz(V(.13,.5,.1),V(.27,1.08,.25),rs),dL:mz(V(0,-1,.2),V(-.2,1,.2),rs),dR:mz(V(0,-1,.2),V(.2,1,.2),rs),cL:.05,cR:.05}});
  for(let i=0;i<6;i++){const s=i%2?1:-1,k=i>>1;P({s:CS,col:COL[i],px:s*(1.45+k*.16),pz:.8-k*.78,yaw:-s*(1.15-k*.1),t:t+i*.6,mira:V(0,.0,1),cara:t<2+i*.12?triste(t,{ojo:1.1,ceja:1,son:0,abre:.3}):feliz(t+i*.5,{abre:.35})})}
  cam.fov=50;cam.position.set(.6-t*.07,1.0,6.2-t*.13);cam.lookAt(-.2,1.12,.2)}}
if(q===7){vis(N27);const E=1.72;cuadro=t=>{ // el 2027 los carga a todos
  const w=5.2,ph=t*w,z=t*.62,by=Math.abs(Math.sin(ph))*.07,Y=.72+by,rz=Math.sin(ph)*.022,hb=t>.6&&t<3.6;const N=usa(N27,{ojo:1.02*pest(t),ceja:.8,son:1.2,ancho:1.1,abre:habla(t*.75,hb)||.02,my:hb?.15:0});N.scale.setScalar(E);N.position.set(0,Y,z);N.rotation.set(0,0,rz);
  const g=new T.Group();for(const s of [-1,1]){const a=ph+(s>0?Math.PI:0),f=V(s*.42,.13+Math.max(0,-Math.sin(a))*.24,z+Math.cos(a)*.34),h=V(s*.42,Y+.2,z),k=h.clone().lerp(f,.5).add(V(s*.04,.03,.16));bone(g,h,k,.15,.14,oMat,.016);bone(g,k,f,.14,.13,oMat,.016);bone(g,f,f.clone().add(V(s*.03,-.02,.24)),.15,.17,oMat,.016);
    const A=V(s*1.78,Y+1.12,z+.05),H=V(s*2.02,Y+1.0+Math.sin(ph)*.03*s,z+.72),C=V(s*2.22,Y+.72,z+.3);bone(g,A,C,.1,.09,oMat,.014);bone(g,C,H,.09,.085,oMat,.014);ball(g,H,.17,oMat,.014)}pon(g);
  const top=Y+(.92+RAD*2)*E,pos=[-1.55,-.52,.02,.55,1.5],who=[0,-1,1,2,3];pos.forEach((x,i)=>{const yy=top+x*Math.tan(rz)-.02,k=who[i],hh=Math.sin(t*5+i)*.05;
    if(k<0)nino({px:x,py:top-.03,pz:z,ph:0,t,mira:V(.05,.1,1),cara:feliz(t,{abre:.55+.2*Math.sin(t*6)}),x:{hL:V(-.33,1.1+hh,.05),hR:V(.33,1.1-hh,.05),dL:V(-.4,1,0),dR:V(.4,1,0),cL:0,cR:0}});
    else P({s:.62,head:1.14,col:COL[k],px:x*.98,py:yy-.44*.62-(i===2?.27:0),pz:z,hy:.5,t:t+i,mira:V(-x*.12,.0,1),cara:feliz(t+i*.6,{abre:.3+.2*Math.sin(t*5+i*2)}),x:{fL:V(-.09,.02,.33),fR:V(.09,.02,.33),kL:V(0,1,.6),kR:V(0,1,.6),...(i%2?{hR:V(.3,.92+hh,.05),dR:V(.3,1,0),cR:0}:{hL:V(-.3,.92+hh,.05),dL:V(-.3,1,0),cL:0})}})});
  for(const [s,k] of [[-1,4],[1,5]])P({s:.58,head:1.14,col:COL[k],px:s*2.02,py:Y+1.13+Math.sin(ph)*.03*s-.42*.58,pz:z+.72,hy:.5,t:t+k,mira:V(-s*.2,.05,1),cara:feliz(t+k,{abre:.4}),x:{fL:V(-.08,.02,.3),fR:V(.08,.02,.3),kL:V(0,1,.6),kR:V(0,1,.6),[s<0?'hL':'hR']:V(s*.28,.88+Math.sin(t*7+k)*.05,.05),[s<0?'dL':'dR']:V(s*.3,1,0)}});
  cam.fov=48;cam.position.set(-1.0+t*.14,1.05+t*.05,z+(t<3.8?6.9-t*.08:9.9-(t-3.8)*.08));cam.lookAt(-.05,t<3.8?1.95:2.05,z)}}
window.dibuja=t=>{for(const o of vivos){S.remove(o);o.traverse(m=>m.geometry&&m.geometry.dispose())}vivos=[];cuadro(t);cam.updateProjectionMatrix();R.render(S,cam)};document.title='listo';
