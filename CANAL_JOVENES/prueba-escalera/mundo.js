// Muñecos y mundo 3D hechos con código (sin créditos). Diseño propio: padre e hijo con bufanda naranja.
import * as T from 'three';
export const V=(x,y,z)=>new T.Vector3(x,y,z);
const INK=new T.MeshBasicMaterial({color:0x10131c,side:T.BackSide,polygonOffset:true,polygonOffsetFactor:2,polygonOffsetUnits:60});
export const mat=(c,r=.55)=>new T.MeshStandardMaterial({color:c,roughness:r,metalness:0});
function sh(m){m.castShadow=m.receiveShadow=true;return m}
const ES={};const esf=(a,b)=>{const k=a+'_'+b;if(!ES[k]){ES[k]=new T.SphereGeometry(1,a,b);ES[k].dispose=()=>{}}return ES[k]};const seg=r=>r>.1?[40,28]:r>.03?[18,14]:[10,8];
export function ball(g,p,r,m,o=.007){const a=sh(new T.Mesh(esf(...seg(r)),m));a.scale.setScalar(r);a.position.copy(p);g.add(a);if(o){const b=new T.Mesh(esf(...seg(r)),INK);b.scale.setScalar(r+o);b.position.copy(p);g.add(b)}return a}
export function bone(g,a,b,r1,r2,m,o=.007){const d=b.clone().sub(a),L=d.length();if(L<1e-4)return;
  const q=new T.Quaternion().setFromUnitVectors(V(0,1,0),d.clone().normalize()),c=a.clone().add(b).multiplyScalar(.5);
  for(const [e,mm] of [[0,m],[o,INK]]){if(e===0||o){const k=new T.Mesh(new T.CylinderGeometry(r2+e,r1+e,L,r1>.03?22:9,1,!!e),mm);k.position.copy(c);k.quaternion.copy(q);if(!e)sh(k);g.add(k)}}
  ball(g,a,r1,m,o);ball(g,b,r2,m,o)}
export function ik(a,b,l1,l2,pole){let d=b.clone().sub(a),L=Math.min(d.length(),(l1+l2)*.999);d.normalize();const e=a.clone().addScaledVector(d,L);
  const x=(l1*l1-l2*l2+L*L)/(2*L),h=Math.sqrt(Math.max(0,l1*l1-x*x));const p=pole.clone().addScaledVector(d,-pole.dot(d)).normalize();
  return [a.clone().addScaledVector(d,x).addScaledVector(p,h),e]}
function hand(g,w,dir,side,s,m,curl,sg,gor=1){ // mano natural: palma, 4 dedos de largo distinto con 3 falanges y pulgar. side = lado del meñique
  dir=dir.clone().normalize();side=side.clone().addScaledVector(dir,-side.dot(dir)).normalize();const n=dir.clone().cross(side).multiplyScalar(-sg),at=(a,b,c)=>w.clone().addScaledVector(dir,a*s).addScaledVector(side,b*s).addScaledVector(n,c*s);
  bone(g,w,at(.03,0,0),.027*s,.032*s,m,.004);
  const q=new T.Quaternion().setFromRotationMatrix(new T.Matrix4().makeBasis(side,dir,side.clone().cross(dir)));
  for(const [o,mm] of [[0,m],[.005,INK]]){const b=new T.Mesh(esf(24,18),mm);b.scale.set(.049*s+o,.053*s+o,.025*s+o);b.quaternion.copy(q);b.position.copy(at(.06,0,0));if(!o)sh(b);g.add(b)}
  const vv=curl==='v';if(vv)curl=.06;const dedo=(a,d,l,r,cs)=>{r*=gor;let th=0;for(let j=0;j<3;j++){th+=cs[j];const u=d.clone().multiplyScalar(Math.cos(th)).addScaledVector(n,Math.sin(th)),b=a.clone().addScaledVector(u,l*[.42,.32,.26][j]*s);bone(g,a,b,r*(1-j*.08)*s,r*(.92-j*.08)*s,m,.0035);a=b}};
  for(let i=0;i<4;i++){const x=i-1.5,sp=vv?[-.24,.2,.05,.1][i]:x*(.13-.09*curl);dedo(at(.094-Math.abs(x-.1)*.006,x*.0245,0),dir.clone().multiplyScalar(Math.cos(sp)).addScaledVector(side,Math.sin(sp)),[.082,.094,.087,.068][i],.0142,vv&&i>1?[1.45,1.65,1.1]:[curl*.75,curl*1.1,curl*.8])}
  if(vv)dedo(at(.04,-.034,.014),dir.clone().multiplyScalar(.62).addScaledVector(side,.62).addScaledVector(n,.5).normalize(),.08,.0165,[.1,.15,.1]);else dedo(at(.035,-.036,.006),dir.clone().multiplyScalar(.66).addScaledVector(side,-.75).normalize(),.085,.0165,[curl*.5+.08,curl*.45,curl*.4])}
/* p: hip,neck,head (V), hL,hR,fL,fR; poles eL,eR,kL,kR; toe dirs; s=escala */
export function figura(p){const g=new T.Group(),s=p.s||1,m=mat(p.color??0xf4f1ea,.5),R=.062*s,big=p.head??1;
  const up=p.neck.clone().sub(p.hip).normalize(),rt=(p.right||V(1,0,0)).clone().addScaledVector(up,-(p.right||V(1,0,0)).dot(up)).normalize(),fw=rt.clone().cross(up);
  const rp=p.ropa,mC=rp&&mat(rp.camisa,.8),mG=mC,mP=rp&&mat(rp.pantalon,.85),mZ=rp&&mat(rp.zapato,.45);if(rp){const c1=p.hip.clone().addScaledVector(up,.06*s);bone(g,p.hip.clone().addScaledVector(up,-.03*s),c1,.094*s,.096*s,mP);const cv=rp.larga?1.2:1;bone(g,c1,p.neck.clone().addScaledVector(up,-.03*s),.108*s*cv,.094*s*cv,mC);bone(g,c1.clone().addScaledVector(up,-.015*s),c1.clone().addScaledVector(up,.02*s),.112*s*cv,.112*s*cv,mC);if(rp.logo){ // estampado curvo en el pecho
    const L=p.neck.clone().sub(c1).length(),h=.27*s,o=.0035*s,yc=.60,r=k=>(.108+(.094-.108)*k)*s*cv+o,dy=h/2/L,gg=new T.CylinderGeometry(r(yc+dy),r(yc-dy),h,48,1,true,-1.12,2.24),me=new T.Mesh(gg,new T.MeshStandardMaterial({map:rp.logo,emissiveMap:rp.logo,emissive:0xffffff,emissiveIntensity:.42,transparent:true,roughness:.6,polygonOffset:true,polygonOffsetFactor:-2}));
    me.position.copy(c1).lerp(p.neck,yc);me.quaternion.setFromRotationMatrix(new T.Matrix4().makeBasis(rt,up,fw));g.add(me)}}else bone(g,p.hip,p.neck,.082*s,.086*s,m);const hr=.185*s*big;
  const head=p.head3||p.neck.clone().addScaledVector(up,.06*s+hr);bone(g,p.neck,head,.05*s,.05*s,m,0);ball(g,head,hr,m,.009);if(p.cara)cara(g,head,hr,p.mira||fw,p.cara);
  for(const [k,sg] of [['L',-1],['R',1]]){
    const sh0=p.neck.clone().addScaledVector(rt,sg*.085*s).addScaledVector(up,-.075*s);
    const [e,w]=ik(sh0,p['h'+k],.31*s,.30*s,p['e'+k]||fw.clone().multiplyScalar(-1).addScaledVector(up,-.6));
    bone(g,sh0,e,R*.92,R*.8,m);bone(g,e,w,R*.8,R*.66,m);if(rp&&rp.larga){bone(g,sh0,e,R*1.34,R*1.16,mG);bone(g,e,e.clone().lerp(w,.84),R*1.16,R*.96,mG);bone(g,e.clone().lerp(w,.78),e.clone().lerp(w,.88),R*1.04,R*1.04,mG)}else if(rp)bone(g,sh0,sh0.clone().lerp(e,.72),R*1.2,R*1.28,mG);
    const hd=(p['d'+k]||w.clone().sub(e)).clone().normalize(),du=hd.dot(up),pul=fw.clone().multiplyScalar(Math.max(0,-du)+.15).addScaledVector(up,Math.max(0,hd.dot(fw))+Math.abs(hd.dot(rt))).addScaledVector(rt,-sg*(Math.max(0,du)*1.3+.2));
    hand(g,w,hd,p['s'+k]||pul.multiplyScalar(-1),s*1.42,m,p['c'+k]??(du>.5?.14:.38),sg);
    const h0=p.hip.clone().addScaledVector(rt,sg*.05*s);
    const [kn,f]=ik(h0,p['f'+k],.40*s,.40*s,p['k'+k]||fw);
    bone(g,h0,kn,R*1.12,R*.95,m);bone(g,kn,f,R*.95,R*.8,m);if(rp){bone(g,h0,kn,R*1.3,R*1.2,mP);bone(g,kn,kn.clone().lerp(f,.8),R*1.2,R*1.25,mP)}
    const td=(p['t'+k]||fw).clone().normalize();bone(g,f,f.clone().addScaledVector(td,.13*s).add(V(0,-.015*s,0)),R*(rp?1.05:.8),R*(rp?1.12:.85),rp?mZ:m)}
  if(p.scarf!==undefined){const sm=mat(p.scarf,.8),c=p.neck.clone().addScaledVector(up,.03*s);
    const q=new T.Quaternion().setFromUnitVectors(V(0,0,1),up);
    for(const [r,mm,dy] of [[.045,sm,0],[.052,INK,0],[.04,sm,.045],[.047,INK,.045]]){const t=new T.Mesh(new T.TorusGeometry(.088*s,r*s,18,40),mm);t.position.copy(c).addScaledVector(up,dy*s);t.quaternion.copy(q);if(mm===sm)sh(t);g.add(t)}
    const w=(p.wind||V(.5,-.2,-.6)),tl=p.tail??.5;
    for(const z of [0,1]){const a=c.clone().addScaledVector(rt,(z?-.05:.03)*s).addScaledVector(fw,.06*s*(p.tf??-1)),pts=[];
      for(let i=0;i<=8;i++){const u=i/8;pts.push(a.clone().addScaledVector(w,u*tl*s*(z?.78:1)).add(V(0,-.16*u*u*s+Math.sin(u*6+z*1.4-(p.t||0)*7)*.05*s*(.3+u),Math.cos(u*5+z-(p.t||0)*5)*.05*s*u)))}
      const cv=new T.CatmullRomCurve3(pts);
      for(const [e,mm] of [[0,sm],[.007,INK]]){const N=40,wd=.052*s+e,th=.013*s+e,P=[],I=[];
        for(let i=0;i<=N;i++){const u=i/N,c0=cv.getPoint(u),tg=cv.getTangent(u),b=(p.flat||V(0,1,0)).clone().addScaledVector(tg,-(p.flat||V(0,1,0)).dot(tg)).normalize(),n=tg.clone().cross(b);
          const k=wd*(.62+.5*u);for(const [x,y] of [[-1,-1],[1,-1],[1,1],[-1,1]]){const v=c0.clone().addScaledVector(b,x*k).addScaledVector(n,y*th);if(e&&i===N)v.addScaledVector(tg,e);P.push(v.x,v.y,v.z)}
          if(i<N)for(let j=0;j<4;j++){const A=i*4+j,B=i*4+(j+1)%4;I.push(A,B,B+4,A,B+4,A+4)}}
        const E=N*4;I.push(0,2,1,0,3,2,E,E+1,E+2,E,E+2,E+3);let ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(P,3));ge.setIndex(I);if(!e)ge=ge.toNonIndexed();ge.computeVertexNormals();
        const M=mm===sm?Object.assign(sm.clone(),{side:T.DoubleSide}):INK;const o=new T.Mesh(ge,M);if(!e)sh(o);g.add(o)}}}
  return g}
// ---- ruido y texturas
function rnd(s){return()=>(s=(s*16807)%2147483647)/2147483647}
function noise(W,H,cells,seed){const r=rnd(seed),g=Float32Array.from({length:cells*cells},r),o=new Float32Array(W*H),f=t=>t*t*(3-2*t);
  for(let y=0;y<H;y++)for(let x=0;x<W;x++){const u=x/W*cells,v=y/H*cells,i=u|0,j=v|0,a=f(u-i),b=f(v-j),G=(i,j)=>g[(j%cells)*cells+i%cells];
    o[y*W+x]=(G(i,j)*(1-a)+G(i+1,j)*a)*(1-b)+(G(i,j+1)*(1-a)+G(i+1,j+1)*a)*b}return o}
function fbm(W,H,c,s,n=5){const o=new Float32Array(W*H);let a=.5;for(let k=0;k<n;k++){const q=noise(W,H,c<<k,s+k*17);for(let i=0;i<o.length;i++)o[i]+=q[i]*a;a*=.5}return o}
function canvasTex(W,H,fn){const c=document.createElement('canvas');c.width=W;c.height=H;const x=c.getContext('2d'),d=x.createImageData(W,H);for(let i=0;i<W*H;i++){const v=fn(i%W,(i/W)|0,i);d.data.set([v[0],v[1],v[2],255],i*4)}x.putImageData(d,0,0);return [c,x]}
export function piedra(tone,W=2048,juntas=true){const H=W,a=fbm(W,H,6,11,7),st=fbm(W,1,90,5,2),b=noise(W,H,512,77),r=rnd(9);
  const [c,x]=canvasTex(W,H,(px,py,i)=>{const s=(juntas?Math.max(0,st[px]-.36)*.9*a[i]:0),k=.62+a[i]*.62+(b[i]-.5)*.09-s;return tone.map(t=>Math.min(255,t*k))});
  if(juntas){const rows=6,h=H/rows;x.lineCap='round';for(let j=0;j<=rows;j++){const L=(w,col,y0,y1,x0,x1)=>{x.strokeStyle=col;x.lineWidth=w;x.beginPath();x.moveTo(x0,y0);x.lineTo(x1,y1);x.stroke()};
     const seg=(x0,y0,x1,y1)=>{L(26,'rgba(20,24,36,.22)',y0,y1,x0,x1);L(13,'#12151f',y0,y1,x0,x1);L(3,'rgba(210,215,235,.35)',y0+(y0===y1?9:0),y1+(y0===y1?9:0),x0+(y0===y1?0:9),x1+(y0===y1?0:9))};
     seg(0,j*h,W,j*h);if(j<rows)for(let i=0;i<3;i++){const X=(i+(j%2?.5:.08)+((j*7)%5)*.04)*W/3;seg(X,j*h,X,j*h+h)}}}
  const t=new T.CanvasTexture(c);t.wrapS=t.wrapT=T.RepeatWrapping;t.colorSpace=T.SRGBColorSpace;t.anisotropy=16;return t}
export function cielo(top,mid,low,cl,shade,cover=.5,sun){const W=2048,H=1024,a=fbm(W,H,7,31,6),d=fbm(W,H,14,8,5),mix=(p,q,t)=>p.map((v,i)=>v+(q[i]-v)*t);
  const [c]=canvasTex(W,H,(x,y,i)=>{const e=1-y/(H*.5);let col=e>.35?mix(mid,top,Math.min(1,(e-.35)/.5)):mix(low,mid,Math.max(0,e)/.35);
    if(sun){const dx=Math.min(Math.abs(x/W-sun[0]),1-Math.abs(x/W-sun[0]))*2,dy=(y/H-sun[1]),q=Math.exp(-(dx*dx+dy*dy)*38);col=mix(col,[255,246,214],Math.min(1,q*1.15))}
    const n=a[i]*.65+d[i]*.35,k=Math.max(0,Math.min(1,(n-cover)*7)),l=Math.max(0,Math.min(1,(n-cover)*3.2));return mix(col,mix(shade,cl,l),k*.92)});
  const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;return new T.Mesh(new T.SphereGeometry(400,60,40),new T.MeshBasicMaterial({map:t,side:T.BackSide,fog:false,toneMapped:false}))}
export function escalera(a,b,n,{w=.42,skip=()=>false,color=0xa9713d}={}){const g=new T.Group(),m=mat(color,.8),m2=mat(0xc08a50,.8),sd=V(1,0,0).multiplyScalar(w/2);
  for(const s of [-1,1])bone(g,a.clone().addScaledVector(sd,s),b.clone().addScaledVector(sd,s),.032,.032,m,.007);
  for(let i=0;i<n;i++)if(!skip(i)){const c=a.clone().lerp(b,(i+.6)/n);bone(g,c.clone().addScaledVector(sd,-1.1),c.clone().addScaledVector(sd,1.1),.024,.024,m2,.006)}return g}

// ---- cara: ojos, cejas y boca dibujados sobre la esfera. mira = hacia donde apunta la cara
const pl=c=>new T.MeshBasicMaterial({color:c,side:T.DoubleSide});
const NEG=pl(0x14161f),BLA=pl(0xffffff),ROJ=pl(0x6d1420),LEN=pl(0xe0606a),AGU=pl(0x7cc4f5),AGB=pl(0xa8defc);
export function cara(g,c,r,mira,k){k={ojo:1,ceja:0,tri:0,abre:0,ancho:1,son:.5,mx:0,my:0,...k};
  const f=mira.clone().normalize(),x=V(0,1,0).cross(f).normalize(),y=f.clone().cross(x);
  const P=(u,v,e)=>k.plano?V(c.x+u*1.2*r,c.y+v*1.2*r,c.z+(e-1)*r*.6):(u*=1.2,v*=1.2,f.clone().addScaledVector(x,Math.tan(u)).addScaledVector(y,Math.tan(v)).normalize().multiplyScalar(r*e).add(c));
  const disco=(fn,cu,cv,e,m,A=6,N=44)=>{const q=[],I=[];for(let j=0;j<=A;j++)for(let i=0;i<N;i++){const [u,v]=fn(i/N*Math.PI*2),s=j/A;const p=P(cu+(u-cu)*s,cv+(v-cv)*s,e);q.push(p.x,p.y,p.z)}
    for(let j=0;j<A;j++)for(let i=0;i<N;i++){const a=j*N+i,b=j*N+(i+1)%N;I.push(a,b,b+N,a,b+N,a+N)}
    const ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(q,3));ge.setIndex(I);g.add(new T.Mesh(ge,m))};
  const el=(cu,cv,a,b)=>t=>[cu+Math.cos(t)*a,cv+Math.sin(t)*b];
  const linea=(pts,w,m,e)=>{const cv=new T.CatmullRomCurve3(pts.map(([u,v])=>P(u,v,e)));g.add(new T.Mesh(new T.TubeGeometry(cv,24,w*r,10),m));for(const q of [0,1]){const b=new T.Mesh(new T.SphereGeometry(w*r,12,10),m);b.position.copy(cv.getPoint(q));g.add(b)}};
  for(const s of [-1,1]){const cu=s*.33+k.mx*.09,cv=.12+k.my*.08,h=.185*k.ojo;if(k.parp!==undefined){const W=.15,H=.2*k.ojo,y0=cv+H*k.parp,cf=t=>[cu+Math.cos(t)*W,Math.min(y0,cv+Math.sin(t)*H)],x0=W*Math.sqrt(Math.max(0,1-k.parp*k.parp));disco(cf,cu,cv-H*.35,1.012,NEG);disco(el(cu+k.mx*.03+.045,y0-H*.34,.032,.04),cu+.045+k.mx*.03,y0-H*.34,1.02,BLA,3,20);linea([[cu-x0-.035,y0+.004],[cu,y0+.012],[cu+x0+.035,y0+.004]],.034,NEG,1.0);linea(k.cejas[s<0?0:1],.04,NEG,1.0);continue}
    if(k.ojo>.16){if(k.blanco){disco(el(cu,cv,.19,.235*Math.min(1,k.ojo+.1)),cu,cv,1.0,NEG);disco(el(cu,cv,.165,.21*Math.min(1,k.ojo+.1)),cu,cv,1.006,BLA)}disco(el(cu,cv,.105,h),cu,cv,1.012,NEG);disco(el(cu+.035,cv+h*.42,.034,.045*Math.min(1,k.ojo)),cu+.035,cv+h*.42,1.02,BLA,3,20);disco(el(cu-.035,cv-h*.4,.016,.02),cu-.035,cv-h*.4,1.02,BLA,2,14)}
    else linea([[cu-.11,cv+.01],[cu,cv-.035],[cu+.11,cv+.01]],.028,NEG,1.0);
    const b=.43+k.ceja*.09;linea([[s*.21+k.mx*.05,b+k.tri*.09],[s*.34+k.mx*.05,b+.05],[s*.47+k.mx*.05,b-k.tri*.10]],.03,NEG,1.0)}
  if(k.llora!==undefined)for(const s of [-1,1]){const cu=s*.36+k.mx*.09;linea([[cu,-.05],[cu+s*.03,-.3],[cu+s*.01,-.52]],.042,AGU,1.0);for(let j=0;j<2;j++){const u=((k.llora*.85+j*.5+(s>0?.25:0))%1),q=P(cu+s*.03*Math.sin(u*3),-.05-.75*u*u,1.035);const M=new T.Mesh(esf(18,14),AGB);M.scale.set(r*.062,r*.085,r*.062);M.position.copy(q);g.add(M);const I=new T.Mesh(esf(18,14),INK);I.scale.set(r*.085,r*.11,r*.085);I.position.copy(q);g.add(I)}}
  if(k.labio){linea(k.labio,.032,NEG,1.0);return}
  const w=.20*k.ancho*(k.boca||1),cm=-.33,cu=k.mx*.05,cur=k.son*.10;
  if(k.abre<.06)linea([-1,-.6,0,.6,1].map(t=>[cu+t*w,cm+(t*t-.5)*cur*1.3]),.026,NEG,1.0);
  else{const h=.23*k.abre,forma=q=>t=>{const X=Math.cos(t),Z=Math.sin(t);return [cu+X*(w*q),cm+(X*X-.5)*cur+(Z>0?Z*h*.42:Z*h)*q-(q<1?0:0)]};
    disco(t=>{const [a,b]=forma(1)(t);return [a+Math.cos(t)*.024,b+Math.sin(t)*.024]},cu,cm-cur*.4,1.008,NEG);disco(forma(1),cu,cm-cur*.4,1.014,ROJ);
    if(k.abre>.25)disco(el(cu,cm-h*.62-cur*.45,w*.55,h*.27),cu,cm-h*.62-cur*.45,1.02,LEN,4,28);
    if(k.abre>.3)disco(t=>[cu+Math.cos(t)*w*.68,cm+h*.27-cur*.42+Math.sin(t)*h*.10+Math.cos(t)**2*cur*.5],cu,cm+h*.27-cur*.4,1.022,BLA,3,28)}}
// boca al hablar, imitando silabas (en el video final la mueve la voz)
export function habla(t,on){if(!on)return 0;const a=Math.abs(Math.sin(t*13.5))*.62+Math.abs(Math.sin(t*8.3+1))*.38;return Math.max(0,a*(.72+.28*Math.sin(t*3.1))-.06)}

// gorrita con visera, boton y letra; mira a +z del grupo de la cara
function gorra(fg,hr,k){const c=new T.Group(),R=hr*1.05,E=.98,m=mat(k.col,.75),v=mat(k.ala,.7),es=1.42;m.side=T.DoubleSide;v.side=T.DoubleSide;
  const cr=(r,mm,e)=>{const o=new T.Mesh(new T.SphereGeometry(r,64,32,0,Math.PI*2,0,e),mm);o.scale.y=es;c.add(o);return o};sh(cr(R,m,E+.17));cr(R+.013,INK,E+.19);
  const re=R*Math.sin(E),y0=R*Math.cos(E)*es,A=1.12,pt=(a,u,dy=0)=>{const L=.27*Math.pow(Math.max(0,Math.cos(a/A*Math.PI/2)),.55),r=re-.012+L*u;return V(Math.sin(a)*r*1.02,y0-.05*a*a-L*u*.44-.03*u*u+dy,Math.cos(a)*r)};
  const q=[],I=[],N=48,M=10;for(let j=0;j<=M;j++)for(let i=0;i<=N;i++){const w=pt((i/N*2-1)*A,j/M,.012);q.push(w.x,w.y,w.z)}for(let j=0;j<M;j++)for(let i=0;i<N;i++){const a=j*(N+1)+i;I.push(a,a+N+1,a+N+2,a,a+N+2,a+1)}
  const ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(q,3));ge.setIndex(I);ge.computeVertexNormals();c.add(sh(new T.Mesh(ge,v)));
  const bo=u=>new T.CatmullRomCurve3([...Array(41)].map((_,i)=>pt((i/20-1)*A,u,.004)));c.add(sh(new T.Mesh(new T.TubeGeometry(bo(1),120,.017,14),v)),new T.Mesh(new T.TubeGeometry(bo(1),120,.026,14),INK));c.add(new T.Mesh(new T.TubeGeometry(bo(0),120,.009,10),INK2));
  ball(c,V(0,R*es+.012,0),.034,mat(0xffc62e,.4),.008);
  if(k.letra){const o=new T.Mesh(new T.SphereGeometry(R+.005,32,24,Math.PI/2-.37,.74,.50,.44),new T.MeshStandardMaterial({map:k.letra,emissiveMap:k.letra,emissive:0xffffff,emissiveIntensity:.45,transparent:true,roughness:.6,polygonOffset:true,polygonOffsetFactor:-2}));o.scale.y=es;c.add(o)}
  c.rotation.set(-.24,k.giro||0,0,"YXZ");c.position.y=-.045;fg.add(c)}
const INK2=new T.MeshBasicMaterial({color:0x10131c});
// curita (venda adhesiva) pegada a la mejilla: el sello de Bravely. k: az, el (radianes desde el centro de la cara), roll, w, h
let CU;function curita(fg,hr,k={}){if(!CU){const c=document.createElement('canvas');c.width=1024;c.height=384;const x=c.getContext('2d'),rr=(a,b,w,h,r)=>{x.beginPath();x.roundRect(a,b,w,h,r);x.fill()};
  x.fillStyle='#10131c';rr(4,4,1016,376,186);x.fillStyle='#f0b27a';rr(36,36,952,312,156);x.fillStyle='#ffe3bd';rr(338,52,348,280,38);x.fillStyle='#c98550';for(const s of [0,1])for(let i=0;i<3;i++)for(let j=0;j<2;j++){x.beginPath();x.arc((s?762:122)+i*70,142+j*100,17,0,7);x.fill()}
  x.strokeStyle='#d8955c';x.lineWidth=10;for(const u of [338,686]){x.beginPath();x.moveTo(u,54);x.lineTo(u,330);x.stroke()}
  CU=new T.CanvasTexture(c);CU.colorSpace=T.SRGBColorSpace;CU.anisotropy=16}
 const w=k.w||.62,h=k.h||w*.4,o=new T.Mesh(new T.SphereGeometry(hr*1.022,40,16,Math.PI/2-w/2,w,Math.PI/2-h/2,h),new T.MeshStandardMaterial({map:CU,emissiveMap:CU,emissive:0xffffff,emissiveIntensity:.25,transparent:true,roughness:.7,polygonOffset:true,polygonOffsetFactor:-4}));
 o.quaternion.setFromEuler(new T.Euler(k.el??.42,k.az??.62,k.roll??-.5,'YXZ'));fg.add(o)}
// ---- muñeco rellenito con polera de capucha (Bravely). p: hL,hR manos; dL,dR; sL,sR; cL,cR; cara; mira; logo; col; ver
export function rellenito(p){const g=new T.Group(),piel=mat(0xf6f3ec,.5),C=mat(p.col??0xd8202c,.8),D=mat(p.osc??0xa5141f,.85),G=mat(p.ver??0x23a55a,.7),O=mat(0xffc62e,.4),ink=.011;
  const prof=[[.30,.42],[.335,.50],[.35,.62],[.345,.76],[.325,.90],[.29,1.02],[.235,1.12],[.15,1.19]],cu=new T.CatmullRomCurve3(prof.map(([r,y])=>V(r,y,0))),P=(o,a=0,b=1,n=60)=>[...Array(n+1)].map((_,i)=>{const q=cu.getPoint(a+(b-a)*i/n);return new T.Vector2(q.x+o,q.y)});
  g.add(sh(new T.Mesh(new T.LatheGeometry(P(0),72),C)),new T.Mesh(new T.LatheGeometry(P(ink),72),INK));
  if(p.piernas){ // con piernas: elastico plano abajo y cadera del pantalon
    for(const [o,mm] of [[0,D],[ink,INK]]){const z=new T.Mesh(new T.CylinderGeometry(.305+o,.285+o,.075+o*2,72),mm);z.position.y=.405;if(!o)sh(z);g.add(z)}
    const c=new T.Mesh(esf(40,24),mat(p.piernas.pan??0x2b3040,.85));c.scale.set(.27,.10,.21);c.position.y=.36;g.add(c)}
  else bone(g,V(0,.40,0),V(0,.42,0),.31,.32,D,ink);
  if(p.piernas){const k=p.piernas,M=mat(k.pan??0x2b3040,.85),Z=mat(k.zap??0xf4f1ea,.5),X=mat(k.sue??0xd8202c,.6);for(const s of [-1,1]){const x=s*(k.sep??.155),f=(k.pie?.[s<0?0:1]||V(x*1.1,0,0)).clone().add(V(0,-(k.lar||0),0)),t=V(x,.42,0),b=f.clone().add(V(0,.09,-.01));bone(g,t,b,.135,k.lar?.10:.112,M,ink);bone(g,t.clone().lerp(b,k.lar?.93:.88),b,k.lar?.112:.122,k.lar?.112:.122,M,ink); // piernas y zapatillas; suelo en y=-.08
     const q=(k.gira??.35)*s;for(const [o,mm] of [[0,Z],[ink,INK]]){const z=new T.Mesh(esf(36,24),mm);z.scale.set(.115+o,.088+o,.185+o);z.rotation.y=q;z.position.copy(f).add(V(Math.sin(q)*.075,.005,Math.cos(q)*.075));if(!o)sh(z);g.add(z)}
     for(const [o,mm] of [[0,X],[ink,INK]]){const z=new T.Mesh(new T.CylinderGeometry(1,1,.04+o*2,40),mm);z.scale.set(.122+o,1,.192+o);z.rotation.y=q;z.position.copy(f).add(V(Math.sin(q)*.075,-.055,Math.cos(q)*.075));g.add(z)}}}
  if(p.logo){const q=P(.004,p.lg?p.lg[0]:.27,p.lg?p.lg[1]:.775,40),m=new T.Mesh(new T.LatheGeometry(q,48,-(p.lw||1),2*(p.lw||1)),new T.MeshStandardMaterial({map:p.logo,emissiveMap:p.logo,emissive:0xffffff,emissiveIntensity:.42,transparent:true,roughness:.6,polygonOffset:true,polygonOffsetFactor:-2}));g.add(m)}
  { // bolsillo canguro
    const T0=P(0,0,1,400),rad=y=>{let b=T0[0];for(const q of T0)if(Math.abs(q.y-y)<Math.abs(b.y-y))b=q;return b.x},bu=(f,y)=>p.bols?.115*Math.exp(-Math.pow((Math.abs(f)-.60)/.26,2)-Math.pow((y-.585)/.085,2)):0,sf=(f,y,o0,o=o0+bu(f,y))=>V(Math.sin(f)*(rad(y)+o),y,Math.cos(f)*(rad(y)+o)),y0=.44,y1=.685,an=v=>.86-(v<.42?0:(v-.42)/.58*.40),N=40,M=20,q=[],I=[];
    for(let j=0;j<=M;j++)for(let i=0;i<=N;i++){const v=j/M,u=i/N*2-1,c=sf(u*an(v),y0+(y1-y0)*v,.024);q.push(c.x,c.y,c.z)}
    for(let j=0;j<M;j++)for(let i=0;i<N;i++){const a=j*(N+1)+i;I.push(a,a+1,a+N+2,a,a+N+2,a+N+1)}
    const ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(q,3));ge.setIndex(I);ge.computeVertexNormals();g.add(sh(new T.Mesh(ge,C)));
    const tubo=(pts,r,m)=>g.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(pts,false,'catmullrom',.1),90,r,12),m)),L=(a,b,n=14)=>[...Array(n+1)].map((_,i)=>{const t=i/n,v=a[1]+(b[1]-a[1])*t;return sf(a[0]+(b[0]-a[0])*t,y0+(y1-y0)*v,.022)});
    tubo(L([-.46,1],[.46,1]),.0125,INK2);for(const k of [-1,1]){tubo(L([k*.46,1],[k*.86,.42]),.021,D);tubo(L([k*.46,1],[k*.86,.42]).map(c=>c.multiply(V(1.012,1,1.0))),.0125,INK2);tubo(L([k*.86,.42],[k*.86,0]),.0125,INK2)}tubo(L([-.86,0],[.86,0],30),.0125,INK2)}
  if(p.mochila){const k=p.mochila,A=mat(k.col??0x23a55a,.75),B=mat(k.osc??0x15803f,.8),Y=mat(k.cie??0xffc62e,.45); // mochila a la espalda (-z), bolsillo, cierre, asa y tiras
    const caja=(c,h,mm,n=.34)=>{for(const [o,m] of [[0,mm],[ink,INK]]){const ge=new T.SphereGeometry(1,64,48),P0=ge.attributes.position,f=v=>Math.sign(v)*Math.pow(Math.abs(v),n);for(let i=0;i<P0.count;i++){const x=f(P0.getX(i)),y=f(P0.getY(i)),z=f(P0.getZ(i)),t=1+(y>0?-.10*y:0);P0.setXYZ(i,x*(h[0]+o)*t,y*(h[1]+o),z*(h[2]+o)*t)}ge.computeVertexNormals();const q=new T.Mesh(ge,m);q.position.copy(c);if(!o)sh(q);g.add(q)}};
    const [X,H,Z]=k.t||[.36,.36,.20],c0=V(0,.80,-.27-Z);caja(c0,[X,H,Z],A);caja(V(0,.66,c0.z-Z-.03),[X*.74,H*.42,.07],B);
    for(const s of [-1,1])caja(V(s*(X+.012),.62,c0.z+.01),[.045,.13,Z*.62],B,.45); // bolsillos de los lados
    const arco=(z,y0,r,m,am=1)=>{const q=[];for(let i=0;i<=40;i++){const t=Math.PI*i/40,f=v=>Math.sign(v)*Math.pow(Math.abs(v),.42);q.push(V(f(Math.cos(t))*(X*.955+.008)*am,y0+f(Math.sin(t))*(H-(y0-.80)+.004),z))}g.add(new T.Mesh(new T.TubeGeometry(new T.CatmullRomCurve3(q),160,r,10),m))};arco(c0.z-.03,.76,.017,INK2);arco(c0.z-.03,.765,.0135,Y,1.03);
    const as=new T.CatmullRomCurve3([V(-.08,.80+H-.02,c0.z),V(-.07,.80+H+.075,c0.z),V(.07,.80+H+.075,c0.z),V(.08,.80+H-.02,c0.z)]);g.add(new T.Mesh(new T.TubeGeometry(as,40,.02,12),B),new T.Mesh(new T.TubeGeometry(as,40,.02+ink*.8,12),INK));
    const T1=P(0,0,1,400),rd=y=>{let b=T1[0];for(const q of T1)if(Math.abs(q.y-y)<Math.abs(b.y-y))b=q;return b.x};
    for(const s of [-1,1]){const cv=new T.CatmullRomCurve3([[2.4,1.06],[1.3,1.14],[.86,1.10],[.86,1.00],[.98,.90],[1.18,.79],[1.6,.68],[2.4,.62]].map(([f,y])=>V(s*Math.sin(f)*(rd(y)+.016),y,Math.cos(f)*(rd(y)+.016)))),n=70,w=.036; // tira plana pegada al pecho
      for(const [o,m] of [[0,A],[ink*.8,INK]]){const q=[],I=[];for(let i=0;i<=n;i++){const c=cv.getPoint(i/n),t=cv.getTangent(i/n),nn=V(c.x,0,c.z).normalize(),bi=t.clone().cross(nn).normalize();for(let j=0;j<16;j++){const a=j/16*Math.PI*2,u=c.clone().addScaledVector(bi,Math.cos(a)*(w+o*.8)).addScaledVector(nn,Math.sin(a)*(.017+(o?.004-.006:0)));q.push(u.x,u.y,u.z)}}
        for(let i=0;i<n;i++)for(let j=0;j<16;j++){const a=i*16+j,b=i*16+(j+1)%16;I.push(a,b,a+16,b,b+16,a+16)}const ge=new T.BufferGeometry();ge.setAttribute('position',new T.Float32BufferAttribute(q,3));ge.setIndex(I);ge.computeVertexNormals();const mm=o?new T.MeshBasicMaterial({color:0x10131c,side:T.DoubleSide}):m;if(!o)mm.side=T.DoubleSide;const z=new T.Mesh(ge,mm);if(!o)sh(z);g.add(z)}
      const h=cv.getPoint(.50),nn=V(h.x,0,h.z).normalize();ball(g,h.clone().addScaledVector(nn,.014),.02,Y,.007)}}
  // capucha: bulto detras, borde grueso y forro verde
  const hb=(r,m,z,sy)=>{const b=new T.Mesh(esf(40,28),m);b.scale.set(r*1.12,r*sy,r*.8);b.position.set(0,1.27,z);g.add(b)};hb(.29,C,-.15,.72);hb(.29+ink,INK,-.15,.72);
  for(const [R1,r,m,y,z] of [[.215,.082,C,1.225,.02],[.215,.082+ink,INK,1.225,.02],[.185,.062,G,1.268,.02]]){const t=new T.Mesh(new T.TorusGeometry(R1,r,20,64),m);t.rotation.x=Math.PI/2+.16;t.position.set(0,y,z);if(m!==INK)sh(t);g.add(t)}
  for(const k of [-1,1]){const pts=[V(k*.085,1.2,.29),V(k*.097,1.155,.313),V(k*.105,1.11,.318),V(k*.105,1.07,.318)],c=new T.CatmullRomCurve3(pts);for(const [r,m] of [[.0155,G],[.0235,INK]])g.add(new T.Mesh(new T.TubeGeometry(c,24,r,12),m));bone(g,pts[3],pts[3].clone().add(V(0,-.045,.004)),.021,.021,O,.007);ball(g,pts[0],.024,O,.006)}
  const hd=p.hd||V(0,1.60,0),hr=.375;ball(g,hd,hr,piel,.013);if(p.cara){const fg=new T.Group();cara(fg,V(0,0,0),hr,V(0,0,1),p.cara);const mi=(p.mira||V(0,0,1)).clone().normalize();fg.quaternion.setFromUnitVectors(V(0,0,1),mi).multiply(new T.Quaternion().setFromAxisAngle(V(0,0,1),p.ladeo||0));if(p.gorra)gorra(fg,hr,p.gorra);if(p.curita)curita(fg,hr,p.curita);fg.position.copy(hd);g.add(fg)}
  for(const [k,sg] of [['L',-1],['R',1]]){const a=V(sg*.225,1.03,.02),[e,w]=ik(a,p['h'+k],.27,.27,p['e'+k]||V(sg*.7,-1,0)),q=e.clone().lerp(w,.80);bone(g,a,e,.118,.108,C,ink);bone(g,e,q,.108,.092,C,ink);bone(g,q,e.clone().lerp(w,.92),.099,.097,D,ink);
    if(p.bols){const n=V(-sg*.80,-.42,.12).normalize();bone(g,w.clone().addScaledVector(n,-.01),w.clone().addScaledVector(n,.10),.066,.05,piel,ink);continue}
    hand(g,w,(p['d'+k]||V(sg*.12,1,.02)).clone().normalize(),p['s'+k]||V(sg,0,-.05),1.95,piel,p['c'+k]??'v',sg,1.38)}
  return g}
