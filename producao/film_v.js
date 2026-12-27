import * as T from 'three';
import {RoundedBoxGeometry as RB} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
const W=1080,H=1920,D=window.DUR,CU=window.CUES;
const gl=document.createElement('canvas');gl.width=W;gl.height=H;
const R=new T.WebGLRenderer({canvas:gl,antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);
R.toneMapping=T.ACESFilmicToneMapping;R.toneMappingExposure=1.2;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;
const S=new T.Scene();S.background=new T.Color('#0a1a48');S.fog=new T.Fog('#0a1a48',27,60);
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
const gr=add(new T.PlaneGeometry(120,120),M('#12286a',{roughness:.95}),0,-.16,0);gr.rotation.x=-Math.PI/2;
box(10.5,.16,7.5,'#dfe6f5',0,-.08,0,S,.05);
const plank=document.createElement('canvas');plank.width=plank.height=1024;{const c=plank.getContext('2d');let s=7;const rnd=()=>(s=(s*16807)%2147483647)/2147483647;for(let y=0;y<16;y++){let x=-rnd()*300;while(x<1024){const w=220+rnd()*220,l=62+rnd()*7;c.fillStyle=`hsl(${28+rnd()*4} 42% ${l}%)`;c.fillRect(x,y*64,w,64);c.fillStyle='rgba(70,40,20,.28)';c.fillRect(x,y*64,2,64);c.fillRect(x,y*64,w,2);x+=w}}}
const pt=new T.CanvasTexture(plank);pt.colorSpace=T.SRGBColorSpace;pt.anisotropy=8;pt.wrapS=pt.wrapT=T.RepeatWrapping;pt.repeat.set(2,1.4);
const fl=add(new T.PlaneGeometry(10,7),M('#ffffff',{map:pt,roughness:.55}),0,.005,0);fl.rotation.x=-Math.PI/2;
const wall=M('#f1f3fa',{roughness:.9}),wallB=M('#c9d8fb',{roughness:.9});
box(10.3,2.3,.14,wallB,0,1.15,-3.57,S,.02);box(.14,2.3,7.2,wall,5.07,1.15,0,S,.02);
box(.14,.35,7.2,wall,-5.07,.175,0,S,.02);box(10.3,.35,.14,wall,0,.175,3.57,S,.02);
const mid=[box(.14,2.1,3.7,wall,.8,1.05,-1.65,S,.02),box(.14,.35,1.7,wall,.8,.175,2.65,S,.02)];
box(3.2,1.15,.14,wall,-3.4,.575,-.5,S,.02);
// sala
const rug=add(new RB(3,.03,2,3,.015),M('#2f63e6',{roughness:1}),-2.5,.02,1.7);
const sofa=G(-2.6,0,2.75);sofa.rotation.y=Math.PI;box(2.2,.34,.85,'#ff8a5c',0,.3,0,sofa,.1);box(2.2,.55,.24,'#f97a4a',0,.62,-.38,sofa,.1);box(.24,.52,.88,'#f97a4a',-1.1,.4,0,sofa,.1);box(.24,.52,.88,'#f97a4a',1.1,.4,0,sofa,.1);box(.45,.4,.16,'#ffd166',-.6,.66,-.15,sofa,.07).rotation.x=-.2;box(.45,.4,.16,'#8fe0ff',.6,.66,-.15,sofa,.07).rotation.x=-.2;
box(1.9,.42,.45,'#8a5a3c',-2.6,.21,-.12);
const tvM=M('#0b1020',{roughness:.25,metalness:.3,transparent:true}),scr=new T.MeshStandardMaterial({color:'#0a1c55',emissive:'#1d4fd6',emissiveIntensity:.55,roughness:.2,transparent:true});
const tv=G(-2.6,0,-.02);box(1.55,.9,.07,tvM,0,.98,0,tv,.03);box(1.45,.8,.02,scr,0,.98,.035,tv,.01);box(.5,.04,.22,tvM,0,.45,0,tv,.02);box(.1,.14,.05,tvM,0,.52,0,tv,.02);
box(1,.06,.55,'#a8714c',-2.6,.32,1.5);for(const[a,b]of[[-.42,-.2],[.42,-.2],[-.42,.2],[.42,.2]])cyl(.025,.025,.3,'#7a4e33',-2.6+a,.15,1.5+b);
// mesinha do canto + luminaria
cyl(.34,.34,.05,'#a8714c',-4.5,.62,3.0);cyl(.04,.04,.6,'#7a4e33',-4.5,.31,3.0);cyl(.2,.22,.03,'#7a4e33',-4.5,.02,3.0);
const lamp=G(-3.85,0,3.12);cyl(.13,.15,.04,'#39486e',0,.03,0,lamp);cyl(.018,.018,1.15,'#39486e',0,.6,0,lamp);const shM=new T.MeshStandardMaterial({color:'#ffe7b0',emissive:'#ffb84a',emissiveIntensity:.5,side:2,roughness:.8});cyl(.14,.24,.3,shM,0,1.25,0,lamp);const lpt=new T.PointLight('#ffc063',0,4.5,1.6);lpt.position.set(0,1.2,0);lamp.add(lpt);
const plant=(x,z,s=1)=>{const g=G(x,0,z);g.scale.setScalar(s);cyl(.17,.12,.3,'#f1f3fa',0,.15,0,g);for(let i=0;i<9;i++){const l=add(new T.SphereGeometry(.13,20,14),M(i%2?'#2f9e6e':'#46bd86'),0,0,0,g);const a=i*2.4,r=.05+i*.016;l.position.set(Math.cos(a)*r,.42+i*.055,Math.sin(a)*r);l.scale.set(1,.5,.62);l.rotation.set(.5*Math.sin(a),a,.6)}};
plant(-.05,3.1,1.1);plant(4.6,3.0,1.2);
// cozinha
box(3.4,.86,.62,'#e9edf8',-2.4,.43,-3.15);box(3.5,.05,.68,'#39486e',-2.4,.885,-3.15,S,.02);for(let i=0;i<4;i++)box(.3,.03,.02,'#39486e',-3.7+i*.86,.7,-2.83,S,.01);
box(.72,1.75,.66,'#c3cee8',-.2,.875,-3.13,S,.06);box(.03,.5,.03,'#39486e',-.46,1.15,-2.78,S,.01);
box(.55,.32,.36,'#1a2547',-3.5,1.07,-3.15);box(.34,.22,.02,'#4a6bb8',-3.56,1.07,-2.965,S,.01);
cyl(.5,.5,.05,'#a8714c',-1.2,.74,-1.6);cyl(.05,.05,.72,'#7a4e33',-1.2,.37,-1.6);cyl(.3,.3,.03,'#7a4e33',-1.2,.02,-1.6);for(const x of[-1.9,-.5]){cyl(.2,.2,.05,'#ffd166',x,.46,-1.6);cyl(.03,.03,.44,'#7a4e33',x,.23,-1.6)}
// armario
const arm=G(-4.6,0,1.15);const wd='#b57a52';box(.7,.05,1,wd,0,.05,0,arm);box(.7,.05,1,wd,0,1.45,0,arm);box(.04,1.4,1,wd,-.33,.75,0,arm);box(.7,1.4,.04,wd,0,.75,-.48,arm);box(.7,1.4,.04,wd,0,.75,.48,arm);box(.62,.03,.92,wd,0,.72,0,arm,.01);
const dr=[-1,1].map(s=>{const g=G(.34,.75,s*.48,arm);box(.035,1.36,.47,'#c98c61',0,0,-s*.235,g,.012);sph(.022,'#39486e',.035,0,-s*.42,g);return g});
// quarto
const bed=G(3.6,0,-2.1);box(1.9,.26,2.4,'#a8714c',0,.2,0,bed);box(1.8,.26,2.3,'#ffffff',0,.42,0,bed,.1);box(1.84,.1,1.55,'#2f63e6',0,.55,.4,bed,.05);box(1.9,.95,.1,'#a8714c',0,.6,-1.22,bed);box(.7,.16,.42,'#dfe8fc',-.45,.62,-.85,bed,.08);box(.7,.16,.42,'#dfe8fc',.45,.62,-.85,bed,.08);
box(.5,.5,.45,'#a8714c',2.25,.25,-3.1);box(1.8,.02,1.3,M('#9db4ea',{roughness:1}),2.7,.02,1.2,S,.01);
// prateleira central
const shelf=G(.52,1.62,-.35);box(.4,.045,1,'#a8714c',0,0,0,shelf,.015);
// ---------- roteador
const rt=G();box(.42,.075,.26,'#ffffff',0,.045,0,rt,.03,{roughness:.35});box(.36,.012,.05,'#2f63e6',0,.086,-.07,rt,.005);const led=new T.MeshStandardMaterial({color:'#0f5',emissive:'#38ffb0',emissiveIntensity:2.2});for(let i=0;i<4;i++)box(.018,.01,.018,led,-.06+i*.04,.088,.06,rt,.004);
for(const[x,a]of[[-.17,.14],[-.06,.04],[.06,-.04],[.17,-.14]]){const g=G(x,.06,-.12,rt);g.rotation.z=a;box(.032,.34,.018,'#2a3560',0,.17,0,g,.008)}
// ---------- ondas
const domeM=()=>new T.ShaderMaterial({transparent:true,depthWrite:false,side:2,blending:T.AdditiveBlending,uniforms:{a:{value:0},c:{value:new T.Color('#4fc3ff')}},vertexShader:'varying vec3 n,v;void main(){n=normalize(normalMatrix*normal);vec4 p=modelViewMatrix*vec4(position,1.);v=normalize(-p.xyz);gl_Position=projectionMatrix*p;}',fragmentShader:'uniform float a;uniform vec3 c;varying vec3 n,v;void main(){float f=pow(1.-abs(dot(normalize(n),normalize(v))),2.6);gl_FragColor=vec4(c,(f*.9+.05)*a);}'});
const domes=[0,1,2].map(()=>{const m=new T.Mesh(new T.SphereGeometry(1,64,40),domeM());m.renderOrder=5;S.add(m);return m});
// ---------- mapa de sinal no chao
const heat=new T.Mesh(new T.PlaneGeometry(24,20),new T.ShaderMaterial({transparent:true,depthWrite:false,uniforms:{p:{value:new T.Vector2()},a:{value:0},g:{value:0},k:{value:1},t:{value:0}},vertexShader:'varying vec2 w;void main(){vec4 q=modelMatrix*vec4(position,1.);w=q.xz;gl_Position=projectionMatrix*viewMatrix*q;}',
fragmentShader:`uniform vec2 p;uniform float a,g,k,t;varying vec2 w;
float cr(vec2 A,vec2 B,float x,float z0,float z1){float s=(x-A.x)/(B.x-A.x+1e-4);float z=mix(A.y,B.y,s);return step(0.,s)*step(s,1.)*smoothstep(z0-.35,z0+.05,z)*(1.-smoothstep(z1-.05,z1+.35,z));}
void main(){float d=distance(w,p);float s=k/(1.+d*d*.055);s*=1.-.42*cr(p,w,.8,-3.5,.2)*step(.35,abs(p.x-.8));s*=1.-.15*cr(p,w,.8,.2,3.5)*step(.35,abs(p.x-.8));
vec3 lo=vec3(.95,.25,.22),mi=vec3(1.,.74,.2),hi=vec3(.12,.85,.62);vec3 c=mix(lo,mi,smoothstep(.12,.36,s));c=mix(c,hi,smoothstep(.36,.62,s));
float r=smoothstep(g,g-.8,d);float inn=step(abs(w.x),5.)*step(abs(w.y),3.5);float out_=(1.-inn)*smoothstep(.22,.6,s)*.75;
float wv=.86+.14*sin(d*5.-t*5.);gl_FragColor=vec4(c*wv,a*r*(inn*.66+out_));}`}));heat.rotation.x=-Math.PI/2;heat.position.y=.045;heat.renderOrder=2;S.add(heat);
// ---------- barras de sinal
const bars=(x,y,z,s=1)=>{const g=G(x,y,z);g.scale.setScalar(s);box(.92,.74,.06,M('#ffffff',{roughness:.4}),0,.32,-.06,g,.14);g.b=[0,1,2,3].map(i=>{const h=.16+i*.13;const m=new T.MeshBasicMaterial({color:'#ccd5ea',toneMapped:false});const k=box(.13,h,.07,m,-.27+i*.18,.07+h/2,.02,g,.03);k.m=m;return k});return g};
const cG=new T.Color('#12b886'),cY=new T.Color('#f7a81b'),cR=new T.Color('#ef4444'),cO=new T.Color('#ccd5ea');
const setB=(g,n)=>{const c=n<=1.4?cR:n<=2.6?cY:cG;g.b.forEach((b,i)=>{b.m.color.copy(cO).lerp(c,Math.min(1,Math.max(0,n-i)));})};
const bQ=bars(3.6,1.35,-1.4,1.05),bS=bars(-2.6,1.45,1.6,.9),bC=bars(-1.9,1.55,-2.4,.9);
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
// celular
const ph=G();box(.3,.6,.035,dk,0,0,0,ph,.05);const pscr=box(.26,.54,.01,new T.MeshStandardMaterial({color:'#123',emissive:'#ef4444',emissiveIntensity:.5}),0,0,.016,ph,.03);
// painel antes/depois
const pan=G(3.6,.9,.2);box(1.9,1.5,.08,M('#ffffff',{roughness:.4}),0,.75,0,pan,.12);const pb=[box(.46,1,.1,new T.MeshBasicMaterial({color:'#ef4444',toneMapped:false}),-.42,.5,.07,pan,.05),box(.46,1,.1,new T.MeshBasicMaterial({color:'#12b886',toneMapped:false}),.42,.5,.07,pan,.05)];
const lab=(t,x,y,p,w=.8)=>{const c=document.createElement('canvas');c.width=512;c.height=128;const g=c.getContext('2d');g.font='700 88px Poppins';g.fillStyle='#14224d';g.textAlign='center';g.textBaseline='middle';g.fillText(t,256,68);const x_=new T.CanvasTexture(c);x_.colorSpace=T.SRGBColorSpace;x_.anisotropy=8;const m=new T.Mesh(new T.PlaneGeometry(w,w/4),new T.MeshBasicMaterial({map:x_,transparent:true,toneMapped:false}));m.position.set(x,y,.06);p.add(m)};
lab('Antes',-.42,.14,pan);lab('Depois',.42,.14,pan);
// ---------- tempo
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(t,a,b)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},io=(t,a,b)=>{t=cl((t-a)/(b-a));return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2},back=(t,a,b)=>{t=cl((t-a)/(b-a));const c=1.7;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)},mix=(a,b,k)=>a+(b-a)*k,V=(a,b,k)=>a.map((x,i)=>mix(x,b[i],k));
const st=[],LEAD=.5,GAP=.55;let acc=0;D.dur.forEach((d,i)=>{st.push(acc);acc+=d+LEAD+(i==9?2.6:GAP-.2)});window.TOTAL=acc;window.STARTS=st;window.LEAD=LEAD;
const P={corner:[-4.5,.65,3.0],arm:[-4.6,.74,1.15],tv:[-2.6,.43,-.3],floor:[-1.25,.02,.3],cent:[.52,1.65,-.35]};
const ui=document.createElement('canvas');ui.width=W;ui.height=H;const U=ui.getContext('2d');
const TX=[['Wi-Fi não chega no quarto?'],['O sinal se espalha como luz'],['No canto da casa','Boa parte vai para a rua',0],['Dentro do armário','Abafa o sinal e o calor',0],['Atrás da TV','O metal atrapalha',0],['No chão','Parte se perde no piso',0],null,['Mais equilíbrio','entre os cômodos',1],['Teste antes e depois'],null];
function pill(x,y,a,b,ic,k){if(k<=0)return;if(x=='c'){U.font='700 60px Poppins';let q=U.measureText(a).width;U.font='500 36px Poppins';if(b)q=Math.max(q,U.measureText(b).width);x=(W-q-88-(ic==null?0:92))/2}U.save();U.globalAlpha=cl(k*1.4);U.translate(0,(1-k)*40);U.font='700 60px Poppins';const w1=U.measureText(a).width;U.font='500 36px Poppins';const w2=b?U.measureText(b).width:0;const ix=ic==null?0:92,w=Math.max(w1,w2)+88+ix,h=b?166:116;U.shadowColor='rgba(3,8,30,.45)';U.shadowBlur=36;U.shadowOffsetY=12;U.fillStyle='rgba(9,20,62,.93)';U.beginPath();U.roundRect(x,y-h,w,h,30);U.fill();U.shadowColor='transparent';
if(ic!=null){const cx=x+80,c=y-h/2;U.fillStyle=ic?'#12b886':'#ef4444';U.beginPath();U.arc(cx,c,33,0,7);U.fill();U.strokeStyle='#fff';U.lineWidth=8;U.lineCap=U.lineJoin='round';U.beginPath();if(ic){U.moveTo(cx-14,c+1);U.lineTo(cx-4,c+12);U.lineTo(cx+15,c-11)}else{U.moveTo(cx-12,c-12);U.lineTo(cx+12,c+12);U.moveTo(cx+12,c-12);U.lineTo(cx-12,c+12)}U.stroke()}
U.fillStyle='#fff';U.textBaseline='alphabetic';U.font='700 60px Poppins';U.fillText(a,x+44+ix,y-h+(b?78:79));if(b){U.fillStyle='#a9dcff';U.font='500 36px Poppins';U.fillText(b,x+44+ix,y-h+130)}U.restore();return w}
window.draw=(t)=>{let i=st.findIndex((s,k)=>t<(st[k+1]??1e9));const u=t-st[i],L=(st[i+1]??acc)-st[i],p=cl(u/L),sp=u-LEAD;
const amp=(D.env[i][Math.floor(sp*30)]||0)*7;
// padroes
let r=P.corner,C=[0,9,9],A=[0,.5,0],fov=32,hA=0,hg=20,hk=1,wA=0,wR=5,wc='#4fc3ff',rv=false,q=[1,4,3],bv=0,pv=false,phv=false;tvM.opacity=scr.opacity=1;let door=0,la=.0;
rob.visible=false;rob.scale.setScalar(.95);rob.rotation.y=0;arms[0].rotation.set(0,0,-.18);arms[1].rotation.set(0,0,.18);head.rotation.set(Math.sin(t*1.3)*.03,Math.sin(t*.9)*.08,Math.sin(t*1.1)*.03);
if(i==0){r=P.corner;rob.visible=true;rob.position.set(2.2,0,1.2);rob.rotation.y=-.12;C=V([2.1,1.75,7.6],[2.35,1.6,6.5],ss(p,0,1));A=[3.15,.98,.2];fov=30;q=[1,1,1];bv=back(u,.7,1.3);phv=true;ph.position.set(3.02,1.0,1.55);ph.rotation.set(-.08,-.15,-.1);arms[1].rotation.set(-.6,0,1.45);head.rotation.y+=.22;head.rotation.z+=.09}
if(i==1){la=ss(u,.5,1.4);C=V([-2.5,1.55,6.4],[-3.1,1.45,6.0],ss(p,0,1));A=[-4.05,.88,3.0];fov=30;wA=ss(u,.6,1.4);wR=1.6}
if(i==2){C=V([-1.2,10.8,11.2],[.6,11.2,10.6],io(p,0,1));A=[-.7,0,.35];fov=40;hA=ss(u,.2,.8);hg=mix(0,15,ss(u,.4,3.6));wA=1;wR=6;bv=back(u,2.6,3.2);q=[1,4,2.4]}
if(i==3){r=P.arm;door=1-io(u,.9,1.9);C=V([-.9,1.95,4.0],[-1.35,1.75,3.5],ss(p,0,1));A=[-4.4,.78,1.1];fov=34;wA=1;wR=mix(2.4,.72,io(u,1.1,1.9));wc=u>1.5?'#ff9a4a':'#4fc3ff'}
if(i==4){r=P.tv;C=V([-4.6,2.3,4.4],[-4.0,2.2,4.1],ss(p,0,1));A=[-2.6,.82,-.2];fov=30;const x=ss(u,.5,1.2);tvM.opacity=mix(1,.4,x);scr.opacity=mix(1,.3,x);wA=1;wR=1.25;wc='#ff9a4a'}
if(i==5){r=P.floor;C=V([-.55,1.05,3.5],[-.75,.95,3.2],ss(p,0,1));A=[-1.35,.38,.1];fov=34;wA=1;wR=1.35;wc='#ff9a4a'}
if(i==6){const k=io(u,1.0,2.5);r=V(P.floor,P.cent,k);r[1]+=Math.sin(k*Math.PI)*1.1;C=V([-.75,1.3,3.5],[-1.9,2.35,3.3],io(u,1.0,3.0));A=V([-1.3,.45,.2],[.2,1.5,-.45],io(u,.9,2.5));fov=33;wA=ss(u,2.6,3.2);wR=1.5}
if(i==7){r=P.cent;C=V([1.2,10.9,11],[-1,10.9,11],ss(p,0,1));A=[0,0,.35];fov=40;hA=ss(u,0,.5);hg=mix(0,15,ss(u,.1,2));wA=1;wR=6;bv=back(u,.9,1.5);q=[mix(1,3.6,ss(u,1.2,2)),4,4]}
if(i==8){r=P.cent;rob.visible=true;rob.position.set(2.15,0,1.75);rob.rotation.y=.22;C=V([2.9,1.8,7.7],[2.95,1.7,7.1],ss(p,0,1));A=[3.05,1.05,.4];fov=31;pv=true;const a=back(u,1.5,2.2)*.36,b=back(u,5.4,6.4)*.86;pb.forEach((m,j)=>{const h=Math.max(.02,[a,b][j]);m.scale.y=h;m.position.y=.28+h/2});pan.position.set(3.75,.35,.9);pan.rotation.y=-.12;arms[1].rotation.set(-1.0,0,.9);head.rotation.y+=.2;C=V(C,C,0)}
if(i==9){r=P.cent;rob.visible=true;rob.position.set(1.95,0,2.1);rob.rotation.y=-.05;C=V([3.1,1.75,7.6],[3.1,1.7,7.2],ss(p,0,1));A=[3.0,1.02,.4];fov=31;arms[0].rotation.set(0,0,-2.45+Math.sin(u*7)*.22);const g=u>LEAD+D.dur[9];head.rotation.z+=g?.06:0}
{const k=ss(p,0,1);
if(i==0){rob.position.set(2.45,0,1.2);ph.position.set(3.22,1.0,1.5);C=V([2.5,1.9,9.6],[2.65,1.75,8.6],k);A=[2.72,1.35,.6];fov=33}
if(i==1){C=V([-2.7,1.75,8.6],[-3.3,1.6,8.0],k);A=[-4.2,1.0,3.0];fov=30}
if(i==2){C=V([-13.2,15.6,3.2],[-13.6,15.9,1.2],k);A=[.1,0,0];fov=43}
if(i==3){C=V([-.7,2.1,4.9],[-1.1,1.95,4.4],k);A=[-4.45,.85,1.1];fov=36}
if(i==4){C=V([-4.5,2.35,5.3],[-4.0,2.25,4.9],k);A=[-2.6,.95,-.2];fov=38}
if(i==5){C=V([-.55,1.25,4.0],[-.75,1.15,3.6],k);A=[-1.3,.5,.1];fov=44}
if(i==6){C=V([-.75,1.4,3.9],[-2.1,2.45,3.9],io(u,1,3));A=V([-1.3,.6,.2],[.3,1.75,-.4],io(u,.9,2.5));fov=45}
if(i==7){C=V([-13.6,15.9,-1.2],[-13.2,15.6,-2.8],k);A=[.1,0,0];fov=43}
if(i==8){rob.position.set(2.62,0,1.5);rob.rotation.y=0;pan.position.set(2.62,2.12,.9);pan.rotation.y=0;pan.scale.setScalar(.85);arms[0].rotation.set(0,0,-2.5);arms[1].rotation.set(0,0,2.5);head.rotation.y-=.2;C=V([2.62,2.1,10.4],[2.62,2.0,9.7],k);A=[2.62,1.75,.8];fov=36}
if(i==9){rob.position.set(2.62,0,1.8);rob.rotation.y=0;C=V([2.62,1.8,9.4],[2.62,1.75,8.8],k);A=[2.62,1.55,.8];fov=33}}
pan.visible=pv;ph.visible=phv;
rt.position.set(...r);rt.rotation.y=i==4?0:i==7||i==8||i==6&&u>2?-Math.PI/2*ss(i==6?u:9,1.4,2.5):.2;
dr[0].rotation.y=door*1.9;dr[1].rotation.y=-door*1.9;
lpt.intensity=la*7;shM.emissiveIntensity=.35+la*1.1;
cam.position.set(...C);cam.fov=fov;cam.updateProjectionMatrix();cam.lookAt(...A);
heat.material.uniforms.p.value.set(r[0],r[2]);heat.material.uniforms.a.value=hA;heat.material.uniforms.g.value=hg;heat.material.uniforms.k.value=hk;heat.material.uniforms.t.value=t;
domes.forEach((d,j)=>{const f=((t*.42+j/3)%1);d.position.set(r[0],r[1]+.12,r[2]);const s=.12+f*wR;d.scale.set(s,s*(wR>4?.45:i==5?.75:.9),s);d.material.uniforms.a.value=wA*Math.sin(Math.PI*Math.pow(f,.7))*(wR>4?.55:.95);d.material.uniforms.c.value.set(wc);d.visible=wA>0});
[bQ,bS,bC].forEach((b,j)=>{const v=j&&i==0?0:bv;b.visible=v>.01;b.scale.setScalar((i==0?.66:1.25)*Math.max(.01,v));b.quaternion.copy(cam.quaternion);setB(b,q[j])});if(i==0){bQ.position.set(3.05,2.16,1.0)}else bQ.position.set(3.5,1.3,-1.2);
// fala, piscada
const bk=(t%3.4)<.13?.12:1;eyes.forEach(e=>e.scale.y=bk);mouth.visible=amp<.25;mo.visible=!mouth.visible;mo.scale.y=.25+cl(amp,0,1)*.75;ant.rotation.z=Math.sin(t*3)*.08;body.position.y=.42+Math.sin(t*2)*.006;head.position.y=.9+Math.sin(t*2)*.012;cb.forEach((c,j)=>c.scale.y=.75+.25*Math.sin(t*4+j));
R.render(S,cam);U.clearRect(0,0,W,H);U.drawImage(gl,0,0);
let g=U.createLinearGradient(0,H*.62,0,H);g.addColorStop(0,'rgba(6,14,46,0)');g.addColorStop(1,'rgba(6,14,46,.55)');U.fillStyle=g;U.fillRect(0,0,W,H);
U.fillStyle='rgba(9,20,62,.72)';U.beginPath();U.roundRect(60,130,170,60,30);U.fill();U.font='700 34px Poppins';U.fillStyle='#fff';U.fillText('NOVYK',82,172);U.font='500 24px Poppins';{const w=U.measureText('Animação ilustrativa').width;U.fillStyle='rgba(9,20,62,.72)';U.beginPath();U.roundRect(W-60-w-36,137,w+36,46,23);U.fill();U.fillStyle='#dbe9ff';U.fillText('Animação ilustrativa',W-60-w-18,169)}
const out=i==9?1:1-ss(u,L-.3,L-.05),x=TX[i];if(x)pill('c',400,x[0],x[1]||'',x[2],back(u,.35,.85)*out);
if(i==6){[['Central',2.3],['No alto',3.2],['À vista',3.9]].reduce((X,[a,b])=>{const k=back(sp,b-.45,b-.05)*out;U.font='700 60px Poppins';const w=U.measureText(a).width+88+92;pill(330,X,a,'',1,k);return X+136},346)}
if(i==9){const k=back(u,3.0,3.6);pill('c',400,'Guia completo','no site',null,k);if(k>0){U.save();U.globalAlpha=cl(k*1.4);U.fillStyle='#2f6bf0';U.beginPath();U.roundRect(290,428,500,122,30);U.fill();U.fillStyle='#fff';U.font='700 62px Poppins';U.textAlign='center';U.fillText('novyk.com.br',540,510);U.restore()}}
{const c=CU.find(c=>t>=c[0]&&t<c[1]);if(c){U.font='700 46px Poppins';const L=[''];for(const w of c[2].split(' ')){const n=(L[L.length-1]+' '+w).trim();if(U.measureText(n).width>800)L.push(w);else L[L.length-1]=n}
const bw=Math.max(...L.map(l=>U.measureText(l).width))+64,bh=L.length*60+36,y=1500-bh/2;U.fillStyle='rgba(6,14,46,.86)';U.beginPath();U.roundRect((W-bw)/2,y,bw,bh,22);U.fill();U.fillStyle='#fff';U.textAlign='center';L.forEach((l,j)=>U.fillText(l,W/2,y+62+j*60));U.textAlign='left'}}
const fi=Math.max(1-ss(t,0,.25),ss(t,acc-.5,acc-.02));if(fi>0){U.fillStyle=`rgba(6,14,46,${fi})`;U.fillRect(0,0,W,H)}
// passagem curta entre cenas
return ui};
window.jpg=t=>window.draw(t).toDataURL('image/jpeg',.94);
