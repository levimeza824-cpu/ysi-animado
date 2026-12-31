import * as T from 'three';import {rellenito,V,habla,figura,piedra,cielo,bone,ball,mat,cara,ik} from './mundo.js';
const Q=new URLSearchParams(location.search),W=+(Q.get('w')||720),q=+Q.get('e');
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(W,W*16/9);document.body.style.margin=0;document.body.append(R.domElement);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;
const S=new T.Scene(),cam=new T.PerspectiveCamera(40,9/16,.05,900);let vivos=[];const pon=o=>{S.add(o);vivos.push(o);return o};
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sv=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},mz=(a,b,t)=>a.clone().lerp(b,t),mx=(a,b,t)=>a+(b-a)*t;
const NAR=0xf07a1c,COL=[NAR,0x17a398,0xf2bf2b,0x8a5bd6,0x4caf50,0xe85d8f],PIEL=0xf6f3ec;
const pest=t=>{const u=t%3.1;return u>2.94&&u<3.06?.1:1};
// ---- cielo, suelo y luz: mood 0 atardecer, 1 noche, 2 amanecer
const mood=1;
const sky=mood===2?cielo([92,150,226],[255,196,150],[255,226,150],[255,244,222],[250,176,150],.5,[.25,.44]):mood===1?cielo([8,12,40],[24,32,88],[62,62,130],[70,74,140],[30,36,84],.56):cielo([58,60,132],[212,122,122],[255,190,110],[255,222,170],[186,108,132],.5,[.25,.455]);S.add(sky);
let noche=null;if(q===10||mood===1){if(q===10){noche=cielo([8,12,40],[24,32,88],[62,62,130],[70,74,140],[30,36,84],.56);noche.scale.setScalar(.95);noche.material.transparent=true;S.add(noche)}
  const p=[];let s=7;const r=()=>(s=s*16807%2147483647)/2147483647;for(let i=0;i<900;i++){const a=r()*6.283,h=r()*r()*1.4+.03;p.push(Math.cos(a)*Math.cos(h)*350,Math.sin(h)*350,Math.sin(a)*Math.cos(h)*350)}
  const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(p,3));var est=new T.Points(g,new T.PointsMaterial({color:0xffffff,size:2.2*W/720,sizeAttenuation:false,transparent:true,fog:false,toneMapped:false}));S.add(est)}
const st=piedra(mood===1?[92,96,128]:[150,128,124],2048,false);st.repeat.set(9,9);const suelo=new T.Mesh(new T.PlaneGeometry(70,70),new T.MeshStandardMaterial({map:st,roughness:.95}));suelo.rotation.x=-Math.PI/2;suelo.receiveShadow=true;S.add(suelo);
S.fog=new T.Fog([0xf6b98a,0x2a3068,0xffdcae][mood],9,44);
const sol=new T.DirectionalLight([0xffbd78,0x8fa4ff,0xffdc9a][mood],1.5);sol.position.set(-3.6,4,-6);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);Object.assign(sol.shadow.camera,{left:-7,right:7,top:7,bottom:-7,near:.1,far:40});sol.shadow.bias=-.0006;sol.shadow.normalBias=.015;sol.shadow.radius=5;S.add(sol,sol.target);
const hem=new T.HemisphereLight([0xffdcc4,0x97a4ff,0xfff0dc][mood],[0x8a6a80,0x363a66,0xa88a86][mood],.95);S.add(hem);
const fr=new T.DirectionalLight([0xf4e2ff,0xffdc9c,0xfff4e6][mood],.55);fr.position.set(2.5,3,7);S.add(fr);
// ---- particulas de luz
const GL=(()=>{const c=document.createElement('canvas');c.width=c.height=64;const x=c.getContext('2d'),g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,252,225,1)');g.addColorStop(.22,'rgba(255,205,90,.95)');g.addColorStop(1,'rgba(255,140,30,0)');x.fillStyle=g;x.fillRect(0,0,64,64);return new T.CanvasTexture(c)})();
function luces(P,size=.16,o=1){if(!P.length)return;const g=new T.BufferGeometry();g.setAttribute('position',new T.Float32BufferAttribute(P,3));pon(new T.Points(g,new T.PointsMaterial({map:GL,size,transparent:true,opacity:o,depthWrite:false,toneMapped:false,fog:false})))}
function rn(i){const x=Math.sin(i*127.1+3)*43758.5;return x-Math.floor(x)}
// ---- persona en coordenadas propias: mira a +z, luego se gira y se ubica
const VER=0x1fb866;function P(o){const s=o.s||1,h=o.head||1.08,ph=o.ph||0,an=o.anda??0,b=an*Math.abs(Math.sin(ph))*.03*s,hy=(o.hy??.84)*s+b,le=o.incl||0,nk=V(0,hy+.55*s*Math.cos(le),.55*s*Math.sin(le));
 const pie=k=>V((k?.07:-.07)*s,.07*s+Math.max(0,-Math.sin(ph+(k?Math.PI:0)))*.12*s*an,Math.cos(ph+(k?Math.PI:0))*.2*s*an);const sw=Math.sin(ph)*.2*s*an;
 const g=figura({color:o.piel??PIEL,ropa:o.ropa,scarf:o.sinb?undefined:(o.col??VER),s,head:h,hip:V(0,hy,0),neck:nk,right:V(1,0,0),fL:pie(0),fR:pie(1),hL:V(-.2*s,hy+.02*s,.05*s-sw),hR:V(.2*s,hy+.02*s,.05*s+sw),dL:V(0,-1,.2),dR:V(0,-1,.2),sL:V(0,0,1),sR:V(0,0,1),tail:.6,wind:V(o.wx??-.5,.02,-.7),t:o.t,mira:o.mira||V(0,-.1,1),...o.x,cara:o.cara});
 if(o.giro)g.rotation.x=o.giro;const G=new T.Group();G.add(g);G.position.set(o.px||0,o.py||0,o.pz||0);G.rotation.y=o.yaw||0;return pon(G)}
const triste=(t,k={})=>({ojo:.8*pest(t),ceja:.1,tri:1.15,son:-1.05,ancho:.8,llora:t,...k}),feliz=(t,k={})=>({ojo:1.05*pest(t),ceja:.7,son:1.15,ancho:1.15,...k});


// "Protect your light": 8 escenas, sin voz
S.fog.color.set(0x141a3a);
const PO=+new URLSearchParams(location.search).get('pose')||0;const HE={camisa:0x2f7bff,pantalon:0x27325e,zapato:0xe8413a};{const g=new URLSearchParams(location.search),h=k=>g.get(k)&&parseInt(g.get(k),16);if(h('cam'))HE.camisa=h('cam');HE.larga=q===11||q===12?1:0}const CC=[[0xe85d5d,0x3b4a7a,0xf5f5f5],[0xf2bf2b,0x4a3a2c,0x2b2b2b],[0x8a5bd6,0x2f2f3f,0xf2bf2b],[0x17a398,0x5a4632,0xe85d5d],[0xf07a1c,0x2b3a5a,0xf5f5f5],[0xe85d8f,0x3a3a4a,0x17a398]];
const GR=[0x4a4d5a,0x33353f,0x6a6d7a],hexmix=(p,q,k)=>new T.Color(p).lerp(new T.Color(q),k).getHex();
const luna=new T.Mesh(new T.CircleGeometry(16,48),new T.MeshBasicMaterial({color:0xfff6dc,fog:false,toneMapped:false}));S.add(luna);
const LZ=new T.PointLight(0xffb347,0,16,1.5);LZ.castShadow=false;S.add(LZ);
const halo=new T.SpriteMaterial({map:GL,transparent:true,depthWrite:false,blending:T.AdditiveBlending,fog:false,toneMapped:false}),HIE=mat(0x3a2a1c,.5),VID=new T.MeshBasicMaterial({color:0xffe08a,fog:false,toneMapped:false}),VOF=mat(0x3a4058,.3);
function farol(p,k,s=1,luz=true){const g=new T.Group(),v=V(0,0,0);const VM=VID.clone();VM.color.setRGB(.10+.9*Math.min(1,k*1.6),.10+.65*Math.min(1,k*1.5),.13+.25*Math.min(1,k*1.4));const cil=(y0,y1,r0,r1,m,o)=>{const c=new T.Mesh(new T.CylinderGeometry(r1,r0,y1-y0,28),m);c.position.y=(y0+y1)/2;g.add(c);if(o){const b=new T.Mesh(new T.CylinderGeometry(r1+o,r0+o,y1-y0+2*o,28),new T.MeshBasicMaterial({color:0x10131c,side:T.BackSide}));b.position.y=c.position.y;g.add(b)}};
 cil(-.27,-.235,.085,.085,HIE,.008);cil(-.235,-.07,.066,.066,k>.02?VM:VOF);cil(-.07,-.015,.088,.035,HIE,.008);
 for(let i=0;i<4;i++){const a=i*1.571+.785;const c=new T.Mesh(new T.CylinderGeometry(.007,.007,.17,8),HIE);c.position.set(Math.cos(a)*.074,-.15,Math.sin(a)*.074);g.add(c)}
 {const t=new T.Mesh(new T.TorusGeometry(.04,.008,10,24),HIE);t.position.y=.015;g.add(t)}
 g.position.copy(p);g.scale.setScalar(s*1.3);pon(g);if(k>.02){const m=halo.clone(),q=new T.Sprite(m);m.opacity=Math.min(1,(luz?.62:.22)*k);if(luz)m.depthTest=false;m.color.set(0xffc27a);q.position.copy(p).add(V(0,-.16*s,0));q.scale.setScalar(s*(.7+1.5*Math.min(k,1.5)));pon(q)}
 if(luz){LZ.position.copy(p).add(cam.position.clone().sub(p).normalize().multiplyScalar(.55)).add(V(0,.05,0));LZ.color.set(0xffb27a);LZ.intensity=2.4*Math.min(k,1.15)}}
const letra={};function lab(tx,p,al=1,h=.17,col='#fff'){const id=tx+col;if(!letra[id]){const c=document.createElement('canvas');c.width=1024;c.height=128;const x=c.getContext('2d');x.font='900 80px Montserrat,Arial,sans-serif';x.textAlign='center';x.textBaseline='middle';x.letterSpacing='8px';x.shadowColor='rgba(0,0,0,.9)';x.shadowBlur=14;x.fillStyle=col;x.fillText(tx,512,64);x.fillText(tx,512,64);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;letra[id]=t}
 if(al<=0)return;const m=new T.SpriteMaterial({map:letra[id],transparent:true,opacity:al,depthTest:false,fog:false,toneMapped:false}),s=new T.Sprite(m);s.renderOrder=9;s.position.copy(p);const d=cam.position.distanceTo(p)*Math.tan(cam.fov*Math.PI/360)*.06*(h/.17);s.scale.set(d*8,d,1);pon(s)}
const furia=t=>({ojo:.95*pest(t),ceja:-.25,tri:-.9,son:-.8,ancho:.9,abre:.3+.2*Math.sin(t*9)}),susto=t=>({ojo:1.15*pest(t),ceja:.6,tri:.7,son:-.5,ancho:.85,abre:.3+.12*Math.sin(t*8)}),firme=t=>({ojo:1*pest(t),ceja:-.1,tri:-.55,son:.2,ancho:.9}),feli=(t,a=.35)=>({ojo:1.05*pest(t),ceja:.6,son:1.15,ancho:1.15,abre:a});
const mundo=(o,l)=>l.clone().applyAxisAngle(V(0,1,0),o.yaw||0).add(V(o.px||0,o.py||0,o.pz||0));
function heroe(o,luz=1){const s=o.s||1.05,ph=o.ph||0,sw=Math.sin(ph)*.22*(o.anda||0);const hR=(o.x&&o.x.hR)||V(.3,1.16+Math.abs(Math.sin(ph))*.05*(o.anda?1:0),.46),x={hR,dR:V(0,0,1),sR:V(-1,0,0),cR:.95,hL:V(-.25,1.0-Math.abs(sw)*.3,.12-sw),...(o.x||{})};
 P({s,ropa:HE,...o,x});if(o.sinf){LZ.position.set(1.1,1.75,1.5);return}farol(mundo(o,hR.clone().add(V(0,-.05,.05))),luz)}
function gris(i,o,k=0){const c=CC[i%6],e=o.x;return P({s:.92+rn(i+9)*.13,piel:hexmix(0xa9adba,PIEL,k),sinb:1,ropa:{camisa:hexmix(GR[i%3],c[0],k),pantalon:hexmix(0x24262e,c[1],k),zapato:hexmix(0x15161b,c[2],k)},...o,x:e})}
const garra=(t,i)=>({hL:V(-.18,1.18+.12*Math.sin(t*8+i),.52),hR:V(.2,1.05+.12*Math.cos(t*8+i),.48)});
// decorado
const TR=mat(0x23253a,.95),arb=[...Array(9)].map((_,i)=>{const g=new T.Group(),h=3+rn(i)*2.4;bone(g,V(0,0,0),V(.15,h*.55,0),.17,.12,TR,.012);bone(g,V(.15,h*.55,0),V(-.1,h,.1),.12,.04,TR,.012);for(let j=0;j<4;j++){const y=h*(.45+j*.13),a=rn(i*7+j)*6.28,r=.7+rn(i+j*3)*.6,p=V(.08,y,0),q=p.clone().add(V(Math.cos(a)*r,.45+rn(j+i)*.4,Math.sin(a)*r));bone(g,p,q,.06,.03,TR,.01);bone(g,q,q.clone().add(V(Math.cos(a+.6)*.4,.35,Math.sin(a+.6)*.4)),.03,.012,TR,.008)}S.add(g);return g});
const RO=mat(0x3c4058,.95),roc=[...Array(26)].map((_,i)=>{const g=new T.Group();ball(g,V(0,0,0),.14+rn(i+50)*.26,RO,.01);g.scale.y=.6;S.add(g);return g});
const wr=(x,a,b)=>a+((x-a)%(b-a)+(b-a))%(b-a);
function bosque(dx,dz,lado){arb.forEach((g,i)=>{if(lado)g.position.set(wr(i*3.4-dx,-15,15),0,-5-rn(i+3)*7);else g.position.set((i%2?1:-1)*(3.6+rn(i+3)*4),0,wr(-i*3.3-dz,-29,2.2))});roc.forEach((g,i)=>{if(lado)g.position.set(wr(i*1.3-dx,-12,12),.02,i%4===0?2.1:-2.4-rn(i+5)*5);else g.position.set((i%2?1:-1)*(1.7+rn(i+5)*3.5),.02,wr(-i*1.1-dz,-24,4))});st.offset.set(dx/7.78,-dz/7.78)}
const sin=()=>{arb.forEach(g=>g.visible=false);roc.forEach(g=>g.visible=false)};
function chispas(n,f,size,o){const p=[];for(let i=0;i<n;i++){const v=f(i);if(v)p.push(v.x,v.y,v.z)}luces(p,size,o)}
const A0=[.75,.55,.62];const luzg=k=>{sol.intensity=A0[0]*k;hem.intensity=A0[1]*k;fr.intensity=A0[2]*k;sky.material.color.setScalar((.25+.75*k)*.34)};
function camara(x,y,z,a,b,c,f=38){cam.fov=f;cam.position.set(x,y,z);cam.lookAt(a,b,c);cam.updateProjectionMatrix();cam.updateMatrixWorld()}
const cor=9.5;// ritmo de carrera
let slabs=null;if(q===3){suelo.visible=false;sin();slabs=[];const sm=st.clone();sm.needsUpdate=true;sm.repeat.set(4,2);const M=new T.MeshStandardMaterial({map:sm,roughness:.95});for(const [x,w] of [[-20.2,40],[24.4,40]]){const b=new T.Mesh(new T.BoxGeometry(w,24,11),M);b.position.set(x,-12,-3);b.receiveShadow=true;S.add(b)}for(let i=0;i<10;i++){arb[i%9].visible=true;arb[i%9].position.set([-9,-6.5,-3.2,7,9.6,12.5,-12,15,-15][i%9],0,-5.5-rn(i)*2)}}
const OJ={};function ojos(o,size,col='255,70,30',sep=.075){const s=o.s||1,h=.185*1.08*s,le=o.incl||0,hy=(o.hy??.84)*s+(o.anda||0)*Math.abs(Math.sin(o.ph||0))*.03*s,up=V(0,Math.cos(le),Math.sin(le)),fw=V(0,-Math.sin(le),Math.cos(le)),c=V(0,hy,0).addScaledVector(up,.55*s+.06*s+h);
 if(!OJ[col]){const k=document.createElement('canvas');k.width=k.height=64;const x=k.getContext('2d'),g=x.createRadialGradient(32,32,0,32,32,32);g.addColorStop(0,'rgba(255,255,255,1)');g.addColorStop(.25,`rgba(${col},1)`);g.addColorStop(.5,`rgba(${col},.35)`);g.addColorStop(1,`rgba(${col},0)`);x.fillStyle=g;x.fillRect(0,0,64,64);OJ[col]=new T.SpriteMaterial({map:new T.CanvasTexture(k),transparent:true,depthWrite:false,blending:T.AdditiveBlending,fog:false,toneMapped:false})}
 for(const k of [-1,1]){const p=c.clone().addScaledVector(fw,h*1.04).addScaledVector(up,h*.12).add(V(k*sep*s,0,0)),z=new T.Sprite(OJ[col]);if(o.giro)p.applyAxisAngle(V(1,0,0),o.giro);z.position.copy(mundo(o,p));z.scale.set(size*s*1.25,size*s*.8,1);z.material=OJ[col].clone();z.material.rotation=-k*.45;pon(z)}}
function sombra(i,o){o={s:.95+rn(i+9)*.12,...o};delete o.cara;P({piel:0x20243a,sinb:1,ropa:{camisa:0x12141f,pantalon:0x0c0d15,zapato:0x08090e},...o});ojos(o,.085,'255,96,40')}
const RIM=new T.DirectionalLight(0x5a86ff,0);RIM.position.set(3,5,-7);S.add(RIM);

RIM.intensity=2.6;fr.color.set(0xbfd0ff);S.fog.color.set(0x0a1130);S.fog.near=7;S.fog.far=34;luna.material.color.set(0xd9d2b4);
const NOM=['FEAR','DOUBT','EXCUSES','LAZINESS','ENVY','SHAME'];
const E={
1(t){const v=5;bosque(0,v*t,0);luna.position.set(66,96,-250);const hz=.9+.35*Math.sin(t*1.3);camara(-.9+.5*t/4,.75+.25*t/4,5.4-.5*t/4,.02,1.28,-.4);
 for(let i=0;i<40;i++){const f=Math.floor(i/6),x=(i%6-2.5)*.85+(rn(i)-.5)*.5+(f%2)*.35,z=-1.75-f*.95-rn(i+40)*.5+t*.16;sombra(i,{px:x,pz:z,ph:t*cor+i*1.7,anda:1.7,incl:.32,t:t+i,mira:V(-x*.15,-.02,1),cara:furia(t+i*.7),x:garra(t,i)})}
 heroe({px:0,pz:hz,ph:t*cor,anda:1.8,incl:.26,t,wx:.35+.2*Math.sin(t*5),mira:V(.25*Math.sin(t*2),-.05,1),cara:susto(t)},.9+.1*Math.sin(t*23));
 lab('YOU',V(0,2.14,hz),1,.2);[[-.95,2.02,-1.7,0],[1.12,2.05,-1.7,1],[-.95,2.5,-2.7,2]].forEach(([x,y,z,n])=>lab(NOM[n],V(x,y,z+t*.16),1,.15))},
2(t){const v=5.4;bosque(v*t,0,1);luna.position.set(-10,70,-250);const hx=.45+.22*Math.sin(t*1.5),k=.75+.25*Math.sin(t*2.6)+.1*Math.sin(t*31);camara(1.5-t*.45,1.15,7.0-.3*t,.02,1.2,0);
 for(let i=0;i<30;i++){const f=Math.floor(i/3),z=(i%3-1)*.75+(rn(i)-.5)*.3-.1,x=-1.15-f*.62-rn(i+40)*.35+t*.1;sombra(i,{px:x,pz:z,yaw:Math.PI/2,ph:t*cor+i*1.7,anda:1.8,incl:.36,t:t+i,cara:furia(t+i*.7),mira:V(0,0,1),x:garra(t,i)})}
 heroe({px:hx,pz:0,yaw:Math.PI/2,ph:t*cor,anda:1.9,incl:.32,t,wx:0,mira:V(0,-.3,1),cara:susto(t),x:{hR:V(.05,1.05,.5),hL:V(-.12,1.16,.44),dL:V(.6,.3,.4),cL:.6}},k);
 chispas(26,i=>{const u=(t*1.4+rn(i))%1;return V(hx+.35-u*2.6,1.02+u*(rn(i+9)*.9)+Math.sin(u*9+i)*.08,(rn(i+20)-.5)*.6)},.07,.9);
 lab('HOPE',V(hx+.62,1.62,.1),1,.13,'#ffd873');lab('DOUBT',V(-.98+t*.08,2.12,0),1,.14);lab('FEAR',V(-2.3+t*.1,2.3,0),1,.14)},
3(t){const x0=-6.6,v=3.45,tj=1.85,td=1.25,xb=x0+v*tj;let x,y=0,air=0;if(t<tj)x=x0+v*t;else if(t<tj+td){const u=(t-tj)/td;x=mx(xb,4.95,u);y=4*1.25*u*(1-u);air=1}else x=4.95+.75*(1-Math.exp(-(t-tj-td)*3));const pa=t-tj-td,ag=pa>0?Math.exp(-pa*3.5):0,gira=sv(1.1,1.7,pa);
 luna.position.set(-6,60,-250);const cx=x-.75+.25*sv(1.6,2.3,t)-.55*sv(3.0,3.8,t)+.55*sv(4.4,5.6,t);camara(cx+.2,1.5+.5*sv(1.6,2.6,t),9.4-.9*sv(1.9,2.8,t)-1.6*sv(4.2,5.9,t),cx,.45+.35*sv(1.6,2.4,t),0,42);
 heroe({px:x,py:y,yaw:Math.PI/2-gira*2.2,hy:.84-.3*ag-air*.04,ph:air?1.5:t*cor*(pa>0?0:1),anda:air?2.3:pa>0?0:1.9,incl:pa>0?.15+.4*ag:.32,t,wx:0,cara:pa>1?firme(t):susto(t),x:air?{hL:V(-.45,1.5,-.1),hR:V(.25,1.55,.4)}:pa>0?{fL:V(-.13,.07,-.25*ag),fR:V(.13,.07,.28*ag+.05)}:{}},.95);
 for(let i=0;i<34;i++){const f=Math.floor(i/3),z=(i%3-1)*.85-.5+(rn(i)-.5)*.3,xs=x0-1.5-f*.68-rn(i+40)*.35,vv=3.35;let X=xs+vv*t,Y=0,g=0;const te=(-.25-xs)/vv;if(t>te){const u=t-te;Y=-4.9*u*u*.8;X=-.25+vv*.62*u;g=u*2.6}if(Y<-13)continue;sombra(i,{px:X,py:Y,pz:z,yaw:Math.PI/2,giro:g,ph:t*cor*(g?1.6:1)+i*1.7,anda:1.8,incl:.34,t:t+i,cara:g?{...susto(t+i),abre:.8}:furia(t+i*.7),x:g?{hL:V(-.4,1.7+.1*Math.sin(t*20+i),.2),hR:V(.4,1.7+.1*Math.cos(t*20+i),.2)}:garra(t,i)});if((i===1||i===7||i===13))lab(NOM[[1,2,3][(i-1)/6]],V(X,Y+2.05,z),1,.13)}
 lab('YOU',V(x,y+2.1,0),1,.17)},
4(t){bosque(0,0,0);luna.position.set(-46,120,-250);const ap=sv(5.0,5.25,t),en=sv(0,2.6,t),gz=mx(-19,-9.5,en),paso=Math.max(0,Math.sin(t*5.2))*(1-sv(2.2,2.7,t)),sac=Math.exp(-((t*5.2/Math.PI)%1)*4)*.07*(1-sv(2.4,2.8,t)),so=sv(3.1,3.6,t)*(1-ap),k=(1-ap)*(1-.65*so)*(1+.2*Math.sin(t*37)*so);luzg(1-.72*ap);
 camara(.75+Math.sin(t*41)*sac,.62+Math.sin(t*53)*sac,4.5-.35*t/6,-.12,2.15+.45*en,-3,46);
 {const o={s:5.6,piel:0x2b3462,sinb:1,ropa:{camisa:0x0e1120,pantalon:0x0b0d18,zapato:0x101118},px:-.4,pz:gz,ph:t*5.2,anda:.9*(1-sv(2.2,2.7,t)),incl:.12+.18*so,t,mira:V(0,-.55,1),x:{hL:V(-2.3,5.6+.3*Math.sin(t*2),1.6),hR:V(2.3,5.4+.3*Math.cos(t*2),1.6)}};P(o);ojos(o,.14+.05*so,'255,50,15',.085)}
 for(let i=0;i<10;i++)sombra(i,{px:(i-4.5)*1.35+(i<5?-.8:.8),pz:-5.8-rn(i)*1.5,ph:t*3+i,anda:.25,incl:.15,t:t+i,cara:furia(t+i),x:garra(t,i)});
 heroe({px:.35,pz:1.1,yaw:Math.PI-.35,incl:.05-.22*so,hy:.84-.1*so-.12*ap,t,wx:0,cara:susto(t),x:{hR:V(.5,1.22-.06*so,.22),hL:V(-.3,1.35+.1*so,.36),fL:V(-.13,.07,-.12),fR:V(.13,.07,.12)}},Math.max(0,k));
 if(so>.05)chispas(70,i=>{const u=(t*1.9+rn(i))%1;return V(mx(-.4,(rn(i+5)-.5)*3.4+.3,u),mx(5.2,.4+rn(i+8)*1.8,u),mx(gz+1.5,3.2,u))},.06,.35*so);
 lab('FEAR',V(-.4,7.0+.1*Math.sin(t*2),gz+1.4),sv(1.7,2.4,t)*(1-.6*ap),.42);},
5(t){sin();luna.position.set(-60,140,-250);const br=.03+.06*sv(.7,1.4,t)*(1+.4*Math.sin(t*9))+.35*sv(2.2,3.1,t)+.75*sv(3.45,3.95,t);luzg(.55+.25*sv(2.6,3.9,t));camara(.62-.35*sv(0,4,t),1.0,3.1-.95*sv(0,3.4,t),.03,.82+.1*sv(2.2,3.6,t),0,36);const an=sv(2.4,3.3,t);
 heroe({px:0,pz:0,yaw:.1,hy:.42,incl:.3-.2*an,t,wx:.1,mira:V(.12,-.85+.75*an,1),cara:an<.5?{...triste(t),ojo:.75*pest(t)}:firme(t),x:{hR:V(.13,.62+.16*an,.45),hL:V(-.13,.6+.16*an,.45),dL:V(.4,.4,.5),cL:.7,fL:V(-.14,.07,-.32),fR:V(.16,.07,.3),kR:V(0,.4,1),kL:V(0,-.4,1)}},br);
 chispas(24,i=>{const u=(t*.6+rn(i))%1;return br>.2?V(.13+(rn(i+4)-.5)*.6*u,.55+u*1.3,.5+(rn(i+6)-.5)*.5*u):null},.035,.9*sv(2.2,3,t))},
6(t){bosque(0,0,0);luna.position.set(38,92,-250);const w=sv(.05,1.5,t),f=mx(5.6,.42,sv(.5,2.4,t));luzg(1);const a=mx(.06,.55,sv(0,4,t));camara(Math.sin(a)*mx(5.2,6.4,t/4),mx(.7,1.5,t/4),Math.cos(a)*mx(5.2,6.4,t/4),mx(-.1,0,sv(.4,2.6,t)),mx(2.75,1.15,sv(.8,2.6,t)),-1.6,mx(50,40,sv(1,3,t)));
 {const o={s:f,piel:0x2b3462,sinb:1,ropa:{camisa:0x0e1120,pantalon:0x0b0d18,zapato:0x101118},px:-.1-.75*sv(1.5,2.4,t),pz:mx(-9.5,-1.4,sv(.5,2.4,t)),t,incl:-.12,hy:.84,mira:V(.1,f>2?-.6:.5,1),x:{hL:V(-.3*f,1.5*f,.4*f),hR:V(.3*f,1.5*f,.4*f)}};P(o);ojos(o,.14,'255,50,15',.085)}
 for(let i=0;i<18;i++){const s=i%2?1:-1;sombra(i,{px:s*(1.9+(i>>1)%3*.8),pz:-2.6-Math.floor(i/6)*1.1-2.6*sv(.3,2.2,t),ph:-t*7+i,anda:.9*(1-sv(2,2.5,t)),incl:-.12,t:t+i,cara:susto(t+i),x:{hL:V(-.12,1.5,.3),hR:V(.12,1.52,.3)}})}
 const u=sv(0,.25,t);heroe({px:.32,pz:.7,yaw:Math.PI+mx(0,2.75,sv(2.3,3.1,t)),t,wx:.1,incl:-.05,cara:t>2.6?feli(t):firme(t),x:{hR:V(.22,1.25+.6*u,.25),hL:V(-.36,.95,.1),fL:V(-.15,.07,-.05),fR:V(.15,.07,.08)}},1+.55*w*(1-.6*sv(1.6,3,t)));
 for(const r of []){const k=sv(r,1.8+r,t);if(k>0&&k<1){const m=new T.Mesh(new T.RingGeometry(k*11,k*11+.5,72),new T.MeshBasicMaterial({color:0xffd060,transparent:true,opacity:.75*(1-k),side:T.DoubleSide,depthWrite:false,fog:false,toneMapped:false}));m.rotation.x=-Math.PI/2;m.position.set(.45,.04,.7);pon(m)}}
 lab('FEAR',V(-.1-.75*sv(1.5,2.4,t),f*1.84+.14,mx(-9.5,-1.4,sv(.5,2.4,t))),1,mx(.42,.09,sv(.5,2.4,t)));lab('YOU',V(.45,2.45,.7),sv(1.6,2.1,t),.17)},
7(t){bosque(0,0,0);luna.position.set(38,92,-250);const lg=sv(0,1.7,t),hx=mx(-3,-.62,lg),da=sv(1.7,2.4,t),c=sv(2.4,3.0,t),le=sv(2.7,3.5,t);camara(mx(.9,-.3,t/6),mx(1.05,1.6,sv(3.2,5.5,t)),mx(5.0,7.6,sv(3.3,5.6,t)),0,mx(.95,1.35,sv(3,5.5,t)),-.4*sv(3,5,t),38);
 const jm=t>3.6?Math.abs(Math.sin((t-3.6)*6))*.2:0;heroe({px:hx,pz:.3,py:jm*.6,yaw:Math.PI/2-.35-.75*sv(3.4,4,t),ph:t*6.5,anda:1.0*(1-sv(1.4,1.8,t)),incl:.05+.18*da*(1-le),hy:.84-.12*da*(1-le),t,wx:0,mira:V(0,-.35*(1-le),1),cara:feli(t,.2),x:{hR:V(.2,1.1-.12*da*(1-le)+.55*sv(3.6,4,t),.5)}},1);
 const h2=V(.3,mx(.62,1.55,le),.42);const o={px:.68,pz:.3,py:jm,yaw:-Math.PI/2+.45+.75*sv(3.4,4,t),hy:mx(.2,.84,le),incl:mx(.35,0,le),t,mira:V(0,mx(-.5,0,da),1),cara:c<.5?{...triste(t)}:feli(t,.45),x:{hL:c<.5?V(-.12,.55,.36):V(-.4,1.0+.5*le,.2),hR:c<.5&&da<.5?V(.12,.55,.36):h2,fL:V(-.12,.07,mx(.42,.03,le)),fR:V(.12,.07,mx(.4,.03,le)),kL:V(0,1,.6),kR:V(0,1,.6)}};gris(0,o,c);if(c>.05)farol(mundo(o,h2.clone().add(V(0,-.05,.05))),c,1,false);
 lab(c<.5?'ALONE':'HOPE',V(.68,mx(1.42,2.2,le)+jm,.3),c<.5?1-2*c*.9:1,.16,c<.5?'#fff':'#ffd873');lab('YOU',V(hx,2.2+jm*.6,.3),1,.16);
 for(let i=1;i<25;i++){const f=Math.floor((i-1)/6),x=((i-1)%6-2.5)*1.0+(rn(i)-.5)*.35+(f%2)*.4,z=-1.7-f*1.15,k=sv(3.2+f*.42+rn(i)*.3,3.6+f*.42+rn(i)*.3,t),j=k>.9?Math.abs(Math.sin(t*6.5+i))*.16:0,p={px:x,pz:z,py:j,t:t+i,hy:mx(.78,.84,k),incl:mx(.22,0,k),mira:V(0,mx(-.5,.05,k),1),cara:k<.5?triste(t+i):feli(t+i,.4),x:k>.5?{hR:V(.24,1.6,.25),hL:V(-.38,1.0,.12)}:undefined};gris(i,p,k);if(k>.3)farol(mundo(p,V(.24,1.55,.3)),k*.8,.9,false)}},
8(t){const v=5;bosque(0,v*t,0);luna.position.set(66,96,-250);const T0=4-t,hz=.9+.35*Math.sin(-T0*1.3);camara(-.9-.5*T0/4,.75+.5*T0/4,5.4+.9*T0/4,.02,1.28,-.4);
 for(let i=0;i<30;i++){const f=Math.floor(i/6),x=(i%6-2.5)*.9+(rn(i)-.5)*.45+(f%2)*.35,z=-1.35-f*1.05-rn(i+40)*.4,w={hR:V(.26,1.45+.06*Math.sin(t*cor+i),.35)},p={px:x,pz:z,ph:-T0*cor+i*1.7,anda:1.6,incl:.2,t:t+i,cara:feli(t+i,.35),x:w};gris(i,p,1);farol(mundo(p,V(.26,1.4+.06*Math.sin(t*cor+i),.4)),.8,.9,false)}
 heroe({px:0,pz:hz,ph:-T0*cor,anda:1.8,incl:.26,t:t+4,wx:.35+.2*Math.sin(-T0*5),mira:V(.25*Math.sin(-T0*2),-.05,1),cara:feli(t,.3)},1);lab('YOU',V(0,2.2,hz),1,.2)}};

if(q===9){R.setSize(1600,1600);cam.aspect=1}if(q===10){R.setSize(2560,1440);cam.aspect=16/9}
E[9]=t=>{bosque(0,0,0);luna.position.set(0,33,-250);luna.scale.setScalar(3.1);luna.material.color.set(0xffe9a8);arb.forEach(g=>g.visible=false);roc.forEach(g=>g.visible=false);camara(0,1.5,2.75,.03,1.5,0,31);
 heroe({px:-.06,pz:0,yaw:.12,t:.4,wx:-.75,incl:.02,mira:V(.05,.02,1),cara:{ojo:1.12,ceja:.35,tri:-.12,son:1.05,ancho:1.1},x:{hR:V(.35,1.56,.3),hL:V(-.27,.92,.1)}},.8);LZ.position.z+=.25;LZ.intensity=1.5;fr.intensity=1.1};
E[10]=t=>{bosque(0,0,0);luna.position.set(66,64,-250);camara(0,1.35,8.2,0,1.42,-.5,38);
 for(let i=0;i<30;i++){const f=Math.floor(i/6),x=-3.75-(i%6)*.85-(f%2)*.4,z=-1.1-f*.95;gris(i,{px:x,pz:z,ph:i*1.7,anda:1.5,incl:.28,t:i,yaw:.45,mira:V(.3,0,1),cara:furia(.4+i*.7),x:garra(.3,i)})}
 for(let i=0;i<30;i++){const f=Math.floor(i/6),x=2.5+(i%6)*.9+(f%2)*.4,z=-1.1-f*1,p={px:x,pz:z,ph:i,anda:.3,t:i,cara:feli(.4+i,.4),x:{hR:V(.26,1.5,.3),hL:V(-.36,1.0,.12)}};gris(i,p,1);farol(mundo(p,V(.26,1.45,.35)),.9,.9,false)}
 heroe({px:1.12,pz:.9,yaw:-.15,ph:1.2,anda:.8,incl:.08,t:.4,wx:-.6,cara:{ojo:1.12,ceja:.35,tri:-.12,son:1.05,ancho:1.1},x:{hR:V(.36,1.27,.42)}},1)};

// marca cinematografica
if(q===11){R.setSize(1600,1600);cam.aspect=1}if(q===12){R.setSize(2560,1440);cam.aspect=16/9}
function cine(){sky.visible=false;est.visible=false;luna.visible=false;S.background=new T.Color(0x060a1c);S.fog.color.set(0x0a1130);S.fog.near=5;S.fog.far=24;sol.intensity=.25;hem.intensity=.22;fr.intensity=0;RIM.intensity=5}
function estampa(){const c=document.createElement('canvas');c.width=1024;c.height=1024;const x=c.getContext('2d');x.textAlign='center';x.textBaseline='alphabetic';x.lineJoin='round';
 const pinta=(tx,y,w,col)=>{let n=300;x.font=`900 ${n}px Montserrat`;n*=w/x.measureText(tx).width;x.font=`900 ${n}px Montserrat`;x.lineWidth=n*.16;x.strokeStyle='#14161f';x.save();x.translate(512,y);x.scale(1,1.75);x.strokeText(tx,0,0);x.fillStyle=col;x.fillText(tx,0,0);x.restore();return n};
 pinta('BRAVELY',560,850,'#ffffff');pinta('ANIMATED',860,860,'#ffd23c');
 const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=16;return t}
E[11]=t=>{if(PO===5&&!HE.logo)HE.logo=estampa();bosque(0,0,0);cine();arb.forEach(g=>g.visible=false);roc.forEach(g=>g.visible=false);camara(0,1.42,2.75,.03,1.57,0,33);
 if(!PO){const G={s:4.1,px:.1,pz:-4.2,py:-3.7,incl:.12};P({...G,piel:0x1a1f38,sinb:1,ropa:{camisa:0x0c0e18,pantalon:0x0c0e18,zapato:0x0c0e18}});ojos(G,.13,'255,60,20',.085);}else{const c=document.createElement('canvas');c.width=c.height=512;const x=c.getContext('2d'),g=x.createRadialGradient(256,270,20,256,270,400),K=PO===3||PO>=5?['#6b7078','#33363d','#15171b']:PO===4?['#454952','#24262c','#101115']:PO===1?['#7fd0ff','#2f7be0','#0d2a78']:['#ffe08a','#ff9a3c','#8a2f5a'];K.forEach((k,n)=>g.addColorStop(n/2,k));x.fillStyle=g;x.fillRect(0,0,512,512);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;S.background=t;LZ.color.set(0xfff0dc);S.traverse(o=>{if(o.isMesh&&o.geometry.type==='PlaneGeometry')o.visible=false});hem.intensity=1.5;sol.intensity=1.2;camara(PO===5?0:-.02,1.5,2.75,PO===5?0:.03,1.5,0,34)}
 if(PO>=6){camara(0,1.42,4.3,0,1.36,0,24);hem.intensity=1.7;LZ.position.set(1.4,2.2,2.6);LZ.intensity=1.6;LZ.color.set(0xfff0dc);fr.intensity=1.5;fr.color.set(0xfff4e6);if(PO===7){camara(0,1.36,4.3,0,1.20,0,26.6);const Y=.3,c=rellenito({col:HE.camisa===0x2f7bff?undefined:HE.camisa,osc:HE.camisa===0x2f7bff?undefined:new T.Color(HE.camisa).multiplyScalar(.55).getHex(),ver:+Q.get('forro')||undefined,lg:[.355,.815],logo:estampa(),hd:V(.03,1.6,.02),ladeo:-.07,mira:V(-Math.sin(Y),-.03,Math.cos(Y)),
  hL:V(-.5,1.40,.24),dL:V(-.22,1,.02),sL:V(-1,0,-.2),eL:V(-.8,-1,0),hR:V(.44,1.13,.36),dR:V(.26,1,.1),sR:V(1,0,.31),eR:V(.7,-1,-.2),
  cara:{ojo:1.12,parp:.22,mx:.25,my:-.4,cejas:[[[-.54,.405],[-.34,.375],[-.13,.285]],[[.12,.40],[.32,.53],[.53,.50]]],labio:[[-.20,-.27],[-.08,-.345],[.07,-.35],[.20,-.285],[.27,-.21]]}});c.rotation.y=Y;c.position.x=-.05;pon(c);return}
  pon(rellenito({logo:estampa(),hL:V(-.56,1.36,.2),hR:V(.56,1.36,.2),cara:{ojo:1.2,ceja:.5,tri:-.05,son:1.3,ancho:1.4,abre:.42}}));return}
 heroe({px:-.12,pz:0,yaw:.16,t:.4,wx:-.8,incl:.02,mira:V(-.02,.03,1),cara:{ojo:1.15,ceja:.05,tri:-.75,son:.75,ancho:1.0},x:{hR:V(.33,1.52,.3),hL:V(-.27,.92,.1),dR:V(.12,-.25,1),sR:V(1,0,-.1),cR:1.75},...(PO?{sinf:1,cara:{ojo:1.2,ceja:.45,tri:-.15,son:1.15,ancho:1.2,abre:.32},px:-.08,yaw:.1,...(PO===5?{px:0,yaw:0,incl:0,wx:-.45,mira:V(0,.02,1),cara:{ojo:1.2,ceja:.5,tri:-.05,son:1.3,ancho:1.45,abre:.42}}:{}),x:PO===5?{...(Q.get("cola")?{tf:2.9,wind:V(-.12,-.85,.1),flat:V(1,0,0),tail:.3}:{tail:.02}),hR:V(.4,1.5,.07),eR:V(.8,-1,0),dR:V(.14,1,.02),sR:V(1,0,-.05),cR:'v',hL:V(-.4,1.5,.07),eL:V(-.8,-1,0),dL:V(-.14,1,.02),sL:V(-1,0,-.05),cL:'v'}:PO?{hR:V(.4,1.52,.07),eR:V(.8,-1,0),dR:V(.1,1,.02),sR:V(1,0,-.18),cR:.1,hL:V(-.27,.92,.1)}:{hR:V(.2,.98,.1),hL:V(-.2,.98,.1),eR:V(1,0,-.25),eL:V(-1,0,-.25),dR:V(-.75,-.5,.3),dL:V(.75,-.5,.3),cL:.5,cR:.5}}:{})},.72);LZ.position.add(V(.12,.12,.3));LZ.intensity=PO?1.2:1.15;LZ.color.set(0xffb27a);fr.intensity=PO?1.5:.55;fr.color.set(PO?0xfff4e6:0xbfd0ff)};
E[12]=t=>{bosque(0,0,0);cine();RIM.position.set(-2,4,-8);camara(0,1.15,7.4,0,1.38,-.5,38);S.fog.far=30;
 const G={s:5.2,px:.95,pz:-9,py:-5.75,incl:.12};P({...G,piel:0x2b3462,sinb:1,ropa:{camisa:0x0c0e18,pantalon:0x0c0e18,zapato:0x0c0e18},x:{hL:V(-2.4,5.6,1.2),hR:V(2.4,5.6,1.2)}});ojos(G,.13,'255,60,20',.085);
 for(let i=0;i<96;i++){const f=Math.floor(i/16),x=(i%16-7.5)*.95+(rn(i)-.5)*.5+(f%2)*.45,z=-1.9-f*1.0;if(f===0&&Math.abs(x-1.6)<1)continue;const o={px:x,pz:z,ph:i*1.7,anda:1.2,incl:.26,x:garra(.3,i)};sombra(i,o)}
 heroe({px:1.45,pz:1.0,yaw:-.22,ph:1.2,anda:.7,incl:.04,t:.4,wx:.7,mira:V(-.05,.03,1),cara:{ojo:1.15,ceja:.05,tri:-.75,son:.75,ancho:1},x:{hR:V(.35,1.5,.36)}},.8);LZ.intensity=2.4;LZ.color.set(0xffb27a);LZ.position.add(V(.15,.1,.35));fr.intensity=.5;fr.color.set(0xbfd0ff)};
window.dibuja=t=>{for(const o of vivos){S.remove(o);o.traverse(m=>{if(m.geometry&&m.geometry.type!=='SphereGeometry'&&!m.isSprite)m.geometry.dispose()})}vivos=[];const n=-3.6;sol.position.set(n,6,5);sol.target.position.set(q===3?3:0,0,0);if(q===3)sol.position.x+=3;sol.target.updateMatrixWorld();if(q<9)luzg(1);E[q](t);if(q<9){const c=cam.position,f=V(0,0,-1).applyQuaternion(cam.quaternion);chispas(34,i=>{const u=(t*(.10+rn(i)*.12)+rn(i+30))%1,d=2.2+rn(i+60)*6;return c.clone().addScaledVector(f,d).add(V((rn(i+90)-.5)*d*.55+Math.sin(t*1.3+i)*.15,(u-.5)*d*.95,0))},.05,.75)}R.render(S,cam)};const ff=new FontFace('Montserrat','url(/Montserrat-Black.ttf)');ff.load().then(f=>{document.fonts.add(f);document.title='listo'});
