// Escenarios propios hechos con código: casa, salón, calle, parque, bus y camión.
import * as T from 'three';import {V,ball,bone,mat} from './mundo.js';
const NEG=new T.MeshBasicMaterial({color:0x1b2036,side:T.BackSide});const C={};export const mt=(c,r=.85)=>C[c+'_'+r]||(C[c+'_'+r]=mat(c,r));
export function B(g,w,h,d,x,y,z,c,o=.02,m){const a=new T.Mesh(new T.BoxGeometry(w,h,d),m||mt(c));a.position.set(x,y,z);a.castShadow=a.receiveShadow=true;g.add(a);if(o){const e=new T.Mesh(new T.BoxGeometry(w+o*2,h+o*2,d+o*2),NEG);e.position.set(x,y,z);g.add(e)}return a}
export function cil(g,r,h,x,y,z,c,rx=0,rz=0,o=.02,r2){for(const [e,m] of [[0,mt(c)],[o,NEG]]){if(e||!e&&m!==NEG){const a=new T.Mesh(new T.CylinderGeometry((r2??r)+e,r+e,h+2*e,28),m);a.position.set(x,y,z);a.rotation.set(rx,0,rz);if(!e)a.castShadow=a.receiveShadow=true;g.add(a)}}}
export function letrero(txt,w,h,bg,fg,size=.5,W=1024){const c=document.createElement('canvas');c.width=W;c.height=W*h/w|0;const x=c.getContext('2d');if(bg){x.fillStyle=bg;x.fillRect(0,0,c.width,c.height)}x.fillStyle=fg;x.textAlign='center';x.textBaseline='middle';const L=txt.split('|'),s=c.height*size;x.font=`${s}px M`;L.forEach((l,i)=>x.fillText(l,W/2,c.height/2+(i-(L.length-1)/2)*s*1.15,W*.94));const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;
  return new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshStandardMaterial({map:t,roughness:.9,transparent:!bg}))}
function arbol(g,x,z,k=1,c=0x5fae4e){bone(g,V(x,0,z),V(x,1.5*k,z),.14*k,.11*k,mt(0x8a5a3a),.02);for(const [a,b,d,r] of [[0,2.2,0,.85],[-.6,1.9,.1,.6],[.6,1.95,-.1,.62],[.1,2.8,.05,.55]])ball(g,V(x+a*k,b*k,z+d*k),r*k,mt(c),.022)}
function casa(g,x,z,c,t,lado,alto=3){const s=lado;B(g,3.6,alto,4.2,x,alto/2,z,c);
  const f=new T.Shape();f.moveTo(-2.45,0);f.lineTo(2.45,0);f.lineTo(0,1.6);const e=new T.ExtrudeGeometry(f,{depth:4,bevelEnabled:false});e.translate(0,0,-2);const r=new T.Mesh(e,mt(t));r.rotation.y=Math.PI/2;r.position.set(x,alto,z);r.castShadow=true;g.add(r);const q=new T.Mesh(e,NEG);q.rotation.y=Math.PI/2;q.position.set(x,alto-.02,z);q.scale.set(1.02,1.03,1.012);g.add(q);
  const X=x-s*1.82;for(const dz of [-1.2,1.2]){B(g,.06,.95,.85,X,alto*.62,z+dz,0xfdfaf0,.02);B(g,.07,.75,.65,X-s*.01,alto*.62,z+dz,0x86c5ea,0)}B(g,.08,1.5,.8,X,.75,z,0x6a4a7c);}
export function calle(){const g=new T.Group();
  B(g,400,.1,400,0,-.12,0,0x86c96a,0);B(g,5,.1,170,0,-.05,-20,0x5d6278,0);for(const s of [-1,1]){B(g,1.7,.16,170,s*3.3,0,-20,0xd9d3c6,.015)}
  for(let i=0;i<34;i++)B(g,.14,.02,1.5,0,.006,48-i*4,0xfff4d0,0);
  const cs=[0xffd9a0,0xf4a9a0,0xa9d8d0,0xc9b8ea,0xf7e39a,0xb9d9f4],ts=[0xc25b4a,0x5a6fa8,0x9a5a86,0x4f8a80];
  for(let i=0;i<15;i++)for(const s of [-1,1]){const z=24-i*6;casa(g,s*7.4,z,cs[(i*2+(s>0?3:0))%6],ts[(i+(s>0?1:0))%4],s,2.8+(i*7%3)*.35);if(i%2===(s>0?1:0))arbol(g,s*4.9,z+3,.8+.1*(i%3),i%3?0x5fae4e:0x7cbf55)}
  for(let i=0;i<9;i++)ball(g,V(Math.cos(i*.7)*110,-18,Math.sin(i*.7)*110),38+i%3*5,mt(i%2?0x7fbf8a:0x93cc9a),0);
  return g}
export function parque(){const g=new T.Group();B(g,400,.1,400,0,-.05,0,0x86c96a,0);
  for(const [x,z,k] of [[-5,-4,1.1],[5.6,-5,1.25],[-8,-9,1.4],[2,-10,1.2],[9,-11,1.5],[-2.5,-12,1.3],[-11,-3,1.2],[12,-4,1.2]])arbol(g,x,z,k,(x*z)%2?0x5fae4e:0x7cbf55);
  for(let i=0;i<7;i++)casa(g,-21+i*7,-20,[0xffd9a0,0xf4a9a0,0xa9d8d0,0xc9b8ea][i%4],[0xc25b4a,0x5a6fa8,0x9a5a86][i%3],i<4?-1:1,3);
  for(let i=0;i<30;i++)B(g,.12,.8,.12,-14.5+i,.4,-7,0xfdfaf0,.015);for(const y of [.35,.65])B(g,30,.09,.06,0,y,-7,0xfdfaf0,.015);
  for(let i=0;i<9;i++)ball(g,V(Math.cos(i*.7)*110,-18,Math.sin(i*.7)*110),38+i%3*5,mt(i%2?0x7fbf8a:0x93cc9a),0);return g}
function cuarto(g,p1,p2,sue,w=9,d=7,h=4){B(g,w,.1,d,0,-.05,0,sue,0);B(g,w,h,.1,0,h/2,-d/2,p1,0);for(const s of [-1,1])B(g,.1,h,d,s*w/2,h/2,0,p2,0);B(g,w,.16,.14,0,.08,-d/2+.06,0xfdfaf0,.012)}
function ventana(g,x,y,z,w=1.5,h=1.3){B(g,w+.2,h+.2,.08,x,y,z,0xfdfaf0);B(g,w,h,.09,x,y,z+.01,0x9ed6f4,0);B(g,.07,h,.11,x,y,z+.02,0xfdfaf0,0);B(g,w,.07,.11,x,y,z+.02,0xfdfaf0,0)}
export function casaIn(){const g=new T.Group();cuarto(g,0xffdf9e,0xf6cb86,0xc98d5e,9,7,5.5);for(let i=0;i<9;i++)B(g,.02,.012,7,-4+i,.004,0,0xa87248,0);
  ventana(g,-1.4,2.2,-3.4);B(g,5,1,.7,-1.6,.5,-3.05,0x6fb7ae);B(g,5.1,.1,.8,-1.6,1.05,-3.02,0xfdfaf0);B(g,1.1,2.5,.9,2.2,1.25,-2.95,0xf3f5f8);B(g,.06,.6,.08,1.8,1.6,-2.46,0x8a90a4,.01);B(g,.9,.02,.92,2.2,1.05,-2.94,0x8a90a4,0);
  for(const x of [-3.3,.4])B(g,1.3,.8,.45,x,2.6,-3.2,0x6fb7ae);cil(g,.16,.3,-2.6,1.25,-2.95,0xe86a5c);cil(g,.12,.24,-.4,1.22,-2.95,0x5a86d8);
  B(g,1.9,.09,1.1,-2.6,.86,-.9,0xb9774a);for(const a of [-1,1])for(const b of [-1,1])B(g,.09,.84,.09,-2.6+a*.85,.42,-.9+b*.45,0x935a36);cil(g,.2,.09,-2.4,.95,-.8,0xfdfaf0,0,0,.012,.26);return g}
export function aula(){const g=new T.Group();cuarto(g,0xbfe3dd,0xa8d3cd,0xd9b98a,12,9,6.5);B(g,5.2,2,.1,0,2.15,-4.4,0x8a5a3a);B(g,5,1.8,.12,0,2.15,-4.38,0x2f6b58,0);B(g,5,.08,.2,0,1.16,-4.3,0x8a5a3a,.01);ventana(g,-4.4,2.2,-4.4);ventana(g,4.4,2.2,-4.4);B(g,1.8,.95,.7,4.1,.47,-3.1,0xa8683f);return g}
export function pupitre(g,x,z,c=0xe0a765){B(g,.95,.07,.6,x,.72,z,c,.014);for(const a of [-1,1])for(const b of [-1,1])B(g,.05,.7,.05,x+a*.42,.35,z+b*.24,0x7a8096,.01)}
export function silla(rot=0,k=0){const g=new T.Group();const p=(w,h,d,x,y,z,c,a)=>{const q=new T.Group();B(q,w,h,d,0,0,0,c,.013);q.position.set(x*(1+k*.9),y*(1-k)+k*.05,z*(1+k*.8));q.rotation.set(a*k*1.3,a*k,a*k*1.5);g.add(q)};p(.5,.06,.48,0,.45,0,0xe86a5c,.1);p(.5,.5,.06,0,.75,-.23,0xe86a5c,-1);for(const [i,a,b] of [[1,-1,-1],[-1,1,-1],[1.3,-1,1],[-1.2,1,1]])p(.05,.44,.05,a*.21,.22,b*.2,0x7a8096,i);g.rotation.y=rot;return g}
function rueda(g,x,y,z,r,giro,w=.3){const q=new T.Group();cil(q,r,w,0,0,0,0x2b2f42,0,Math.PI/2);cil(q,r*.55,w+.04,0,0,0,0xd9dee8,0,Math.PI/2,.01);for(let i=0;i<3;i++){const b=B(q,w+.07,r*.95,.07,0,0,0,0x7a8096,0);b.rotation.x=i*Math.PI/3}q.position.set(x,y,z);q.rotation.x=giro;g.add(q)}
// camión: el frente está en z=0 y mira a +z. dano 0..1 = abollado alrededor del héroe
export function camion(giro=0,dano=0){const G=new T.Group(),g=new T.Group();G.add(g);
  const R=0xe5483f;for(const s of [-1,1]){const h=new T.Group();h.position.set(s*1.15,0,0);h.rotation.y=-s*dano*.62;const x=-s*.575;B(h,1.15,1.15,1.9,x,1.05,-.95,R);B(h,1.15,.28,.2,x,.5,.04,0xd9dee8);for(let i=0;i<3;i++)B(h,.62,.08,.05,x-s*.2,.85+i*.17,.01,0x2b2f42,0);
    cil(h,.17,.1,x+s*.33,1.08,.02,0xfff3b0,Math.PI/2);const te=B(h,1.15,1.1,1.45,x,2.17,-1.17,R);B(h,1.0,.8,.06,x,2.2,-.43,0x9ed6f4,.02);B(h,.05,.6,1,x+s*.58,2.2,-1.1,0x9ed6f4,0);h.scale.z=1-dano*.32;g.add(h)}
  B(g,1.9,2.1,.9,0,1.6,-1.65,0x3a3f58);B(g,2.5,2.9,4.6,0,2.05,-4.4,0xfdfaf0);const p=.5;for(const s of [-1,1]){const l=letrero('EXTRA SOFT|PILLOWS',4,1.8,null,'#e5483f',.33);l.position.set(s*1.29,2.1,-4.4);l.rotation.y=s*Math.PI/2;g.add(l);rueda(g,s*1.08,p,-1.1,p,giro);rueda(g,s*1.08,p,-4.2,p,giro);rueda(g,s*1.08,p,-5.6,p,giro)}
  g.rotation.x=0;return G}
// bus visto de lado (largo en x), abierto en las ventanas
export function bus(giro=0){const g=new T.Group(),c=0x4a90d9;B(g,7,1.15,2.1,0,.95,0,c);B(g,7,.14,2.1,0,1.6,0,0xfdfaf0,.01);B(g,7.05,.5,2.15,0,3.35,0,c);for(let i=0;i<6;i++)B(g,.14,1.6,.14,-3.4+i*1.36,2.4,.98,c,.015);B(g,7,1.6,.06,0,2.4,-1,0xdff0fa,0);for(let i=0;i<6;i++)B(g,.14,1.6,.12,-3.4+i*1.36,2.4,-.95,c,0);
  const l=letrero('SCHOOL BUS',2.6,.4,null,'#ffffff',.85);l.position.set(0,3.35,1.1);g.add(l);return g}
export function ruedas(giro){const g=new T.Group();for(const x of [-2.3,2.3])for(const z of [-.95,.95]){const q=new T.Group();rueda(q,0,0,0,.45,giro,.28);q.rotation.y=Math.PI/2;q.position.set(x,.45,z);g.add(q)}return g}
export const grieta=(()=>{const c=document.createElement('canvas');c.width=c.height=1024;const x=c.getContext('2d');let s=11;const r=()=>(s=s*16807%2147483647)/2147483647;x.strokeStyle='#1b2036';x.lineCap='round';
  const rama=(X,Y,a,w,n)=>{for(let i=0;i<n;i++){const l=34+r()*42,b=a+(r()-.5)*1.1,p=X+Math.cos(b)*l,q=Y+Math.sin(b)*l;x.lineWidth=w;x.beginPath();x.moveTo(X,Y);x.lineTo(p,q);x.stroke();X=p;Y=q;w*=.8;if(r()<.4&&w>4)rama(X,Y,a+(r()-.5)*2.2,w*.7,n-i-2)}};for(let i=0;i<13;i++)rama(512,512,i/13*6.283+r()*.3,17,8);
  const t=new T.CanvasTexture(c);t.anisotropy=8;const m=new T.MeshBasicMaterial({map:t,transparent:true,depthWrite:false,polygonOffset:true,polygonOffsetFactor:-4,polygonOffsetUnits:-4});return (x,y,z,k)=>{const p=new T.Mesh(new T.PlaneGeometry(k,k),m);p.rotation.x=-Math.PI/2;p.position.set(x,y,z);return p}})();
