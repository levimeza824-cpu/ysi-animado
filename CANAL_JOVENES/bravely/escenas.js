import * as T from 'three';import {V,habla,figura,piedra,cielo,bone,ball,mat,cara,ik} from './mundo.js';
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
S.fog=new T.Fog([0xf6b98a,0x2a3068,0xffdcae][mood],16,62);
const sol=new T.DirectionalLight([0xffbd78,0x8fa4ff,0xffdc9a][mood],[4.2,1.1,4.2][mood]);sol.position.set(-3.6,4,-6);sol.castShadow=true;sol.shadow.mapSize.set(2048,2048);Object.assign(sol.shadow.camera,{left:-7,right:7,top:7,bottom:-7,near:.1,far:40});sol.shadow.bias=-.0006;sol.shadow.normalBias=.015;sol.shadow.radius=5;S.add(sol,sol.target);
const hem=new T.HemisphereLight([0xffdcc4,0x97a4ff,0xfff0dc][mood],[0x8a6a80,0x363a66,0xa88a86][mood],[1.9,1.25,2.2][mood]);S.add(hem);
const fr=new T.DirectionalLight([0xf4e2ff,0xffdc9c,0xfff4e6][mood],[1.7,1.3,1.8][mood]);fr.position.set(2.5,3,7);S.add(fr);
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

// comparacion de ropa: q 1 sin ropa, 2 todos de colores, 3 blanco y negro, 4 el heroe de colores y la multitud en gris
const HE={camisa:0x2f7bff,pantalon:0x27325e,zapato:0xe8413a},CC=[[0xe85d5d,0x3b4a7a,0xf5f5f5],[0xf2bf2b,0x4a3a2c,0x2b2b2b],[0x8a5bd6,0x2f2f3f,0xf2bf2b],[0x17a398,0x5a4632,0xe85d5d],[0xf07a1c,0x2b3a5a,0xf5f5f5],[0xe85d8f,0x3a3a4a,0x17a398]];
const luna=new T.Mesh(new T.CircleGeometry(16,48),new T.MeshBasicMaterial({color:0xfff6dc,fog:false,toneMapped:false}));luna.position.set(38,92,-250);S.add(luna);
const vm=q===1?0:q===2?1:q===3?2:3;
const enojo=(t)=>({ojo:.95*pest(t),ceja:-.25,tri:-.9,son:-.8,ancho:.9,abre:.25+.2*Math.sin(t*9)});
window.dibuja=t=>{for(const o of vivos){S.remove(o);o.traverse(m=>m.geometry&&m.geometry.dispose&&!m.geometry.comp&&m.geometry.type!=='SphereGeometry'&&m.geometry.dispose())}vivos=[];sol.position.set(-3.6,5,5);sol.target.position.set(0,0,0);
 const w=9,c=(i)=>{const k=CC[i%6];return vm===0?undefined:vm===1?{camisa:k[0],pantalon:k[1],zapato:k[2]}:{camisa:[0x4a4d5a,0x33353f,0x6a6d7a][i%3],pantalon:0x24262e,zapato:0x15161b}};
 for(let i=0;i<34;i++){const f=Math.floor(i/6),x=(i%6-2.5)*.82+(rn(i)-.5)*.5+(f%2)*.35,z=-2.1-f*.95-rn(i+40)*.5;P({s:.92+rn(i+9)*.12,piel:vm===1?PIEL:0xa9adba,sinb:1,ropa:c(i),px:x,pz:z,ph:t*w+i*1.7,anda:1.2,incl:.28,t:t+i,mira:V(0,-.05,1),cara:enojo(t+i*.7),x:{hL:V(-.16,1.15+.1*Math.sin(t*8+i),.5),hR:V(.2,1.0+.1*Math.cos(t*8+i),.45)}})}
 P({s:1.05,px:-.1,pz:1.1,ph:t*w,anda:1.35,incl:.24,t,ropa:vm===0?undefined:vm===2?{camisa:0xf7f7f7,pantalon:0x1d1e24,zapato:0xf7f7f7}:HE,wx:.5,mira:V(.1,-.05,1),cara:{ojo:1.1*pest(t),ceja:.5,tri:.5,son:-.3,ancho:.8,abre:.25}});
 cam.fov=38;cam.position.set(-.9,1.05,6.3);cam.lookAt(0,1.25,-.6);cam.updateProjectionMatrix();R.render(S,cam)};document.title='listo';
