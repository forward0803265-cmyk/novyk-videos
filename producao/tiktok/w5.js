import {T,S,M,add,box,cyl,sph,G,em,cl,ss,io,bk,mix,V,tex,face,cenario,robo,rob,run,mira,titulo,tag,selo,endereco,cabo,U,F,W,H,rp} from './base.js';
window.ROT='Imagens ilustrativas, vídeo feito com IA';cenario('#3b5bdb','#0a1440','#6b4a35');
// estrelas ao fundo
let sd=7;const rn=()=>(sd=(sd*16807)%2147483647)/2147483647;
const est=G();for(let i=0;i<90;i++){const m=sph(.018+rn()*.025,em('#dbe6ff',1.6),(rn()-.5)*14,2.4+rn()*7,-7-rn()*2,est);m.castShadow=false}
// antena compacta generica: placa branca, borda, pe e cabo
const ant=G();const pl=G(0,.72,0,ant);pl.rotation.x=-.5;const br=new T.MeshPhysicalMaterial({color:'#f4f7ff',roughness:.32,clearcoat:.5});
box(1.5,1.3,.12,M('#8f9bb5',{roughness:.5}),0,0,-.03,pl,.1);box(1.5,1.3,.1,br,0,0,.05,pl,.05);face(1.36,1.16,tex(680,580,(c,w,h)=>{const g=c.createLinearGradient(0,0,w,h);g.addColorStop(0,'#ffffff');g.addColorStop(.5,'#dfe6f5');g.addColorStop(1,'#b9c5de');c.fillStyle=g;c.beginPath();c.roundRect(0,0,w,h,50);c.fill();c.strokeStyle='#a9b6d2';c.lineWidth=5;c.beginPath();c.roundRect(14,14,w-28,h-28,40);c.stroke();c.strokeStyle='#2f6bf0';c.lineWidth=16;c.lineCap='round';for(const q of[60,110,160]){c.beginPath();c.arc(w/2,h/2+70,q,-2.3,-.84);c.stroke()}c.fillStyle='#2f6bf0';c.beginPath();c.arc(w/2,h/2+70,18,0,7);c.fill()}),0,0,.102,pl);box(1.3,1.1,.05,'#c3cbdc',0,0,-.075,pl,.08);
const pe=G(0,0,-.12,pl);box(.8,.75,.05,'#aeb7ca',0,-.3,-.2,pe,.05).rotation.x=.75;
const led=box(.1,.02,.02,em('#23d18b',2),0,-.585,.07,pl,.005);
const cb1=cabo([[.35,.18,-.3],[.7,.03,-.35],[1.05,.04,.0],[1.25,.06,.45],[1.12,.12,.8]],'#dfe5f2',.028);
// power bank com visor
const PB=(cor)=>{const g=G();box(.62,.95,.22,new T.MeshPhysicalMaterial({color:cor,roughness:.4,clearcoat:.4}),0,.5,0,g,.09);const t=tex(440,300);face(.5,.34,t,0,.66,.113,g);g.t=t;box(.13,.045,.02,'#05070f',0,.3,.112,g,.01);g.w=x=>t.re((c,w,h)=>{c.fillStyle='#050b22';c.beginPath();c.roundRect(0,0,w,h,40);c.fill();c.textAlign='center';c.fillStyle='#fff';let s=150;c.font='900 '+s+'px Poppins';while(c.measureText(x).width>390){s-=6;c.font='900 '+s+'px Poppins'}c.fillText(x,w/2,h/2+s*.35)});return g};
const p1=PB('#22304f'),p2=PB('#1f6f54'),p3=PB('#7a2438');p2.w('100 W');p3.w('65 W');
// anéis de sinal
const an=[0,1,2].map(i=>{const m=new T.Mesh(new T.TorusGeometry(1,.022,8,60),new T.MeshBasicMaterial({color:'#7fe3ff',transparent:true}));S.add(m);return m});
const FT=window.FOTO||{};
const foto=(n,p,cx,cy,z0,z1)=>{const im=FT[n];if(im){const z=mix(z0,z1,p),k=Math.max(W/im.width,H/im.height)*z,w=im.width*k,h=im.height*k;const x=Math.min(0,Math.max(W-w,W/2-w*cx)),y=Math.min(0,Math.max(H-h,H/2-h*cy));U.drawImage(im,x,y,w,h)}else{U.fillStyle='#667';U.fillRect(0,0,W,H)}
let g=U.createLinearGradient(0,0,0,640);g.addColorStop(0,'rgba(4,9,32,.86)');g.addColorStop(1,'rgba(4,9,32,0)');U.fillStyle=g;U.fillRect(0,0,W,640);g=U.createLinearGradient(0,1150,0,H);g.addColorStop(0,'rgba(4,9,32,0)');g.addColorStop(1,'rgba(4,9,32,.88)');U.fillStyle=g;U.fillRect(0,1150,W,H-1150)};
const corte=(u,L)=>{let q=null,f=1e9;for(let j=0;j<L.length;j++)if(u>=L[j][0]){q=L[j];f=L[j+1]?L[j+1][0]:L[j][6]||L[j][0]+3}if(!q||!q[1])return q&&u-q[0]<.1?flash(1-(u-q[0])/.1):0;const v=u-q[0],p=cl(v/(f-q[0])),e=.14*Math.pow(1-cl(v/.22),3);foto(q[1],p,q[2],q[3],q[4]+e,q[5]+e);if(v<.1&&q[0]>0)flash(1-v/.1);return 1};
const flash=a=>{U.fillStyle=`rgba(255,255,255,${.45*a})`;U.fillRect(0,0,W,H)};
const horas=(n,k,cor)=>{if(k<=0)return;U.save();U.globalAlpha=cl(k*1.5);U.translate(W/2,1190);U.scale(k,k);U.shadowColor='rgba(0,0,20,.6)';U.shadowBlur=40;U.fillStyle=cor;rp(-300,-150,600,250,54);U.fill();U.shadowColor='transparent';U.textAlign='center';U.fillStyle='#0a1230';F(900,190);U.fillText('≈ '+n+' h',0,38);F(700,38);U.fillText('cálculo a 30 W, não é teste',0,84);U.restore()};
const credito=x=>{U.save();U.textAlign='right';F(500,24);U.fillStyle='rgba(255,255,255,.85)';U.fillText(x,W-60,1800);U.restore()};
run((i,u,p,t,L)=>{[ant,cb1,p1,p2,p3,...an].forEach(o=>o.visible=false);[p1,p2,p3].forEach(o=>{o.scale.setScalar(1);o.rotation.set(0,0,0)});ant.rotation.set(0,0,0);ant.scale.setScalar(1);
const sinal=(x,y,z)=>an.forEach((m,j)=>{const k=((t*.7+j/3)%1);m.visible=true;m.position.set(x,y+.3+k*2.2,z-.2-k*.5);m.rotation.x=Math.PI/2-.35;m.scale.setScalar(.25+k*.95);m.material.opacity=(1-k)*.85});
if(i==0){ant.visible=cb1.visible=p1.visible=true;ant.position.set(-.35,0,0);ant.rotation.y=.42;p1.position.set(1.0,0,.55);p1.rotation.y=-.25;p1.w(u<1.2?'?':'? h');sinal(-.35,.8,0);mira(V([.1,2.6,8.6],[.1,2.4,7.8],p),[.08,1.0,0]);return()=>{corte(u,[[0,'casa',.4,.7,1.0,1.1],[1.75,0]]);titulo('Satélite no','power bank?',1)}}
if(i==1){ant.visible=true;ant.position.set(0,.05,.2);ant.scale.setScalar(1.15);ant.rotation.y=mix(-.75,.6,ss(p,0,1));sinal(0,1.1,.1);mira(V([.3,2.4,7.8],[-.2,2.2,7.2],p),[0,.95,0]);return()=>{corte(u,[[0,0],[2.65,'galpao',.45,.75,1.0,1.08]]);if(u<2.65)titulo('Starlink Mini','20 a 40 watts',bk(u,.05));else titulo('Fica até o fim','tem pegadinha',bk(u,2.65),'#ff9f1c')}}
if(i==2)return()=>{corte(u,[[0,'visor',.45,.5,1.12,1.2],[1.35,'pb',.52,.4,1.08,1.0]]);if(u>1.35)credito('Foto: Logant547, CC BY 4.0');titulo('Power bank','de 20.000 mAh',bk(u,.05));horas(2,bk(u,1.75),'#ffd21f')};
if(i==3)return()=>{corte(u,[[0,'bat',.35,.2,1.55,1.7],[1.35,'bat',.4,.55,1.0,1.07]]);titulo('Bateria 12 V','de 100 Ah',bk(u,.05),'#23d18b');horas(17,bk(u,2.6),'#23d18b');credito('Foto: Stephan Ridgway, CC BY 2.0')};
if(i==4){const b=u>4.2;p2.visible=true;p2.position.set(-.62,0,.3);p2.scale.setScalar(1.45*Math.max(.01,bk(u,1.5)));p2.rotation.y=.2;if(u>3.6){p3.visible=true;p3.position.set(.68,0,.3);p3.scale.setScalar(1.45*Math.max(.01,bk(u,3.7)));p3.rotation.set(0,-.2,b?Math.sin(t*40)*.02*(1-ss(u,4.2,5)):0)}mira(V([0,2.2,7.9],[0,2.0,7.2],p),[0,.85,0]);return()=>{corte(u,[[0,'usbc',.72,.05,1.35,1.5],[1.45,0]]);titulo('A pegadinha','olha a saída',bk(u,.05),'#ff9f1c');selo(290,1130,1,bk(u,2.4),72);selo(800,1130,0,bk(u,4.9),72)}}
if(i==5){ant.visible=true;ant.position.set(.92,.35,.1);ant.scale.setScalar(.6);ant.rotation.y=-.35+Math.sin(t)*.1;robo(t,-.34,0,.6,1.02,.1,u<1.6?'aponta':'oi');mira(V([0,1.9,8.2],[0,1.8,7.7],p),[0,1.0,0]);return()=>{corte(u,[[0,'note',.45,.45,1.0,1.08],[1.5,0]]);titulo('Qual a sua bateria?','comenta aí',bk(u,.05));endereco(bk(u,2.3),'Calcule as horas de graça:')}}
});
