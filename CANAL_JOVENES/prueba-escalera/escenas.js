import * as T from 'three';import {V,habla,figura,piedra,cielo,escalera,bone,mat} from './mundo.js';
const q=new URLSearchParams(location.search).get('e');
const R=new T.WebGLRenderer({antialias:true,preserveDrawingBuffer:true});R.setSize(1080,1920);document.body.append(R.domElement);
R.shadowMap.enabled=true;R.shadowMap.type=T.PCFSoftShadowMap;R.toneMapping=T.ACESFilmicToneMapping;
const S=new T.Scene();let vivos=[];const pon=o=>{S.add(o);vivos.push(o)};const F=p=>pon(figura({color:PIEL,scarf:NAR,...p}));
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),sv=(a,b,t)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},mz=(a,b,t)=>a.clone().lerp(b,t);const NAR=0xf07a1c,PIEL=0xf6f3ec;
function luz(col,i,pos,tg,h1,h2,hi,sz=6){const d=new T.DirectionalLight(col,i);d.position.copy(tg).add(pos);d.target.position.copy(tg);d.castShadow=true;d.shadow.mapSize.set(4096,4096);Object.assign(d.shadow.camera,{left:-sz,right:sz,top:sz,bottom:-sz,near:.1,far:60});d.shadow.bias=-.0006;d.shadow.normalBias=.012;d.shadow.radius=5;S.add(d,d.target,new T.HemisphereLight(h1,h2,hi))}
function muro(){const t=piedra([122,128,148]);t.repeat.set(12,12);const m=new T.Mesh(new T.PlaneGeometry(108,108),new T.MeshStandardMaterial({map:t,roughness:.95}));m.position.y=54;m.receiveShadow=true;S.add(m);
  const s=piedra([132,124,118],1024,false);s.repeat.set(16,16);const f=new T.Mesh(new T.PlaneGeometry(110,60),new T.MeshStandardMaterial({map:s,roughness:1}));f.rotation.x=-Math.PI/2;f.position.z=29;f.receiveShadow=true;S.add(f)}
const cam=new T.PerspectiveCamera(50,1080/1920,.05,900);
const dia=()=>S.add(cielo([22,66,170],[62,128,226],[178,208,240],[255,250,240],[176,170,186],.53));

let cuadro;const LUR=15/44;
if(q==='1'){dia();muro();luz(0xfff4e4,3.7,V(-3.2,5,5.5),V(0,1,1.4),0xcfdcff,0x7a726c,1.5);S.add(escalera(V(1.0,0,.95),V(1.0,9,.05),26));
 cuadro=t=>{const b=Math.sin(t*2.4)*.008,pat=Math.sin(t*7)*.03*sv(.2,.6,t),w=Math.sin(t*9);
  F({t,s:1,hip:V(-.38,.85+b,1.5),neck:V(-.36+pat*.2,1.41+b,1.5),right:V(-1,0,0),fL:V(-.27,.07,1.52),fR:V(-.53,.07,1.5),hR:V(-.7,.86+b,1.56),hL:V(.12+pat,1.23,1.60),eL:V(.6,-.8,-.4),eR:V(-1,0,-.5),dL:V(.9,-.12,.2),sL:V(0,0,1),cL:.55,tL:V(.25,0,1),tR:V(-.3,0,1),tail:.62,wind:V(-.85,.02,-.1),tf:1,head3:V(-.33+.03*sv(0,.8,t),1.655+b,1.53)});
  F({t:t+.4,s:.6,head:1.18,hip:V(.3+w*.006,.52+b,1.62),neck:V(.31+pat*.3,.86+b,1.62),right:V(-1,0,0),fL:V(.41,.045,1.64),fR:V(.2,.045,1.62),hL:V(.6+w*.07,1.13-Math.abs(w)*.01,1.72),eL:V(1,-.5,0),dL:V(.2+w*.5,1,.05),sL:V(1,-w*.4,0),cL:0,hR:V(.08,.55+b,1.68),eR:V(-1,0,-.4),tL:V(.3,0,1),tR:V(-.25,0,1),tail:.55,wind:V(-.8,-.12,-.1),tf:1});
  cam.fov=45;cam.position.set(-.25+t*.1,1.0,5.75-t*.2);cam.lookAt(.1,1.1,1.2)}}
if(q==='2'){dia();muro();luz(0xfff4e4,3.8,V(-4,7,4.5),V(0,2.6,.5),0xcfdcff,0x6d6a70,1.4,7);
 const a=V(0,0,1.15),b=V(0,15,.08),z=y=>a.z+(b.z-a.z)*y/15;S.add(escalera(a,b,44));
 const paso=(ph,o,y0)=>{const u=ph+o,n=Math.floor(u),f=u-n,k=cl((f-.45)/.55);return [y0+2*LUR*(n-o+k*k*(3-2*k)),Math.sin(k*Math.PI)]};
 cuadro=t=>{const ph=t*1.15,y=1.85+LUR*.6+2*LUR*(ph-.27),B=Math.round((1.85)/LUR-.6),r=i=>(B+i+.6)*LUR,sw=Math.sin(ph*Math.PI*2);
  F({t,s:1,hip:V(-.5,.84,1.78),neck:V(-.42,1.39,1.7),right:V(.6,0,.8),fL:V(-.72,.07,1.55),fR:V(-.42,.07,2.05),hL:V(-.23,1.42,z(1.42)+.05),hR:V(.2,1.12,z(1.12)+.08),eL:V(-.6,-1,.2),eR:V(.4,-1,.6),dL:V(.2,1,-.1),dR:V(.1,1,-.1),cL:.85,cR:.85,tail:.6,wind:V(.55,.0,.75),head3:V(-.43,1.635,1.745)});
  const [f1,l1]=paso(ph,0,r(0)),[f2,l2]=paso(ph,.5,r(1)),[h1,m1]=paso(ph,.5,r(3)),[h2,m2]=paso(ph,0,r(4)-LUR);const hy=y+.42+.06;
  F({t:t+.3,s:.6,head:1.18,hip:V(sw*.02,hy,z(hy)+.27),neck:V(sw*.03,hy+.34,z(hy)+.25),right:V(1,-sw*.12,0),fL:V(-.1,f1+.05,z(f1)+.06+l1*.09),fR:V(.1,f2+.05,z(f2)+.06+l2*.09),hL:V(-.11,h1-.03+.68*0,z(h1)+.05+m1*.08),hR:V(.11,h2-.03,z(h2)+.05+m2*.08),eL:V(-1,-.7,.3),eR:V(1,-.7,.3),dL:V(0,1,-.3),dR:V(0,1,-.3),cL:.9-m1*.7,cR:.9-m2*.7,kL:V(-.8,.2,.6),kR:V(.8,.2,.6),tL:V(0,0,-1),tR:V(0,0,-1),tail:.6,wind:V(.55,.1,.75)});
  cam.fov=70;cam.position.set(-2.5+t*.06,.45+t*.03,2.1);cam.lookAt(.35,2.25+t*.3,1.15)}}
if(q==='3'){S.add(cielo([62,58,132],[214,122,128],[255,196,120],[255,226,178],[190,110,130],.52,[.75,.455]));
 const s=piedra([168,140,128],2048,true);s.repeat.set(9,9);const f=new T.Mesh(new T.PlaneGeometry(70,70),new T.MeshStandardMaterial({map:s,roughness:.95}));f.rotation.x=-Math.PI/2;f.receiveShadow=true;S.add(f);S.fog=new T.Fog(0xffc890,14,60);
 luz(0xffc27a,4.4,V(-2.6,2.3,-5),V(0,.5,0),0xffd2b0,0x8a6a86,1.9);const l=new T.DirectionalLight(0xe6dcff,1.3);l.position.set(3,3,6);S.add(l);
 cuadro=t=>{const g=sv(1.05,1.45,t),imp=Math.exp(-Math.max(0,t-1.25)*5)*Math.sin(Math.max(0,t-1.25)*11)*.05,x=.30+Math.max(0,1.25-t)*1.75,run=1-sv(1.05,1.3,t),ph=t*15,br=Math.sin(t*3)*.006;
  F({t,s:1,hip:V(-.34-imp*.5,.45,0),neck:V(-.24-imp,.99+br,0),right:V(0,0,1),fL:V(-.72,.08,-.1),fR:V(-.02,.07,.13),kL:V(1,-1,0),kR:V(1,.6,0),tL:V(-1,-.2,0),tR:V(1,0,0),hL:mz(V(.22,1.0,-.42),V(.27,.76,-.15),g),hR:mz(V(.24,.95,.46),V(.28,.72,.17),g),eL:V(0,-1,-.5),eR:V(-.1,-1,.6),dL:mz(V(1,.3,-.2),V(.6,-.1,.8),g),dR:mz(V(1,.3,.2),V(.75,-.1,-.45),g),sR:V(0,-1,0),cL:.1+g*.4,cR:.1+g*.3,tail:.75,wind:V(-.9,.12,.1),head3:V(-.17-imp+.05*g,1.235+br-.01*g,-.05*g)});
  const lean=.10*run+.05*g,up=Math.abs(Math.sin(ph))*.04*run,hx=x-.0-imp*.5,ft=k=>{const a=ph+k;return V(hx+.04+Math.cos(a)*.17*run,.05+Math.max(0,Math.sin(a))*.17*run,k?.06:-.06)};
  F({t:t+.3,s:.62,head:1.18,hip:V(hx,.5+up,.0),neck:V(hx-lean,.85+up,.0),right:V(0,0,-1),fL:ft(0).setZ(.06),fR:ft(Math.PI).setZ(-.06),hL:mz(V(hx-.36,.86+up,.2),V(-.12,.93,.2),g),hR:mz(V(hx-.36,.88+up,-.2),V(-.12,.93,-.17),g),eL:V(.2,-1,.7),eR:V(.2,-1,-.7),dL:mz(V(-1,.2,0),V(-.9,.1,-.4),g),dR:mz(V(-1,.2,0),V(-.9,.1,.4),g),cL:.1+.3*g,cR:.1+.3*g,tail:.7,wind:V(.85,.1,.1),head3:V(hx-lean*1.5-.01*g,1.085+up,.1*g)});
  const o=-.12+t*.13;cam.fov=36;cam.position.set(Math.sin(o)*5.2+.1,.66+t*.05,Math.cos(o)*(5.5-t*.25));cam.lookAt(-.02,.95,0)}}

const pest=t=>{const u=t%2.6;return u>2.42&&u<2.56?.1:1};
if(q==='4'||q==='5'||q==='6'){dia();muro();luz(0xfff4e4,3.6,V(-3.2,4.4,5.5),V(0,1,1.4),0xcfdcff,0x8a827c,1.65);S.add(escalera(V(1.0,0,.95),V(1.0,9,.05),26));
 cuadro=t=>{const son=q==='4',pap=q==='5',hp=habla(t,pap||(q==='6'&&t>1.1&&t<2.3)),hh=habla(t+.3,son&&t<2.1),b=Math.sin(t*2.4)*.006,nod=Math.sin(t*4)*.012;
  const mp=V(.62,-.42+nod*2,.9),mh=q==='6'?V(-.5,.35,1):V(-.62,.46+nod*2,.95);
  F({t,s:1,hip:V(-.36,.47,1.5),neck:V(-.3,1.01+b,1.53),right:V(-.93,0,.38),fL:V(.02,.07,1.75),fR:V(-.62,.08,1.12),kL:V(.4,.6,1),kR:V(.3,-1,1),tL:V(.4,0,1),tR:V(-.4,-.2,-1),hL:V(.13,.80+b,1.72),eL:V(.2,-1,.4),hR:V(-.2,.56,1.86+nod),eR:V(-1,-.3,-.2),dL:V(.95,.1,.1),sL:V(0,0,1),cL:.5,dR:V(.5,-.1,.7),cR:.4,tail:.62,wind:V(-.85,.05,-.2),tf:1,head3:V(-.26,1.255+b+nod*.3,1.575),
    mira:q==='6'?V(.45,-.25,1):mp,cara:{ojo:pest(t+.7),ceja:q==='6'?.6:.25,tri:q==='6'?.2:.75,abre:hp,ancho:.95+.25*Math.sin(t*9)*Math.min(1,hp*2),son:q==='6'?1:.55,mx:.5,my:-.25}});
  F({t:t+.4,s:.6,head:1.22,hip:V(.36,.52+b,1.62),neck:V(.36,.86+b,1.62),right:V(-.9,0,-.4),fL:V(.47,.045,1.6),fR:V(.27,.045,1.66),hL:V(.62,.74+Math.sin(t*5)*.05*(son?1:.2),1.78),eL:V(1,-.6,-.2),dL:V(.6,.5,.5),cL:.1,hR:V(.16,.60+b,1.76),eR:V(-1,-.3,-.4),dR:V(-.2,-1,.3),tL:V(.3,0,1),tR:V(-.3,0,1),tail:.55,wind:V(-.8,.05,-.35),tf:1,
    mira:mh,cara:{ojo:pest(t)*(son?1.12:1),ceja:son?1:.5,tri:son?.6:.3,abre:hh,ancho:.9+.25*Math.sin(t*10)*Math.min(1,hh*2),son:q==='6'?1:son?.1:.6,mx:-.4,my:.3}});
  if(son){cam.fov=30;cam.position.set(-.5+t*.05,1.0,4.0-t*.1);cam.lookAt(.3,.93,1.6)}
  if(pap){cam.fov=30;cam.position.set(.62-t*.05,1.0,4.05-t*.1);cam.lookAt(-.1,1.12,1.55)}
  if(q==='6'){cam.fov=36;cam.position.set(.1+t*.05,.95,4.9-t*.15);cam.lookAt(.06,.86,1.55)}}}
window.dibuja=t=>{for(const o of vivos){S.remove(o);o.traverse(m=>m.geometry&&m.geometry.dispose())}vivos=[];cuadro(t);cam.updateProjectionMatrix();R.render(S,cam)};
document.title='listo';
