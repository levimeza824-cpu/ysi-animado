import {BOCA} from './voces.js';const vz=(id,t)=>{const v=BOCA[id],k=(t-v[0])*24,i=Math.floor(k);if(k<0||i>=v[1].length)return 0;return v[1][i]};
import * as T from 'three';import {V,habla,figura,piedra,cielo,bone,ball,mat,cara} from './mundo.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||720),q=+Q.get('e');
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,W*16/9);document.body.style.margin=0;document.body.append(R.domElement);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;
const S=new T.Scene(),cam=new T.PerspectiveCamera(40,9/16,.05,900);let vivos=[];const pon=o=>{S.add(o);vivos.push(o);return o};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sv=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},mz=(a,b,t)=>a.clone().lerp(b,t),mx=(a,b,t)=>a+(b-a)*t;
const NAR=0xf07a1c,COL=[NAR,0x17a398,0xf2bf2b,0x8a5bd6,0xd94b4b,0xe85d8f],PIEL=0xf6f3ec;
const pest=t=>{const u=t%3.1;return u>2.94&&u<3.06?.1:1};
// ---- cielo, suelo y luz: mood 0 atardecer, 1 noche, 2 amanecer
const mood=q>=6?(q===7?2:1):0;
const sky=mood===2?cielo([92,150,226],[255,196,150],[255,226,150],[255,244,222],[250,176,150],.5,[.25,.44]):mood===1?cielo([8,12,40],[24,32,88],[62,62,130],[70,74,140],[30,36,84],.56):cielo([58,60,132],[212,122,122],[255,190,110],[255,222,170],[186,108,132],.5,[.25,.455]);S.add(sky);
let noche=null;if(q===5||mood===1){if(q===5){noche=cielo([8,12,40],[24,32,88],[62,62,130],[70,74,140],[30,36,84],.56);noche.scale.setScalar(.95);noche.material.transparent=true;noche.material.depthWrite=false;noche.renderOrder=-2;S.add(noche)}
  const p=[];let s=7;const r=()=>(s=s*16807%2147483647)/2147483647;for(let i=0;i<900;i++){const a=r()*6.283,h=r()*r()*1.4+.03;p.push(Math.cos(a)*Math.cos(h)*350,Math.sin(h)*350,Math.sin(a)*Math.cos(h)*350)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));var est=new T.Points(g,new T.PointsMaterial({color:0xffffff,size:2.2*W/720,sizeAttenuation:false,transparent:true,fog:false,toneMapped:false}));S.add(est)}
const st=piedra(mood===1?[104,108,140]:mood===2?[186,160,138]:[168,138,126],2048,true);st.repeat.set(9,9);const suelo=new T.Mesh(new T.PlaneGeometry(70,70),new T.MeshStandardMaterial({map:st,roughness:.95}));suelo.rotation.x=-Math.PI/2;suelo.receiveShadow=true;S.add(suelo);
S.fog=new T.Fog([0xf6b98a,0x2a3068,0xffdcae][mood],16,62);
const sol=new T.DirectionalLight([0xffbd78,0x8fa4ff,0xffdc9a][mood],[4.2,1.1,4.2][mood]);sol.position.set(-3.6,4,-6);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);Object.assign(sol.shadow.camera,{left:-7,right:7,top:7,bottom:-7,near:.1,far:40});sol.shadow.bias=-.0006;sol.shadow.normalBias=.015;sol.shadow.radius=5;S.add(sol,sol.target);
const hem=new T.HemisphereLight([0xffdcc4,0x97a4ff,0xfff0dc][mood],[0x8a6a80,0x363a66,0xa88a86][mood],[1.9,1.25,2.2][mood]);S.add(hem);
const fr=new T.DirectionalLight([0xf4e2ff,0xffdc9c,0xfff4e6][mood],[1.7,1.3,1.8][mood]);fr.position.set(2.5,3,7);S.add(fr);
// ---- particulas de luz
const GL=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,252,225,1)');g.addColorStop(.22,'rgba(255,205,90,.95)');g.addColorStop(1,'rgba(255,140,30,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return new T.CanvasTexture(c)})();
function luces(P,size=.16,o=1){if(!P.length)return;const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));pon(new T.Points(g,new T.PointsMaterial({map:GL,size,transparent:true,opacity:o,depthWrite:false,toneMapped:false,fog:false}))).renderOrder=3}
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
const VER=0x35b54a,GRIS=new T.Color(0x6d7080);let vida=q===7?1:0;const ORO=new T.Color(0xf5b52a),tono=c=>GRIS.clone().lerp(ORO,vida).getHex();const ropa=o=>o.col===undefined?{camisa:0x2f6fe0,pantalon:0x33303c,zapato:0xd8262e}:{camisa:new T.Color(0x4b4e5c).lerp(new T.Color(0xb9bcc8),vida).getHex(),pantalon:0x2c2d38,zapato:0x1d1e26};
function P(o){const s=o.s||1,h=o.head||1.08,ph=o.ph||0,an=o.anda??0,b=an*Math.abs(Math.sin(ph))*.03*s,hy=(o.hy??.84)*s+b,le=o.incl||0,nk=V(0,hy+.55*s*Math.cos(le),.55*s*Math.sin(le));
 const pie=k=>V((k?.07:-.07)*s,.07*s+Math.max(0,-Math.sin(ph+(k?Math.PI:0)))*.12*s*an,Math.cos(ph+(k?Math.PI:0))*.2*s*an);const sw=Math.sin(ph)*.2*s*an;
 const g=figura({color:PIEL,ropa:o.ropa||ropa(o),scarf:o.oro?0xf5b52a:o.col!==undefined?tono(o.col):VER,s,head:h,hip:V(0,hy,0),neck:nk,right:V(1,0,0),fL:pie(0),fR:pie(1),hL:V(-.2*s,hy+.02*s,.05*s-sw),hR:V(.2*s,hy+.02*s,.05*s+sw),dL:V(0,-1,.2),dR:V(0,-1,.2),tail:.6,wind:V(o.wx??-.5,.02,-.7),t:o.t,mira:o.mira||V(0,-.1,1),...o.x,cara:o.cara});
 if(o.giro)g.rotation.x=o.giro;const G=new T.Group();G.add(g);G.position.set(o.px||0,o.py||0,o.pz||0);G.rotation.y=o.yaw||0;return pon(G)}
const triste=(t,k={})=>({ojo:.8*pest(t),ceja:.1,tri:1.15,son:-1.05,ancho:.8,llora:t,...k}),feliz=(t,k={})=>({ojo:1.05*pest(t),ceja:.7,son:1.15,ancho:1.15,...k});
const MAD=mat(0x8a5a30,.85),MA2=mat(0xb07a42,.85);
function caja(g,w,h,d,y,m){const a=new T.Mesh(new T.BoxGeometry(w,h,d),m);a.position.y=y;a.castShadow=a.receiveShadow=true;const e=new T.Mesh(new T.BoxGeometry(w+.03,h+.03,d+.03),new T.MeshBasicMaterial({color:0x10131c,side:T.BackSide}));e.position.y=y;g.add(a,e)}
const CS=.86,PY=1.41*CS;
function andas(x,y,z,rz=0,rx=0){const g=new T.Group();for(const s of [-1,1])bone(g,V(s*.46,0,-1.35),V(s*.46,0,1.35),.045,.045,MA2,.01);caja(g,1.15,.08,.8,.08,MAD);caja(g,.95,.34,.55,.28,MA2);g.position.set(x,y,z);g.rotation.set(rx,0,rz);pon(g);return g}
function cortejo(t,z0,v,o={}){const z=z0+v*t,w=6.2,tr=o.trop?Math.exp(-(((t-o.trop)/.28)**2)):0,by=Math.abs(Math.sin(t*w))*.024-tr*.13,rz=Math.sin(t*w)*.016+tr*.09;
 andas(0,PY+by,z,rz);const N=usa(N26,{ojo:.05,ceja:-.2,tri:.9,son:-.45});N.position.set(Math.sin(-rz)*.45,PY+.46+by,z);N.rotation.set(0,0,rz*1.6);N.scale.setScalar(1);
 for(let i=0;i<6;i++){const s=i%2?1:-1,k=(i>>1)-1,px=s*.63;const c=o.cae===i?tr:0;P({s:CS,col:COL[i],px,pz:z+k*.82,ph:t*w+(i>>1)*.5+(s>0?.35:0),anda:1,t:t+i*.7,incl:.1+c*.25,hy:.84-c*.08,
   x:{[s<0?'hR':'hL']:V(-s*.085,1.41*CS+by-.088,.16),[s<0?'eR':'eL']:V(-s*.6,-1,.3),[s<0?'dR':'dL']:V(-s,.08,0),[s<0?'sR':'sL']:V(0,0,1),[s<0?'cR':'cL']:.85},mira:V(s*.12,-.32+Math.sin(t*2+i)*.05,1),cara:triste(t+i*.37,{abre:i%3===0?.32+.15*Math.sin(t*7+i):0})})}
 return z}
const AMI={s:.62,head:1.14,oro:1,ropa:{camisa:0xe4e4ea,pantalon:0x2c2d38,zapato:0x1d1e26}};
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
const TX={};function lab(txt,p,t,a,b,col='#ffffff',h=.2){if(!new URLSearchParams(location.search).get('letras'))return;const k=Math.min(sv(a,a+.12,t),1-sv(b-.12,b,t));if(k<=0)return;const key=txt+col;if(!TX[key]){const c=document.createElement('canvas'),x=c.getContext('2d'),ls=txt.split('|'),F='900 96px Montserrat';x.font=F;const w=Math.max(...ls.map(l=>x.measureText(l).width))+50;c.width=w;c.height=112*ls.length+24;x.font=F;x.textAlign='center';x.lineJoin='round';x.lineWidth=20;x.strokeStyle='#11131c';x.fillStyle=col;ls.forEach((l,i)=>{x.strokeText(l,w/2,98+i*112);x.fillText(l,w/2,98+i*112)});const m=new T.CanvasTexture(c);m.colorSpace=T.SRGBColorSpace;TX[key]=[m,w/112,c.height/112]}
 const [m,w,hh]=TX[key],s=new T.Sprite(new T.SpriteMaterial({map:m,transparent:true,opacity:k,depthTest:false,depthWrite:false,fog:false,toneMapped:false}));const z=h*(.7+.3*k);s.scale.set(w*z,hh*z,1);s.center.set(.5,0);s.position.copy(p);s.renderOrder=9;pon(s)}
const AM='#ffd23c',di=(t,a,b)=>t>a&&t<b-.15?habla(t,true):0;
const KN={fL:V(-.1,.07,-.4),fR:V(.1,.07,-.4),kL:V(0,0,1),kR:V(0,0,1)};
const KNN={fL:V(-.09,.06,-.24),fR:V(.09,.06,-.24),kL:V(0,0,1),kR:V(0,0,1)};
const llanto=(t,k={})=>triste(t,{abre:.22+.2*Math.abs(Math.sin(t*4.4)),ojo:.55*pest(t),son:-1.3,ceja:0,...k});
const GR=(t,cer)=>{for(let i=0;i<6;i++){const s=i%2?1:-1;if(cer&&s>0)continue;const k=i>>1,h=Math.sin(t*15+i*2)*.007,ro=i===1||i===2,ma=i===0||i===5;P({s:CS,col:COL[i],px:s*(1.36+k*.14)+(s>0?.42:0)+h,pz:1.0-k*.8,yaw:-s*(1.0-k*.1),t:t+i*.6,incl:.2+.05*Math.sin(t*4+i),hy:ro?.46:.82,mira:V(0,-.32,1),cara:llanto(t+i*.4,i===3&&!cer&&q===4&&t>2.35&&t<4.08?{abre:vz('stay',t)}:{}),x:{...(ro?KN:{}),...(ma?{hL:V(-.05,1.36,.36),hR:V(.06,1.31,.38),dL:V(.4,1,-.1),dR:V(-.4,1,-.1)}:ro?{hL:V(-.12,.3,.42),hR:V(.12,.3,.42),dL:V(0,-.4,1),dR:V(0,-.4,1)}:{})}})}};
if(q===4){vis(N26);cuadro=t=>{ // corre y se abraza al 6; todos lloran
  const ab=sv(.2,1,t),ap=sv(1.5,2.5,t),hb=t>4.05&&t<5.2,so=Math.sin(t*13)*.008*ap;andas(0,.14,0);
  const N=usa(N26,{ojo:.05+.7*ab*pest(t),ceja:.1,tri:1.15,son:-.75,abre:hb?vz('cry6',t):.04,ancho:.9,mx:mx(0,.4,ap),my:-.6,llora:t});N.position.set(0,.6,0);N.rotation.set(sv(2.4,3.6,t)*.06,0,Math.sin(t*1.3)*.012-.03*ap);
  const ar=sv(2.5,3.6,t),br=new T.Group();for(const s of [-1,1]){const a=V(s*(s>0?1.08:.95),1.12,.04),h=s<0?V(-1.12,.62+Math.sin(t*3)*.02,.35):mz(V(1.35,.62,.35),V(.86,.68+so,.7),ar),c=s<0?a.clone().lerp(h,.5).add(V(-.25,-.05,.1)):a.clone().lerp(h,.5).add(V(.26,-.16,.14));bone(br,a,c,.062,.056,pMat,.012);bone(br,c,h,.056,.05,pMat,.012);ball(br,h,.085,pMat,.012)}pon(br);
  const mv=ap>0&&ap<1;nino({px:mx(.1,.9,ap),pz:mx(2.1,.47,ap)+so,yaw:Math.PI-.55*Math.sin(ap*Math.PI),ph:t*12,anda:mv?1.3:0,t,incl:mx(.05,.14,ap),mira:V(mx(-.1,.75,ap),mx(.4,.12,ap),1),cara:llanto(t,{abre:(t>.85&&t<2.3)?vz('dontgo',t):(t>5.3&&t<7.7)?vz('want',t):t>7.9?vz('withme',t):(.2+.25*Math.abs(Math.sin(t*4.4)))*(t>2.5&&t<5.24?.4:1)}),x:{hL:mz(V(-.2,.8,.25),V(-.27,.9+so,.34),ap),hR:mz(V(.2,.8,.25),V(.27,.9+so,.34),ap),dL:V(-.2,.8,1),dR:V(.2,.8,1)}});GR(t,t>=5.24);
  lab("DON'T GO",V(mx(.1,.6,ap),1.78,.3),t,.9,2.3,'#ffffff',.2);lab('PLEASE STAY',V(1.12,1.75,.2),t,2.4,3.98,'#ffffff',.19);lab("DON'T CRY",V(0,1.85,0),t,4.05,5.24,AM,.26);lab("I DON'T WANT|2027",V(.55,1.95,.4),t,5.4,7.7,'#ffffff',.17);lab('STAY WITH ME',V(.55,1.95,.4),t,8.0,9.6,'#ffffff',.17);
  if(t<5.24){cam.fov=50;cam.position.set(-.5+t*.12,1.25,7.5-t*.2);cam.lookAt(.2,1.15,.3)}else{const u=t-5.24;cam.fov=40;cam.position.set(2.75-u*.1,1.3,3.5-u*.08);cam.lookAt(.5,1.12,.3)}}}
if(q===5){cuadro=t=>{ // se vuelve luz
  const n=sv(.8,4.6,t);noche.material.opacity=n;est.material.opacity=n;sol.intensity=mx(4.2,.9,n);sol.color.set(0xffbd78).lerp(new T.Color(0x8fa4ff),n);hem.intensity=mx(1.9,1.1,n);hem.color.set(0xffdcc4).lerp(new T.Color(0x97a4ff),n);S.fog.color.set(0xf6b98a).lerp(new T.Color(0x2a3068),n);fr.intensity=mx(1.7,1.0,n);
  andas(0,.14,0);const pr=sv(.4,3.6,t)*1.35,N=usa(N26,{ojo:.75*pest(t),ceja:.2,tri:1.15,son:-.85,my:mx(-.6,.35,sv(1.4,3.4,t)),mx:.5,llora:t,abre:.12+.12*Math.abs(Math.sin(t*4))});N.position.set(0,.6,0);N.rotation.set(.05,0,0);const L=[];
  N.userData.b.forEach((b,i)=>{if(b.userData.c.x<.62){b.visible=true;return}const th=((1-b.userData.c.y)*.6+b.userData.r*.4)*.95+.3;b.visible=pr<th;if(!b.visible){const ag0=t-(.4+3.2*cl(th/1.35)),age=3*(1-Math.exp(-ag0/2.6));for(let j=0;j<9;j++){const a=age*(.8+rn(i*9+j)*.7),c=b.userData.c;L.push(c.x+Math.sin(a*1.6+i+j)*.22*a+(rn(i*5+j)-.5)*.25,.6+c.y+a*a*.05+a*.3+(rn(i*3+j)-.5)*.2,Math.cos(a*1.3+j*2+i)*.2*a)}}});luces(L,.3);
  if(L.length){const p=pon(new T.PointLight(0xffc860,6*Math.sin(cl(t/5.6)*Math.PI),9));p.position.set(0,1.6+t*.3,.8)}
  const ca=sv(3.75,4.5,t),lv=sv(3.1,3.7,t),pi=ca>.05,so=Math.sin(t*13)*.008;nino({px:.9+so,pz:.47+.25*lv,yaw:Math.PI+1.05*ca,t,hy:mx(.84,.48,ca),incl:mx(.14,.12,ca),mira:V(mx(.6,.1,ca),mx(.12,.75,lv),1),cara:llanto(t,{abre:t>3.85?vz('back',t):(.25+.25*Math.abs(Math.sin(t*4.4)))}),x:{...(pi?{...KNN,fL:mz(V(-.07,.07,0),KNN.fL,ca),fR:mz(V(.07,.07,0),KNN.fR,ca)}:{}),hL:mz(mz(V(-.27,.9+so,.34),V(-.2,1.15,.35),lv),V(-.18,.62,.36),ca),hR:mz(mz(V(.27,.9+so,.34),V(.2,1.25,.3),lv),V(.24,1.0,.36),ca),dL:V(-.2,.8,1),dR:V(.1,1,.5)}});GR(t);lab('COME BACK',V(.62,1.72,.3),t,3.95,5.6,'#ffffff',.2);
  cam.fov=50;cam.position.set(-.35+t*.1,1.0,7.0-t*.15);cam.lookAt(.25,1.2+sv(1,4.5,t)*.3,.2)}}
const FU=[[-1.5,5.2,-6,0xff5f7a],[1.7,6.0,-7,0x5fd0ff],[.1,6.9,-8,0xffd45a],[-2.1,6.4,-8,0x8dff9a],[1.2,5.0,-6,0xd59aff],[-.5,5.9,-7,0xffa04a]];
function fuegos(t,t0,cada=.42,n=60,sy=0,z0=0){FU.concat(FU.map(f=>[-f[0]*.8,f[1]+.3,f[2],f[3]])).forEach((f,k)=>{const u=(t-t0-k*cada)/1.5;if(u<=0||u>=1)return;const L=[];for(let i=0;i<n;i++){const a=rn(i+k*31)*6.283,c=rn(i*3+k)*2-1,s=Math.sqrt(1-c*c),r=1.9*(1-Math.exp(-u*3.4));L.push(f[0]+Math.cos(a)*s*r,f[1]+sy+c*r-u*u*.9,f[2]+z0+Math.sin(a)*s*r)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(L,3));pon(new T.Points(g,new T.PointsMaterial({map:GL,color:f[3],size:.6*(1-u*.45),blending:T.AdditiveBlending,transparent:true,opacity:(1-u)**.8,depthWrite:false,toneMapped:false,fog:false}))).renderOrder=3})}
// pareja que se abraza: a y b son personas {s,col}; cx,cz centro; g giro; k 0..1 cierre del abrazo
function pareja(a,b,cx,cz,g,k,t,sal){const RO0=a.rod||b.rod;[a,b].forEach((o,n)=>{const d=n?1:-1,s=o.s||CS,r=mx(.62,RO0?.15:.13,k),RO=a.rod||b.rod,la=(RO?-.035:.07)*k*d,man=RO?(o.rod?[V(-.15,.68,.3),V(.21,.7,.2)]:[V(-.19,.56,.25),V(.13,.62,.3)]):(n?[V(-.2,1.05,.2),V(.1,1.0,.27)]:[V(-.31,1.12,.21),V(0,1.0,.2)]),j=Math.abs(Math.sin(t*6.5+(o.f||0)))*.13*sal,yaw=g+(n?-Math.PI/2:Math.PI/2);
  P({head:1.08,...o,s,px:cx+Math.cos(g)*d*r+Math.sin(g)*la,pz:cz-Math.sin(g)*d*r+Math.cos(g)*la,py:j,yaw,t:t+n,hy:o.rod?mx(.84,.52,k):.84,incl:.05+(o.rod?.1:.04)*k,mira:RO&&!o.rod?mz(V(0,.12,1),V(-1.5,.12,.55),k):V(mx(0,o.rod?.6:.35,k),o.rod?-.25:.08,1),cara:o.cara,
   x:{...(o.rod?{fL:mz(V(-.07,.07,0),KN.fL,k),fR:mz(V(.07,.07,0),KN.fR,k),kL:V(0,0,1),kR:V(0,0,1)}:{}),hL:mz(V(-.24*s,.95*s,.25*s),man[0],k),hR:mz(V(.24*s,.95*s,.25*s),man[1],k),eL:V(-1,-.35,0),eR:V(1,-.35,0),dL:mz(V(.3,.3,1),n?V(1,.1,.25):V(.3,.12,1),k),dR:mz(V(-.3,.3,1),n?V(-.3,.12,1):V(-1,.1,.25),k),cL:.5*k+.2,cR:.5*k+.2}})})}
if(q===8){N27.userData.b.forEach(b=>{b.userData.m=[];b.traverse(m=>m.isMesh&&m.material===oMat&&b.userData.m.push(m));b.visible=b.userData.c.x<.62});const N7=numero('7',oMat);S.add(N7);
cuadro=t=>{ // un amigo nuevo llega bailando con el 7 y lo pone al lado del 2
  andas(0,.14,0);const PO=3.0,ola=mx(.75,-1.3,sv(3.1,3.8,t)),al=sv(3.25,3.6,t),ll=cl(t/2.35),pu=sv(2.2,PO,t),fie=0,L=[];
  const sa=0,N=usa(N27,al<.5?{ojo:.85*pest(t+.5),ceja:.2+.8*sv(.6,1.6,t),tri:1.1-.9*sv(1,2.4,t),son:mx(-.85,.1,sv(.6,2.6,t)),my:-.1,mx:.8,...(t<2.2?{llora:t}:{}),abre:.15+.2*sv(1,2.5,t)}:{ojo:1.05*pest(t),ceja:1,son:1.25,ancho:1.15,abre:.5+.2*Math.sin(t*7),mx:0,my:-.5});
  N.position.set(0,.6+sa,0);N.rotation.set(0,0,Math.sin(t*5)*.02*al);
  N.userData.b.forEach((b,i)=>{const c=b.userData.c;b.userData.m.forEach(m=>m.material=c.x>ola?oMat:pMat);if(c.x<.62&&Math.abs(c.x-ola)<.35&&ola<.74&&ola>-1.25)for(let k=0;k<5;k++)L.push(c.x+(rn(i+k)-.5)*.4,.6+c.y+(rn(i*3+k)-.5)*.5,.25)});
  const bw=7.6,bai=1-sv(2.3,2.6,t),bo=Math.abs(Math.sin(t*bw))*.13*bai+Math.abs(Math.sin(t*7.4))*.2*fie,gi=sv(.95,1.75,t)*Math.PI*2,X=mx(2.0,1.36,ll),Z=mx(1.7,.36,ll),yaw=mx(-.55,-.9,ll)-gi*(1-0)+mx(0,.55,fie),ti=Math.sin(t*bw)*.16*bai;
  const arr=V(X+Math.sin(t*bw)*.05*bai,1.2+bo,Z),fin=V(.9,.6+sa,0),caer=t>PO?Math.exp(-(t-PO)*6)*Math.abs(Math.sin((t-PO)*13))*.1:0,p7=mz(arr,fin,pu);p7.y+=Math.sin(pu*Math.PI)*.12+caer;N7.position.copy(p7);N7.rotation.set(0,-gi*(pu<1?1:0),ti*(1-pu)+Math.sin(t*5)*.02*al);
  for(let k=0;k<16;k++){const a=t*2.2+k*.9,rr=.35+.3*rn(k);L.push(p7.x+Math.cos(a)*rr,p7.y+.1+rn(k+9)*.9,p7.z+Math.sin(a)*rr*.6+.1)}
  if(t>PO&&t<PO+.7)for(let k=0;k<44;k++){const u=(t-PO)/.7,a=rn(k)*6.3,d=(1-(1-u)*(1-u))*(.5+.8*rn(k+50));L.push(.9+Math.cos(a)*d,1.1+Math.sin(a)*d,.25)}luces(L,.17);
  const p=pon(new T.PointLight(0xffc24a,5+5*al,7));p.position.set(p7.x,p7.y+.5,p7.z+1.1);
  const loc=(x,y,z)=>{const dx=x-X,dz=z-Z;return V(dx*Math.cos(yaw)-dz*Math.sin(yaw),y-bo,dx*Math.sin(yaw)+dz*Math.cos(yaw))},su=sv(PO+.1,PO+.45,t);
  const h1=mz(V(-.14+ti*.3,1.24,.04),loc(p7.x+.02,p7.y+.24,p7.z+.13),sv(0,.25,pu)),h2=mz(V(.14+ti*.3,1.24,.04),loc(p7.x+.1,p7.y+.36,p7.z+.0),sv(0,.25,pu));
  P({...AMI,px:X,pz:Z,py:bo,yaw,t,ph:t*bw,anda:.9*bai,incl:.04+.1*pu*(1-su),mira:V(mx(Math.sin(t*bw)*.25,.1,pu),.1,1),cara:feliz(t+.3,{abre:t>.65&&t<2.6?vz('left',t):(.3+.15*Math.sin(t*6))}),x:{hL:mz(h1,V(-.3,1.18,.05),su),hR:mz(h2,V(.3,1.18,.05),su),dL:V(0,1,.2),dR:V(0,1,.2),eL:V(-1,-.1,.1),eR:V(1,-.1,.1)}});
  const mi=sv(.35,.9,t),so=Math.sin(t*13)*.006;nino({px:.42+so,pz:1.15,yaw:mx(Math.PI*.86,Math.PI*.4,mi),t,hy:.48,incl:.1,mira:V(mx(.2,-.25,mi),mx(-.1,mx(.35,.3,pu),mi),1),cara:llanto(t,mi>.5?{ojo:.95*pest(t),ceja:.6,son:mx(-1.1,-.6,sv(1,3,t)),abre:.2+.12*Math.abs(Math.sin(t*4))}:{}),x:{...KNN,hL:V(-.15,.33,.33),hR:V(.15,.33,.33),dL:V(0,-.5,1),dR:V(0,-.5,1)}});GR(t,true);
  lab('HE LEFT|YOU THIS!',V(.55,1.95,.3),t,.75,2.6,AM,.2);
  const z=sv(2.3,4.2,t);cam.fov=46;cam.position.set(mx(1.75,1.15,z),1.15,mx(6.5,6.7,z)-t*.06);cam.lookAt(mx(.85,.3,z),mx(1.35,1.4,z),.3)}}
if(q===9){vis(N27);cuadro=t=>{ // el que trajo el 7 consuela al que llora
  andas(0,.14,0);const k=sv(.05,.7,t),al=sv(2.75,3.3,t),so=Math.sin(t*13)*.006*(1-al),pal=Math.abs(Math.sin(t*4.6))*.035*k,bal=Math.sin(t*2.1)*.025*k,cx=.42,cz=1.45;
  const N=usa(N27,{ojo:1.0*pest(t+1),ceja:.8,son:1.1,ancho:1.05,abre:.12+.05*Math.sin(t*3),mx:.5,my:-.5});N.position.set(0,.6,0);N.rotation.set(0,0,Math.sin(t*2)*.012);
  const hc=mx(.48,.5,al);nino({px:cx-.15+so,pz:cz,yaw:Math.PI/2-.12,t,hy:hc,incl:.12,giro:bal*.5,mira:mz(V(-.35,.35,1),V(-1.25,.12,.75),k),cara:al<.5?llanto(t,{ojo:.62*pest(t),abre:.18+.18*Math.abs(Math.sin(t*4.4))}):feliz(t,{abre:t>2.85?vz('thanks',t):.12,llora:t,son:1.0}),x:{...KNN,hL:mz(V(-.15,.33,.33),V(-.2,.5,.3),k),hR:mz(V(.15,.33,.33),V(.12,.52,.36),k),cL:.2+.3*k,dL:mz(V(0,-.5,1),V(.3,.1,1),k),dR:mz(V(0,-.5,1),V(-1,.1,.3),k),eL:V(-1,-.4,0),eR:V(1,-.4,0)}});
  P({...AMI,px:cx+mx(.75,.17,k),pz:cz,yaw:-Math.PI/2+.12,t:t+1,ph:t*9,anda:k<1&&k>0?.9:0,hy:mx(.84,.8,k),incl:.05+.13*k,mira:V(.75*k,mx(-.1,-.42,k),1),cara:feliz(t+.7,{ojo:.95*pest(t+.7),ceja:.4,abre:vz('cry9',t)||vz('lives',t)||.06,son:.95}),x:{hR:mz(V(.2,.62,.3),V(.23,.53+pal,.22),k),hL:mz(V(-.2,.62,.3),V(-.15,.52,.33),k),cR:.2+.3*k,dR:mz(V(0,.2,1),V(-.3,-.25,1),k),dL:mz(V(0,.2,1),V(1,-.1,.3),k),eR:V(1,-.35,0),eL:V(-1,-.35,0)}});
  const p=pon(new T.PointLight(0xffc24a,7,7));p.position.set(.5,1.7,1.0);const L=[];for(let i=0;i<22;i++){const u=(rn(i)+t*.16)%1;L.push((rn(i+7)-.5)*2.6+.4,.3+u*2.4,(rn(i+20)-.5)*1.2+.5)}luces(L,.12,.8);
  lab("DON'T CRY",V(cx+.12,1.56,cz),t,.5,1.6,'#ffffff',.13);lab('HE LIVES|IN YOU',V(cx+.12,1.56,cz),t,1.6,2.95,'#ffffff',.13);lab('THANK YOU',V(cx+.0,1.56,cz),t,2.95,4.4,AM,.13);
  cam.fov=36;cam.position.set(.75-t*.05,1.0,5.3-t*.12);cam.lookAt(.38,1.0,.6)}}
if(q===6){N27.userData.b.forEach(b=>{b.userData.m=[];b.traverse(m=>m.isMesh&&m.material===oMat&&b.userData.m.push(m))});
cuadro=t=>{
  N27.userData.b.forEach(b=>{b.position.y=0;b.visible=true;b.userData.m.forEach(m=>m.material=oMat)}); // nace el 2027: el llanto se vuelve abrazo y fiesta
  vida=sv(2.6,3.1,t);const pr=1,N=usa(N27,t>1.75?{ojo:cl((t-1.75)*5)*1.05*pest(t+.4),ceja:1,son:1.25,ancho:1.15,abre:t>1.95?.45+.25*Math.sin(t*6):.12,mx:-.05,my:-.8}:null);const pop=t>1.6?1+Math.exp(-(t-1.6)*5)*Math.sin((t-1.6)*16)*.16:1,sa=t>1.95?Math.abs(Math.sin((t-1.95)*6.5))*.16:0;
  N.scale.set(1.2/Math.sqrt(pop),1.2*pop,1.2);N.position.set(0,2.42+sa,-.2);N.rotation.set(0,0,Math.sin(t*3)*.03*(t>1.8));const L=[];
  N.userData.b.forEach((b,i)=>{const th=b.userData.c.y*.6+b.userData.r*.4;b.visible=pr>=th;for(let j=0;j<3;j++){const k=1-sv(th*1.4-.35,th*1.4+.3,t),c=b.userData.c;if(k>.01||j===0){const a=t*1.3+i+j*2,rr=k*2.2+(k<=.01?.55+.5*rn(i):0);L.push(c.x*1.2+Math.cos(a)*rr,c.y*1.2+2.45+k*1.4+(k<=.01?Math.sin(t*2+i)*.35+.15:0),Math.sin(a)*rr+.1)}}});luces(L,.17,.95);
  const p=pon(new T.PointLight(0xffc24a,5+9*pr,10));p.position.set(0,2.8,1.5);fuegos(t,2.2,.42,60,.5);
  const k=sv(2.5,3.05,t),sal=sv(3.0,3.3,t),fe=(a,x=9,y=9)=>t<1.9?triste(t+a,{ojo:1.05,ceja:1,son:-.2,abre:.3}):feliz(t+a,{abre:x<9&&t>x-.2&&t<y+.15?vz('f'+Math.round(a),t):(x<9?.14:.3+.15*Math.sin(t*6+a)),...(t<3.4?{llora:t+a}:{})});
  pareja({s:.55,head:1.24,lado:-1.2,cara:fe(0,4.3,5.3)},{s:CS,col:COL[1],rod:1,cara:fe(1,3.0,4.3)},-.3,2.0,.12,k,t,0);
  pareja({col:COL[0],cara:fe(2,5.2,6.2),f:1},{col:COL[2],cara:fe(3),f:1.3},-1.35,.75,-.1,k,t,sal);
  pareja({col:COL[3],cara:fe(4),f:2},{col:COL[5],cara:fe(5,6.1,7.2),f:2.3},1.35,.85,.12,k,t,sal);
  P({s:CS,col:COL[4],px:.62,pz:.35,yaw:-.12+Math.sin(t*4)*.2*sal,py:Math.abs(Math.sin(t*7))*.2*sal,t,mira:V(0,.2,1),cara:fe(6,7.1,8.3),x:{hL:mz(V(-.2,.8,.05),V(-.36,1.75,.05),k),hR:mz(V(.2,.8,.05),V(.36,1.75,.05),k),dL:V(-.3,1,0),dR:V(.3,1,0),cL:mx(.4,0,k),cR:mx(.4,0,k)}});
  P({...AMI,px:.72,pz:2.15,yaw:-.25+Math.sin(t*3.7)*.5*sal,py:Math.abs(Math.sin(t*7.4))*.17*sal,t,ph:t*7.4,anda:.6*sal,mira:V(Math.sin(t*3.7)*.2,.2,1),cara:feliz(t,{abre:.35+.15*Math.sin(t*6)}),x:{hL:V(-.3,1.12+.08*Math.sin(t*7.4),.06),hR:V(.3,1.12-.08*Math.sin(t*7.4),.06),dL:V(-.2,1,.1),dR:V(.2,1,.1)}});
  lab('HAPPY|NEW YEAR!',V(-.3,1.5,2),t,3.0,4.3,'#ffffff',.18);lab('YOU TOO!',V(-.35,1.55,2),t,4.3,5.3,AM,.2);lab('LOVE YOU!',V(-1.15,1.85,.8),t,5.2,6.2,'#ffffff',.2);lab('WE MADE IT!',V(1.1,1.9,.9),t,6.1,7.2,'#ffffff',.2);lab("LET'S GO!",V(.58,2.0,.4),t,7.1,8.3,AM,.2);
  cam.fov=50;cam.position.set(.4-t*.1,1.35,8.2-t*.1);cam.lookAt(0,2.25,.2)}}
if(q===7){vis(N27);const E=1.72;cuadro=t=>{fuegos(t,.2,.55,60,1.6,t*.62-2); // el 2027 los carga a todos
  const w=5.2,ph=t*w,z=t*.62,by=Math.abs(Math.sin(ph))*.07,Y=.72+by,rz=Math.sin(ph)*.022,hb=t>.6&&t<3.6;const N=usa(N27,{ojo:1.02*pest(t),ceja:.8,son:1.2,ancho:1.1,abre:hb?vz('asked',t):.02,my:hb?.15:0});N.scale.setScalar(E);N.position.set(0,Y,z);N.rotation.set(0,0,rz);
  const g=new T.Group();for(const s of [-1,1]){const a=ph+(s>0?Math.PI:0),f=V(s*.42,.13+Math.max(0,-Math.sin(a))*.24,z+Math.cos(a)*.34),h=V(s*.42,Y+.2,z),k=h.clone().lerp(f,.5).add(V(s*.04,.03,.16));bone(g,h,k,.15,.14,oMat,.016);bone(g,k,f,.14,.13,oMat,.016);bone(g,f,f.clone().add(V(s*.03,-.02,.24)),.15,.17,oMat,.016);
    const A=V(s*1.78,Y+1.12,z+.05),H=V(s*2.02,Y+1.0+Math.sin(ph)*.03*s,z+.72),C=V(s*2.22,Y+.72,z+.3);bone(g,A,C,.1,.09,oMat,.014);bone(g,C,H,.09,.085,oMat,.014);ball(g,H,.17,oMat,.014)}pon(g);
  const top=Y+(.92+RAD*2)*E,pos=[-1.55,-.52,.02,.55,1.5],who=[0,-1,1,2,3];pos.forEach((x,i)=>{const yy=top+x*Math.tan(rz)-.02,k=who[i],hh=Math.sin(t*5+i)*.05;
    if(k<0)P({...AMI,s:.58,px:x+.2,py:top-.03,pz:z-.05,t,mira:V(-.1,.1,1),cara:feliz(t+.6,{abre:.4+.2*Math.sin(t*6+2)}),x:{hL:V(-.22,.62,.12),hR:V(.32,1.12+hh,.05),dR:V(.3,1,0),cR:0}});if(k<0)nino({px:x-.19,py:top-.03,pz:z,ph:0,t,mira:V(.05,.1,1),cara:feliz(t,{abre:.55+.2*Math.sin(t*6)}),x:{hL:V(-.33,1.1+hh,.05),hR:V(.33,1.1-hh,.05),dL:V(-.4,1,0),dR:V(.4,1,0),cL:0,cR:0}});
    else P({s:.62,head:1.14,col:COL[k],px:x*.98,py:yy-.44*.62-(i===2?.27:0),pz:z,hy:.5,t:t+i,mira:V(-x*.12,.0,1),cara:feliz(t+i*.6,{abre:.3+.2*Math.sin(t*5+i*2)}),x:{fL:V(-.09,.02,.33),fR:V(.09,.02,.33),kL:V(0,1,.6),kR:V(0,1,.6),...(i%2?{hR:V(.3,.92+hh,.05),dR:V(.3,1,0),cR:0}:{hL:V(-.3,.92+hh,.05),dL:V(-.3,1,0),cL:0})}})});
  for(const [s,k] of [[-1,4],[1,5]])P({s:.58,head:1.14,col:COL[k],px:s*2.02,py:Y+1.13+Math.sin(ph)*.03*s-.42*.58,pz:z+.72,hy:.5,t:t+k,mira:V(-s*.2,.05,1),cara:feliz(t+k,{abre:.4}),x:{fL:V(-.08,.02,.3),fR:V(.08,.02,.3),kL:V(0,1,.6),kR:V(0,1,.6),[s<0?'hL':'hR']:V(s*.28,.88+Math.sin(t*7+k)*.05,.05),[s<0?'dL':'dR']:V(s*.3,1,0)}});
  lab('2026 ASKED ME|TO CARRY YOU',V(0,Y+3.05,z),t,.5,3.9,'#ffffff',.36);
  cam.fov=48;cam.position.set(-1.0+t*.14,1.05+t*.05,z+10.6+.07*t);cam.lookAt(-.05,1.95,z)}}
window.dibuja=t=>{for(const o of vivos){S.remove(o);o.traverse(m=>m.geometry&&m.geometry.dispose())}vivos=[];cuadro(t);cam.updateProjectionMatrix();R.render(S,cam)};new FontFace('Montserrat','url(/Montserrat-Black.ttf)').load().then(f=>{document.fonts.add(f);document.title='listo'});
