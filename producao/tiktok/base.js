import * as T from 'three';
import {RoundedBoxGeometry as RB} from 'three/examples/jsm/geometries/RoundedBoxGeometry.js';
import {RoomEnvironment} from 'three/examples/jsm/environments/RoomEnvironment.js';
export {T,RB};
export const W=1080,H=1920,D=window.DUR;
const gl=document.createElement('canvas');gl.width=W;gl.height=H;
export const R=new T.WebGLRenderer({canvas:gl,antialias:true,preserveDrawingBuffer:true});R.setPixelRatio(1);R.setSize(W,H,false);
R.toneMapping=T.NeutralToneMapping;R.toneMappingExposure=1.0;R.shadowMap.enabled=true;R.shadowMap.type=T.PCFShadowMap;
export const S=new T.Scene();const pm=new T.PMREMGenerator(R);S.environment=pm.fromScene(new RoomEnvironment(),.04).texture;S.environmentIntensity=.38;
export const cam=new T.PerspectiveCamera(30,W/H,.1,100);
export const key=new T.DirectionalLight('#fff3e0',2.5);key.position.set(-4,8,6);key.castShadow=true;key.shadow.mapSize.set(1536,1536);Object.assign(key.shadow.camera,{left:-5,right:5,top:6,bottom:-4,near:1,far:24});key.shadow.radius=5;key.shadow.bias=-.0004;key.shadow.normalBias=.03;S.add(key,key.target);
export const rim=new T.DirectionalLight('#5b8dff',2);rim.position.set(5,4,-5);S.add(rim);
export const M=(c,o={})=>new T.MeshStandardMaterial({color:c,roughness:.55,...o});
export const add=(g,m,x=0,y=0,z=0,p=S)=>{const k=new T.Mesh(g,m);k.position.set(x,y,z);k.castShadow=k.receiveShadow=true;p.add(k);return k};
const mt=(c,o)=>c.isMaterial?c:M(c,o);
export const box=(w,h,d,c,x,y,z,p=S,r=.04,o)=>add(new RB(w,h,d,4,Math.min(r,w/2.01,h/2.01,d/2.01)),mt(c,o),x,y,z,p);
export const cyl=(a,b,h,c,x,y,z,p=S,o)=>add(new T.CylinderGeometry(a,b,h,40),mt(c,o),x,y,z,p);
export const sph=(r,c,x,y,z,p=S,o)=>add(new T.SphereGeometry(r,32,22),mt(c,o),x,y,z,p);
export const G=(x=0,y=0,z=0,p=S)=>{const g=new T.Group();g.position.set(x,y,z);p.add(g);return g};
export const em=(c,i=1.5)=>new T.MeshStandardMaterial({color:c,emissive:c,emissiveIntensity:i});
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(t,a,b)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},io=(t,a,b)=>{t=cl((t-a)/(b-a));return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2},bk=(t,a,d=.38)=>{t=cl((t-a)/d);const c=1.7;return t<=0?0:1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)},mix=(a,b,k)=>a+(b-a)*k,V=(a,b,k)=>a.map((x,i)=>mix(x,b[i],k));
// textura desenhada
export const tex=(w,h,fn)=>{const c=document.createElement('canvas');c.width=w;c.height=h;const x=c.getContext('2d');fn&&fn(x,w,h);const t=new T.CanvasTexture(c);t.colorSpace=T.SRGBColorSpace;t.anisotropy=8;t.g=x;t.re=f=>{x.clearRect(0,0,w,h);f(x,w,h);t.needsUpdate=true};return t};
export const face=(w,h,t,x,y,z,p,o={})=>{const m=new T.Mesh(new T.PlaneGeometry(w,h),new T.MeshBasicMaterial({map:t,transparent:true,toneMapped:false,...o}));m.position.set(x,y,z);p.add(m);return m};
// cenário
export function cenario(a,b,mesa='#8a5a3a'){const t=tex(64,1024,(c,w,h)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,b);g.addColorStop(.62,a);g.addColorStop(1,b);c.fillStyle=g;c.fillRect(0,0,w,h)});S.background=t;
const wd=tex(1024,1024,(c)=>{c.fillStyle=mesa;c.fillRect(0,0,1024,1024);let s=11;const r=()=>(s=(s*16807)%2147483647)/2147483647;for(let i=0;i<420;i++){c.strokeStyle=`rgba(${r()>.5?'255,225,190':'30,12,0'},${.03+r()*.07})`;c.lineWidth=1+r()*5;const y=r()*1024;c.beginPath();c.moveTo(0,y);c.bezierCurveTo(340,y+r()*30-15,680,y+r()*30-15,1024,y);c.stroke()}});
const d=add(new T.CylinderGeometry(4.2,4.1,.22,96),new T.MeshPhysicalMaterial({map:wd,roughness:.42,clearcoat:.35,clearcoatRoughness:.35}),0,-.11,0);return d}
// robo da NOVYK
export const rob=G();const wh=new T.MeshPhysicalMaterial({color:'#eef3ff',roughness:.28,clearcoat:.7,clearcoatRoughness:.2}),bl=new T.MeshPhysicalMaterial({color:'#2f6bf0',roughness:.3,clearcoat:.6}),dk=new T.MeshPhysicalMaterial({color:'#08123a',roughness:.12,clearcoat:1}),cy=em('#8fe0ff',1.5);
{const b=sph(.4,wh,0,.42,0,rob);b.scale.set(1,.98,.82);box(.42,.3,.1,dk,0,.45,.3,rob,.05).rotation.x=-.06}
const cb=[0,1,2,3].map(i=>{const h=.05+i*.035;return box(.042,h,.02,cy,-.105+i*.07,.36+h/2,.358,rob,.008)});cyl(.12,.14,.14,M('#6f8cd0'),0,.84,0,rob);
const head=G(0,.9,0,rob);box(1.4,1,.95,wh,0,.5,0,head,.44);
{const s=new T.Shape(),w=1.12,h=.72,r=.32;s.moveTo(-w/2+r,-h/2);s.lineTo(w/2-r,-h/2);s.absarc(w/2-r,-h/2+r,r,-Math.PI/2,0);s.lineTo(w/2,h/2-r);s.absarc(w/2-r,h/2-r,r,0,Math.PI/2);s.lineTo(-w/2+r,h/2);s.absarc(-w/2+r,h/2-r,r,Math.PI/2,Math.PI);s.lineTo(-w/2,-h/2+r);s.absarc(-w/2+r,-h/2+r,r,Math.PI,1.5*Math.PI);add(new T.ExtrudeGeometry(s,{depth:.06,bevelSize:.02,bevelThickness:.03,bevelSegments:4,curveSegments:24}),dk,0,.5,.42,head)}
for(const s of[-1,1])box(.16,.36,.34,bl,s*.74,.5,0,head,.08);
const eyes=[-1,1].map(s=>{const e=add(new T.CapsuleGeometry(.07,.11,8,20),cy,s*.21,.54,.525,head);e.scale.z=.35;e.castShadow=false;return e});
{const c=new T.MeshStandardMaterial({color:'#ff8fa8',emissive:'#ff8fa8',emissiveIntensity:.35});for(const s of[-1,1])sph(.055,c,s*.385,.37,.508,head).scale.set(1.2,.6,.2)}
const mouth=add(new T.TorusGeometry(.085,.018,10,24,Math.PI*.8),cy,0,.41,.525,head);mouth.rotation.z=Math.PI*1.1;const mo=sph(.055,cy,0,.35,.515,head);
const ant=G(0,1,0,head);cyl(.02,.02,.24,M('#9db4ea'),0,.1,0,ant);sph(.075,bl,0,.26,0,ant);
export const arms=[-1,1].map(s=>{const g=G(s*.46,.62,0,rob);add(new T.CapsuleGeometry(.09,.22,8,20),wh,0,-.17,0,g);sph(.1,bl,0,-.37,.0,g);return g});export {head};
export function robo(t,x,y,z,s,ry=0,pose=''){rob.visible=true;rob.position.set(x,y+Math.sin(t*2)*.01,z);rob.scale.setScalar(s);rob.rotation.y=ry+Math.sin(t*.8)*.06;head.rotation.set(Math.sin(t*1.9)*.05,Math.sin(t*.9)*.12,Math.sin(t*1.35)*.06);
const b=Math.sin(t*5)*.12;arms[0].rotation.set(-.4+b,0,-.4);arms[1].rotation.set(-.4-b,0,.4);
if(pose=='oi')arms[1].rotation.set(0,0,2.5+Math.sin(t*9)*.25);if(pose=='susto'){arms[0].rotation.set(0,0,-2.4+b);arms[1].rotation.set(0,0,2.4-b)}if(pose=='aponta')arms[1].rotation.set(-.3,0,1.75+b*.5);if(pose=='cima'){arms[0].rotation.set(0,0,-2.6+b*.4);arms[1].rotation.set(0,0,2.6-b*.4)}}
// celular com tela desenhada
export function celular(capa){const g=G();if(capa)g.capa=box(.86,1.66,.1,M(capa,{roughness:.8}),0,0,-.02,g,.12);g.corpo=box(.8,1.6,.09,new T.MeshPhysicalMaterial({color:'#1b2338',metalness:.6,roughness:.3,clearcoat:.6}),0,0,.01,g,.1);const t=tex(390,810);g.t=t;const s=new T.Shape(),w=.75,h=1.55,r=.085;s.moveTo(-w/2+r,-h/2);s.lineTo(w/2-r,-h/2);s.absarc(w/2-r,-h/2+r,r,-Math.PI/2,0);s.lineTo(w/2,h/2-r);s.absarc(w/2-r,h/2-r,r,0,Math.PI/2);s.lineTo(-w/2+r,h/2);s.absarc(-w/2+r,h/2-r,r,Math.PI/2,Math.PI);s.lineTo(-w/2,-h/2+r);s.absarc(-w/2+r,-h/2+r,r,Math.PI,1.5*Math.PI);
const q=new T.ShapeGeometry(s,16),p=q.attributes.position,u=q.attributes.uv;for(let i=0;i<p.count;i++)u.setXY(i,p.getX(i)/w+.5,p.getY(i)/h+.5);const m=new T.Mesh(q,new T.MeshBasicMaterial({map:t,toneMapped:false}));m.position.z=.0565;g.add(m);g.tela=f=>{t.re((c,w,h)=>{c.textAlign='center';f(c,w,h)})};box(.16,.05,.03,'#0a0d18',0,-.79,.01,g,.01);return g}
export const bat=(c,w,h,p,cor='#23d18b',txt)=>{const g=c.createLinearGradient(0,0,0,h);g.addColorStop(0,'#0c1d56');g.addColorStop(1,'#050b26');c.fillStyle=g;c.fillRect(0,0,w,h);c.fillStyle='#fff';c.beginPath();c.roundRect(w/2-32,205,64,30,10);c.fill();c.lineWidth=12;c.strokeStyle='#fff';c.beginPath();c.roundRect(w/2-85,232,170,310,34);c.stroke();const q=274*cl(p);c.fillStyle=cor;if(q>4){c.beginPath();c.roundRect(w/2-67,250+274-q,134,q,18);c.fill()}c.font='900 78px Poppins';c.fillStyle='#fff';c.fillText(txt??Math.round(p*100)+'%',w/2,650)};
export const cabo=(P,c='#f2f4fb',r=.035)=>add(new T.TubeGeometry(new T.CatmullRomCurve3(P.map(p=>new T.Vector3(...p))),80,r,12),M(c,{roughness:.5}));
// tempo
export const LEAD=.1,GAP=.16,FIM=1.5;export const st=[];let acc=0;D.dur.forEach((d,i)=>{st.push(acc);acc+=d+LEAD+(i==D.dur.length-1?FIM:GAP)});export const TOTAL=acc;window.TOTAL=acc;window.STARTS=st;
// texto por cima
const ui=document.createElement('canvas');ui.width=W;ui.height=H;export const U=ui.getContext('2d');U.lineJoin='round';
export const F=(w,s)=>U.font=`${w} ${s}px Poppins`;
export const rp=(x,y,w,h,r)=>{U.beginPath();U.roundRect(x,y,w,h,r)};
export function titulo(a,b,k=1,cor='#ffd21f',tb='#0a1230'){if(k<=0)return;U.save();U.globalAlpha=cl(k*1.5);U.translate(W/2,250);U.scale(.8+.2*k,.8+.2*k);U.textAlign='center';let s=104;F(900,s);while(U.measureText(a).width>960){s-=4;F(900,s)}U.lineWidth=20;U.strokeStyle='#071033';U.strokeText(a,0,60);U.fillStyle='#fff';U.fillText(a,0,60);if(b){let z=100;F(900,z);while(U.measureText(b).width>900){z-=4;F(900,z)}const w=U.measureText(b).width+64;U.save();U.rotate(-.018);U.shadowColor='rgba(0,0,20,.45)';U.shadowBlur=24;U.shadowOffsetY=8;U.fillStyle=cor;rp(-w/2,96,w,z*1.36,26);U.fill();U.shadowColor='transparent';U.fillStyle=tb;U.fillText(b,0,96+z*1.03);U.restore()}U.restore()}
const pv=new T.Vector3();export const proj=(o,x=0,y=0,z=0)=>{pv.set(x,y,z);if(o){o.updateWorldMatrix(true,false);pv.applyMatrix4(o.matrixWorld)}pv.project(cam);return[(pv.x+1)*W/2,(1-pv.y)*H/2]};
export function tag(o,p,t,k,cor='#fff',tb='#0a1230',s=58,sub){if(k<=0)return;let [x,y]=proj(o,...p);U.save();F(800,s);let w=U.measureText(t).width;if(sub){F(700,s*.55);w=Math.max(w,U.measureText(sub).width)}w+=48;const h=s*1.42+(sub?s*.72:0);const X=cl(x,w/2+30,W-w/2-30);U.globalAlpha=cl(k*1.5);U.translate(x,y);U.scale(k,k);U.shadowColor='rgba(0,0,20,.45)';U.shadowBlur=22;U.shadowOffsetY=8;U.fillStyle=cor;rp(X-x-w/2,-h-20,w,h,20);U.fill();U.beginPath();U.moveTo(-18,-22);U.lineTo(18,-22);U.lineTo(0,4);U.fill();U.shadowColor='transparent';U.fillStyle=tb;U.textAlign='center';F(800,s);U.fillText(t,X-x,-h-20+s*1.07);if(sub){F(700,s*.55);U.globalAlpha*=.8;U.fillText(sub,X-x,-h-20+s*1.8)}U.restore()}
export function selo(x,y,ok,k,r=80){if(k<=0)return;U.save();U.globalAlpha=cl(k*1.5);U.translate(x,y);U.scale(k,k);U.shadowColor='rgba(0,0,20,.5)';U.shadowBlur=26;U.fillStyle=ok?'#12b886':'#f03e3e';U.beginPath();U.arc(0,0,r,0,7);U.fill();U.shadowColor='transparent';U.strokeStyle='#fff';U.lineWidth=r*.22;U.lineCap='round';U.beginPath();const q=r*.4;if(ok){U.moveTo(-q*1.1,0);U.lineTo(-q*.25,q*.85);U.lineTo(q*1.15,-q*.8)}else{U.moveTo(-q,-q);U.lineTo(q,q);U.moveTo(q,-q);U.lineTo(-q,q)}U.stroke();U.restore()}
// legenda: blocos curtos, palavra da vez em destaque
const URL='novyk.com.br/tiktok';const CU=[];D.txt.forEach((tx,i)=>{const w=tx.split(' ').map(q=>({q,p:(q.includes(URL)?22:q.replace(/[^\wÀ-ú]/g,'').length+(/\d/.test(q)?6:0)+1.5)+(/[.?!:]$/.test(q)?5:/,$/.test(q)?3:0)}));const s=w.reduce((a,b)=>a+b.p,0);let t=st[i]+LEAD;w.forEach(o=>{o.a=t;t+=o.p/s*D.dur[i];o.b=t});let g=[];const fl=()=>{if(g.length)CU.push(g);g=[]};for(const o of w){const n=[...g,o].map(z=>z.q).join(' ').length;if(g.length&&(n>19||g.length>=4))fl();g.push(o);if(/[.?!:,]$/.test(o.q))fl()}fl()});
window.CU=CU;
let mudo=false;function legenda(t){if(mudo)return;const g=CU.find((c,j)=>t>=c[0].a-.04&&t<(CU[j+1]?CU[j+1][0].a-.04:c[c.length-1].b+.1));if(!g||g[0].q.includes(URL))return;U.save();let s=70;F(800,s);const tx=g.map(o=>o.q).join(' ');while(U.measureText(tx).width>860){s-=2;F(800,s)}const w=U.measureText(tx).width+10*(g.length-1),sp=U.measureText(' ').width+10;const k=bk(t,g[0].a-.04,.16);U.translate(W/2,1450);U.scale(.88+.12*k,.88+.12*k);let x=-w/2;U.textAlign='left';g.forEach(o=>{const z=U.measureText(o.q).width,on=t>=o.a-.04&&t<o.b-.04||o==g[g.length-1]&&t>=o.a;if(on){U.fillStyle='#0a6dff';rp(x-14,-s*.86,z+28,s*1.2,16);U.fill()}U.lineWidth=16;U.strokeStyle='#071033';if(!on)U.strokeText(o.q,x,0);x+=z+sp});x=-w/2;g.forEach(o=>{U.fillStyle='#fff';U.fillText(o.q,x,0);x+=U.measureText(o.q).width+sp});U.restore()}
export function endereco(k,a='A explicação completa:'){if(k<=0)return;mudo=true;U.save();U.globalAlpha=cl(k*1.5);U.translate(W/2,1290);U.scale(.8+.2*k,.8+.2*k);U.textAlign='center';F(800,46);U.lineWidth=14;U.strokeStyle='#071033';U.strokeText(a,0,-6);U.fillStyle='#fff';U.fillText(a,0,-6);U.shadowColor='rgba(0,0,20,.5)';U.shadowBlur=30;U.shadowOffsetY=10;U.fillStyle='#0a6dff';rp(-440,24,880,140,40);U.fill();U.shadowColor='transparent';U.strokeStyle='#14e3e0';U.lineWidth=6;U.stroke();F(900,72);U.fillStyle='#fff';U.fillText(URL,0,120);U.restore()}
export function run(cenas,capa){window.draw=t=>{let i=st.findIndex((s,k)=>t<(st[k+1]??1e9));const u=t-st[i],L=(st[i+1]??acc)-st[i],p=cl(u/L);rob.visible=false;const e=D.env[i],q=Math.floor((u-LEAD)*30),amp=q<0?0:((e[q]||0)*.6+(e[q-1]||0)*.2+(e[q+1]||0)*.2)*8;mudo=false;const over=cenas(i,u,p,t,L);
const b=((t+.8)%3.4)<.12?.12:1;eyes.forEach(o=>o.scale.y=b);mouth.visible=amp<.22;mo.visible=!mouth.visible;mo.scale.set(1+.25*cl(1-amp),.3+cl(amp,0,1.1)*.95,.3);ant.rotation.z=Math.sin(t*3)*.1;cb.forEach((c,j)=>c.scale.y=.75+.25*Math.sin(t*4+j));
R.render(S,cam);U.setTransform(1,0,0,1,0,0);U.globalAlpha=1;U.drawImage(gl,0,0);let g=U.createLinearGradient(0,0,0,560);g.addColorStop(0,'rgba(4,9,32,.6)');g.addColorStop(1,'rgba(4,9,32,0)');U.fillStyle=g;U.fillRect(0,0,W,560);g=U.createLinearGradient(0,1200,0,H);g.addColorStop(0,'rgba(4,9,32,0)');g.addColorStop(1,'rgba(4,9,32,.7)');U.fillStyle=g;U.fillRect(0,1200,W,H-1200);
over&&over();legenda(t);U.save();U.textAlign='left';F(800,30);U.fillStyle='rgba(255,255,255,.92)';U.fillText('NOVYK',60,190);F(500,22);U.textAlign='right';U.fillStyle='rgba(255,255,255,.75)';U.fillText('Animação ilustrativa, feita com IA',W-60,188);U.restore();return ui};
window.jpg=t=>window.draw(t).toDataURL('image/jpeg',.93)}
export const mira=(C,A,f=30)=>{cam.position.set(...C);cam.fov=f*1.2;cam.updateProjectionMatrix();cam.lookAt(...A)};
