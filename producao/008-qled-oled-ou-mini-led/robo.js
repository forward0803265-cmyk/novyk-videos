import * as T from 'three';
import {RoundedBoxGeometry as RB} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
const W=window.RW,H=window.RH,D=window.DUR;
const gl=document.createElement('canvas');gl.width=W;gl.height=H;
const R=new T.WebGLRenderer({canvas:gl,antialias:true,alpha:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.2;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;
const S=new T.Scene();S.fog=new T.Fog('#0b1533',27,60);
const pm=new T.PMREMGenerator(R);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.42;
const cam=new T.PerspectiveCamera(32,W/H,.1,100);
const key=new T.DirectionalLight('#fff1dc',2.6);key.position.set(-5,11,8);key.castShadow=true;key.shadow.mapSize.set(2048,2048);Object.assign(key.shadow.camera,{left:-8,right:8,top:8,bottom:-8,near:1,far:30});key.shadow.radius=4;key.shadow.bias=-.0004;key.shadow.normalBias=.03;S.add(key,key.target);
const rim=new T.DirectionalLight('#5b8dff',1.3);rim.position.set(7,5,-7);S.add(rim);
const M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.62,...o});
const add=(g,m,x,y,z,p=S)=>{const k=new T.Mesh(g,m);k.position.set(x,y,z);k.castShadow=k.receiveShadow=true;p.add(k);return k};
const box=(w,h,d,c,x,y,z,p=S,r=.04,o)=>add(new RB(w,h,d,4,Math.min(r,w/2.01,h/2.01,d/2.01)),c.isMaterial?c:M(c,o),x,y,z,p);
const cyl=(a,b,h,c,x,y,z,p=S,o)=>add(new T.CylinderGeometry(a,b,h,40),c.isMaterial?c:M(c,o),x,y,z,p);
const sph=(r,c,x,y,z,p=S,o)=>add(new T.SphereGeometry(r,40,28),c.isMaterial?c:M(c,o),x,y,z,p);
const G=(x=0,y=0,z=0,p=S)=>{const g=new T.Group();g.position.set(x,y,z);p.add(g);return g};
// ---------- chão e casa
// ---------- robo oficial em 3D
const rob=G();const wh=new T.MeshPhysicalMaterial({color:'#eef3ff',roughness:.28,clearcoat:.7,clearcoatRoughness:.2}),bl=new T.MeshPhysicalMaterial({color:'#2f6bf0',roughness:.3,clearcoat:.6}),dk=new T.MeshPhysicalMaterial({color:'#08123a',roughness:.12,clearcoat:1}),cy=new T.MeshStandardMaterial({color:'#8fe0ff',emissive:'#6fd4ff',emissiveIntensity:1.5});
const body=sph(.4,wh,0,.42,0,rob);body.scale.set(1,.98,.82);box(.42,.3,.1,dk,0,.45,.3,rob,.05).rotation.x=-.06;const cb=[0,1,2,3].map(i=>{const h=.05+i*.035;return box(.042,h,.02,cy,-.105+i*.07,.36+h/2,.358,rob,.008)});
cyl(.12,.14,.14,M('#6f8cd0'),0,.84,0,rob);
const head=G(0,.9,0,rob);box(1.4,1,.95,wh,0,.5,0,head,.44);box(1.12,.72,.2,dk,0,.5,.42,head,.1).geometry=new RB(1.12,.72,.2,8,.099);
{const s=new T.Shape(),w=1.12,h=.72,r=.32;s.moveTo(-w/2+r,-h/2);s.lineTo(w/2-r,-h/2);s.absarc(w/2-r,-h/2+r,r,-Math.PI/2,0);s.lineTo(w/2,h/2-r);s.absarc(w/2-r,h/2-r,r,0,Math.PI/2);s.lineTo(-w/2+r,h/2);s.absarc(-w/2+r,h/2-r,r,Math.PI/2,Math.PI);s.lineTo(-w/2,-h/2+r);s.absarc(-w/2+r,-h/2+r,r,Math.PI,1.5*Math.PI);head.remove(head.children[1]);const v=add(new T.ExtrudeGeometry(s,{depth:.06,bevelSize:.02,bevelThickness:.03,bevelSegments:4,curveSegments:24}),dk,0,.5,.42,head)}
for(const s of[-1,1])box(.16,.36,.34,bl,s*.74,.5,0,head,.08);
const eyes=[-1,1].map(s=>{const e=add(new T.CapsuleGeometry(.07,.11,8,20),cy,s*.21,.54,.525,head);e.scale.z=.35;e.castShadow=false;return e});
const ckM=new T.MeshStandardMaterial({color:'#ff8fa8',emissive:'#ff8fa8',emissiveIntensity:.35});for(const s of[-1,1]){const k=sph(.055,ckM,s*.385,.37,.508,head);k.scale.set(1.2,.6,.2)}
const mouth=add(new T.TorusGeometry(.085,.018,10,24,Math.PI*.8),cy,0,.41,.525,head);mouth.rotation.z=Math.PI+Math.PI*.1;const mo=sph(.055,cy,0,.35,.515,head);mo.scale.set(1,.1,.3);
const ant=G(0,1,0,head);cyl(.02,.02,.24,M('#9db4ea'),0,.1,0,ant);sph(.075,bl,0,.26,0,ant);
const arms=[-1,1].map(s=>{const g=G(s*.46,.62,0,rob);add(new T.CapsuleGeometry(.09,.22,8,20),wh,0,-.17,0,g);sph(.1,bl,0,-.37,.0,g);return g});
S.fog=null;cam.fov=30;R.toneMappingExposure=1.05;key.position.set(-3.5,4.5,6);key.intensity=2.3;key.shadow.radius=6;rim.color.set('#3f7dff');rim.intensity=3.2;rim.position.set(4,3,-3);
// estudio
const BK=G();
const pared=add(new T.PlaneGeometry(16,9),M('#1b2a55',{roughness:.95}),0,2,-3.6,BK);
const glow=(x,y,w,h,c,i)=>{const p=new T.RectAreaLight(c,i,w,h);return p};
for(const [x,y] of[[-2.55,1.75],[2.55,1.75],[-2.55,.55],[2.55,.55]]){box(2.7,.07,.75,'#59402c',x,y,-3.15,BK,.02);const led=box(2.6,.02,.02,new T.MeshBasicMaterial({color:x<0?'#4f8dff':'#8a5bff',toneMapped:false}),x,y-.045,-2.78,BK,.005);const l=new T.PointLight(x<0?'#3d7dff':'#7f55ff',5,3.2,1.8);l.position.set(x,y-.25,-2.75);BK.add(l)}
const cor=['#e9edf7','#2f6bf0','#f2a33a','#22b58b','#e9edf7','#7f55ff'];
for(let k=0;k<6;k++)box(.2,.44+.05*(k%3),.42,cor[k],-3.35+k*.23,1.785+(.44+.05*(k%3))/2,-3.1,BK,.02);
{const f=G(-1.75,1.79,-3.05,BK);box(.32,.62,.05,'#0a1230',0,.31,0,f,.05);box(.28,.57,.012,new T.MeshBasicMaterial({color:'#5d8bff'}),0,.31,.026,f,.04);f.rotation.y=.2;const g=G(1.8,1.79,-3.05,BK);box(.36,.66,.05,'#0a1230',0,.33,0,g,.05);box(.32,.6,.012,new T.MeshBasicMaterial({color:'#37c7b0'}),0,.33,.026,g,.04);g.rotation.y=-.25}
{const p=G(3.05,1.785,-3.05,BK);cyl(.17,.13,.3,'#f0ede6',0,.15,0,p);for(let k=0;k<11;k++){const l=add(new T.SphereGeometry(.09,16,12),M('#2f9e57'),Math.cos(k*2.4)*.13,.4+k*.03,Math.sin(k*2.4)*.13,p);l.scale.set(.6,1.7,.3);l.rotation.set(Math.sin(k)*.5,k*2.4,Math.cos(k)*.6)}}
{const r=G(-3.1,.585,-3.05,BK);box(.95,.13,.5,'#e9edf7',.2,.065,0,r,.04);for(const x of[-.15,.55])cyl(.018,.018,.5,'#cfd6ea',x,.36,-.16,r)}
const desk=box(8,.12,2.2,M('#6b4a30',{roughness:.5}),0,-.02,1.05,S,.04);
// microfone
const mic=G(.62,.04,1.0);const oc=document.createElement('canvas');oc.width=W;oc.height=H;{const m=mic;const pr=M('#14161f',{roughness:.45,metalness:.3});cyl(.2,.22,.04,pr,0,.02,0,m);cyl(.022,.022,.5,pr,0,.27,0,m);const c=G(-.02,.6,0,m);c.rotation.z=.55;c.rotation.x=.25;add(new T.CapsuleGeometry(.095,.17,10,28),M('#23252f',{roughness:.75}),0,.05,0,c);cyl(.1,.1,.03,M('#2f6bf0',{roughness:.3}),0,-.05,0,c)}
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x));const st=[];let acc=0;D.dur.forEach((d,i)=>{st.push(acc);acc+=d+.5+(i==D.dur.length-1?2.6:.35)});window.TOTAL=acc;window.STARTS=st;
let sm=0;rob.position.set(-.05,-.02,.1);
window.robo=(t,m)=>{let i=st.findIndex((s,k)=>t<(st[k+1]??1e9));const sp=t-st[i]-.5,e=D.env[i],q=Math.floor(sp*30);const amp=sp<0?0:((e[q]||0)*.6+(e[q-1]||0)*.2+(e[q+1]||0)*.2)*8;const f=sp>=0&&q<e.length;
const g=f?1:.35;head.rotation.y=(Math.sin(t*.9)*.16+Math.sin(t*2.3+1)*.06)*g;head.rotation.z=Math.sin(t*1.35+.6)*.07*g;head.rotation.x=Math.sin(t*1.9)*.05*g+.02;rob.rotation.y=Math.sin(t*.6)*.09;rob.position.y=-.02+Math.sin(t*2)*.008;
const a=f?1:0,b=(Math.sin(t*2.6)+Math.sin(t*1.7+2))*.5;arms[0].rotation.set(-.55*a-.35*a*b,0,-.35-.25*a);arms[1].rotation.set(-.5*a+.38*a*b,0,.35+.25*a);
const bk=((t+.8)%3.4)<.12?.12:1;eyes.forEach(o=>o.scale.y=bk);mouth.visible=amp<.22;mo.visible=!mouth.visible;mo.scale.set(1+.25*cl(1-amp),.3+cl(amp,0,1.1)*.95,.3);ant.rotation.z=Math.sin(t*3)*.1;cb.forEach((c,j)=>c.scale.y=.75+.25*Math.sin(t*4+j));
if(m=='v'){cam.fov=45;cam.position.set(.3,1.7,5.6);cam.lookAt(.04,1.5,0)}else if(m=='g'){cam.fov=26;cam.position.set(.35,1.45,5.6);cam.lookAt(.02,1.0,0)}else{cam.fov=27.5;cam.position.set(.2,1.35,4.7);cam.lookAt(.02,1.08,.1)}cam.updateProjectionMatrix();
if(!window.BG||window.BGm!=m){BK.visible=true;rob.visible=false;mic.visible=desk.visible=false;R.render(S,cam);const o=document.createElement('canvas');o.width=W;o.height=H;const c=o.getContext('2d');c.fillStyle='#0b1533';c.fillRect(0,0,W,H);c.filter=`blur(${W/200}px)`;c.drawImage(gl,-W*.01,-H*.01,W*1.02,H*1.02);c.filter='none';const v=c.createRadialGradient(W/2,H*.45,H*.35,W/2,H*.5,W*.75);v.addColorStop(0,'rgba(3,7,24,.12)');v.addColorStop(1,'rgba(3,7,24,.72)');c.fillStyle=v;c.fillRect(0,0,W,H);window.BG=o;window.BGm=m;rob.visible=mic.visible=desk.visible=true;BK.visible=false}
R.render(S,cam);const c=oc.getContext('2d');c.drawImage(BG,0,0);c.drawImage(gl,0,0);return oc.toDataURL('image/jpeg',.93)};
