const W=1080,H=1920,D=window.DUR,CU=window.CUES,I=window.IM;const cv=document.createElement('canvas');cv.width=W;cv.height=H;const U=cv.getContext('2d');U.imageSmoothingQuality='high';
const st=[];let acc=0;D.dur.forEach((d,i)=>{st.push(acc);acc+=d+.5+(i==D.dur.length-1?2.6:.35)});window.STARTS=st;window.TOTAL=acc;
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(t,a,b)=>{t=cl((t-a)/(b-a));return t*t*(3-2*t)},io=(t,a,b)=>{t=cl((t-a)/(b-a));return t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2},bk=(t,a,b)=>{t=cl((t-a)/(b-a));const c=1.4;return 1+(c+1)*Math.pow(t-1,3)+c*Math.pow(t-1,2)},mix=(a,b,k)=>a+(b-a)*k;
const F=(w,s)=>U.font=`${w} ${s}px Poppins`;
function im(n,z,px=0,py=0,dy=0){const s=z*W/1080*(1080/1188)*1.0,w=1188*s,h=2112*s;U.drawImage(I[n],(W-w)/2+px,(H-h)/2+py+dy,w,h)}
function rr(x,y,w,h,r,f){U.fillStyle=f;U.beginPath();U.roundRect(x,y,w,h,r);U.fill()}
function panel(x,y,w,h,k,f='rgba(8,16,44,.88)'){U.shadowColor='rgba(0,0,10,.5)';U.shadowBlur=40;U.shadowOffsetY=14;rr(x,y,w,h,34,f);U.shadowColor='transparent'}
function fit(t,w,s,mw){do{F(w,s);s-=2}while(U.measureText(t).width>mw&&s>20)}
function title(a,b,k,y=250){if(k<=0)return;U.save();U.globalAlpha=cl(k*1.3);U.translate(0,(1-k)*-40);F(700,64);let w=U.measureText(a).width;F(500,36);if(b)w=Math.max(w,U.measureText(b).width);w=Math.min(W-90,w+90);const h=b?176:122;panel((W-w)/2,y,w,h,k);U.textAlign='center';U.fillStyle='#fff';fit(a,700,64,w-60);U.fillText(a,W/2,y+82);if(b){U.fillStyle='#9fd4ff';F(500,36);U.fillText(b,W/2,y+138)}U.restore()}
// placar: item, valor POCO, valor Redmi, vencedor (0,1,-1)
function duel(it,a,b,win,k,k2,y=250){if(k<=0)return;U.save();U.globalAlpha=cl(k*1.3);U.translate(0,(1-k)*-50);const x=50,w=W-100,h=372;panel(x,y,w,h,k);U.textAlign='center';F(700,48);U.fillStyle='#fff';U.fillText(it,W/2,y+70);
[[a,'POCO X8 Pro','#b18cff',0],[b,'Redmi Note 15','#4fd6c6',1]].forEach(([v,n,c,j])=>{const cx=x+w*(j?.745:.255),on=win===j,kk=cl(k2-j*.25);U.globalAlpha=cl(k*1.3);rr(cx-222,y+104,444,238,26,on?'rgba(24,190,125,.24)':'rgba(255,255,255,.07)');if(on){U.strokeStyle='#23d18b';U.lineWidth=4;U.beginPath();U.roundRect(cx-222,y+104,444,238,26);U.stroke()}F(500,34);U.fillStyle=c;U.fillText(n,cx,y+154);U.globalAlpha=cl(kk*1.4);U.fillStyle='#fff';fit(v[0],700,74,410);U.fillText(v[0],cx,y+244);U.fillStyle='#c9d8f5';fit(v[1],500,32,410);U.fillText(v[1],cx,y+304)});U.restore()}
window.draw=t=>{let i=st.findIndex((s,k)=>t<(st[k+1]??1e9));const u=t-st[i],L=(st[i+1]??acc)-st[i],p=cl(u/L),o=i==st.length-1?1:1-ss(u,L-.25,L-.03);U.setTransform(1,0,0,1,0,0);U.globalAlpha=1;U.fillStyle='#050914';U.fillRect(0,0,W,H);
if(i==0){const k=io(u,.9,2.3),z=mix(1.0,1.09,ss(p,0,1));if(u<3.4){im('caixa',z);const d=1-ss(u,1.0,2.1);if(d>0){U.globalAlpha=d*.6;U.globalCompositeOperation='multiply';U.fillStyle='#101625';U.fillRect(0,0,W,H);U.globalCompositeOperation='source-over';U.globalAlpha=1}
if(k<1){im('tampa',z*(1+.12*k),-30*k,0,-1650*k)}}if(u>=2.9){U.globalAlpha=ss(u,2.9,3.4);im('dupla',mix(1.02,1.1,ss(u,2.9,L)));U.globalAlpha=1}}
if(i==1){im('perto',mix(1.1,1.18,p),mix(26,-20,p),mix(90,130,p))}
if(i==2){im('cameras',mix(1.06,1.14,p),0,mix(50,90,p))}
if(i==3){im('carga',mix(1.16,1.1,p),0,mix(110,88,p))}
if(i==4){im('dupla',mix(1.16,1.1,p),mix(-30,20,p),mix(120,90,p))}
if(i==5){im('dupla',mix(1.1,1.16,p),0,mix(90,120,p))}
if(i==6){im('caixa',mix(1.08,1.0,p));U.fillStyle='rgba(4,8,26,.35)';U.fillRect(0,0,W,H)}
let g=U.createLinearGradient(0,0,0,H);g.addColorStop(0,'rgba(4,8,24,.55)');g.addColorStop(.3,'rgba(4,8,24,0)');g.addColorStop(.7,'rgba(4,8,24,0)');g.addColorStop(1,'rgba(4,8,24,.6)');U.fillStyle=g;U.fillRect(0,0,W,H);
U.textAlign='left';rr(60,130,170,60,30,'rgba(8,16,44,.8)');F(700,34);U.fillStyle='#fff';U.fillText('NOVYK',82,172);F(500,24);{const s='Imagens ilustrativas',w=U.measureText(s).width;rr(W-60-w-36,137,w+36,46,23,'rgba(8,16,44,.8)');U.fillStyle='#dbe9ff';U.fillText(s,W-60-w-18,169)}
const a=bk(u,.35,.9)*o;
if(i==0)title(u<2.9?'O que muda de verdade?':'POCO X8 Pro ou Redmi Note 15?','Comparativo pela ficha oficial',u<2.9?bk(u,.0,.01)*(1-ss(u,2.7,2.9)):bk(u,2.95,3.4)*o);
if(i==1)duel('Velocidade',['Dimensity 8500','versão Ultra, 4 nm'],['Helio G100','versão Ultra, 6 nm'],0,a,ss(u,1.2,2.2)*1.3);
if(i==2)duel('Câmera principal',['50 MP','com estabilização óptica'],['108 MP','mais megapixels'],0,a,ss(u,1.2,2.4)*1.3);
if(i==3)duel('Bateria e carga',['100 W','6.500 mAh'],['33 W','6.000 mAh'],0,a,ss(u,1.6,2.8)*1.3);
if(i==4)duel('Rede',['5G','onde já há sinal 5G'],['4G','a versão 5G é outra'],0,a,ss(u,1.4,2.4)*1.3);
if(i==5)duel('Qual é o seu?',['Jogos e vídeo','e para ficar anos com ele'],['Uso básico','tela maior: 6,77″'],-1,a,ss(u,.9,1.8)*1.3);
if(i==6){title('Comparativo completo','Não testamos: dados da ficha da Xiaomi',a);const k=bk(u,3.2,3.8);if(k>0){U.save();U.globalAlpha=cl(k*1.3);U.textAlign='center';rr(230,460,620,132,34,'#2f6bf0');F(700,68);U.fillStyle='#fff';U.fillText('novyk.com.br',W/2,550);U.restore()}}
const c=CU.find(c=>t>=c[0]&&t<c[1]);if(c){F(700,46);const Q=[''];for(const w of c[2].split(' ')){const n=(Q[Q.length-1]+' '+w).trim();if(U.measureText(n).width>800)Q.push(w);else Q[Q.length-1]=n}const bw=Math.max(...Q.map(l=>U.measureText(l).width))+64,bh=Q.length*60+36,y=1520-bh/2;rr((W-bw)/2,y,bw,bh,22,'rgba(6,14,40,.86)');U.fillStyle='#fff';U.textAlign='center';Q.forEach((l,j)=>U.fillText(l,W/2,y+62+j*60));U.textAlign='left'}
const fi=Math.max(1-ss(t,0,.15),ss(t,acc-.5,acc-.02));if(fi>0){U.fillStyle=`rgba(4,8,24,${fi})`;U.fillRect(0,0,W,H)}return cv};
window.jpg=t=>window.draw(t).toDataURL('image/jpeg',.94);
