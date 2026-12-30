# imagens das telas, todas geradas aqui (sem foto de terceiros)
import numpy as np
from PIL import Image,ImageDraw,ImageFont,ImageFilter
from scipy.ndimage import gaussian_filter as gf, gaussian_filter1d as g1, zoom
W,H=2240,1260;rng=np.random.default_rng(8)
def fr(n,b,seed,oct=8,k0=2):
    r=np.random.default_rng(seed);x=np.linspace(0,1,n);y=0
    for o in range(oct):
        k=k0*2**o;p=r.standard_normal(k+3);u=x*k;i=u.astype(int);f=u-i;f=f*f*(3-2*f);y=y+(p[i]*(1-f)+p[i+1]*f)*b**o
    return y
def ru(w,h,seed,oct=7,k0=3,b=.55):
    r=np.random.default_rng(seed);o_=np.zeros((h,w));a=1
    for o in range(oct):
        k=k0*2**o;g=r.standard_normal((min(h,k*h//w+3),min(w,k+3)));z=zoom(g,(h/g.shape[0],w/g.shape[1]),order=1)[:h,:w];z=np.pad(z,((0,h-z.shape[0]),(0,w-z.shape[1])),'edge');o_+=a*z;a*=b
    return (o_-o_.min())/(o_.max()-o_.min())
Y,X=np.mgrid[0:H,0:W];sv=lambda n,a:Image.fromarray((np.clip(a,0,1)*255).astype('uint8')).save(f'tl/{n}.png')
def lerp(c,y):
    p=np.array([a for a,_ in c]);v=np.array([b for _,b in c],float);return np.stack([np.interp(y,p,v[:,i]) for i in range(3)],-1)
# lago ao amanhecer, bem colorido
hz=int(H*.66);a=lerp([(0,(.10,.30,.68)),(.3,(.30,.52,.86)),(.52,(.98,.66,.42)),(.66,(1,.84,.55))],Y/H)
nu=ru(W,H,3,8,3,.6);nu=np.clip((nu-.5)*4.2,0,1)*np.clip(1.15-Y/H*1.3,0,1);a=a*(1-nu[...,None]*.8)+np.array([1,.80,.72])*nu[...,None]*.8
sx,sy=W*.60,H*.55;d=np.hypot(X-sx,Y-sy);a+=np.exp(-(d/150)**2)[...,None]*np.array([1,.9,.6])*.7+np.exp(-d/420)[...,None]*np.array([.5,.3,.1])*.7
for k,(base,amp,c,s,b) in enumerate((( .50,.075,(.44,.46,.68),11,.5),(.56,.06,(.28,.30,.54),12,.5),(.62,.05,(.12,.22,.33),13,.55))):
    l=(base*H-amp*H*fr(W,b,s,9,3+k));m=np.clip((Y-l[None])/2,0,1);sh=np.clip(1-(Y-l[None])/(H*.16),0,1);tx=ru(W,H,20+k,8,14,.7)
    c=np.array(c)*(1+ .55*(tx[...,None]-.5))*(1+.35*sh[...,None])+np.array([.95,.62,.45])*(1-sh)[...,None]*.22;a=a*(1-m[...,None])+c*m[...,None]
# pinheiros na margem
r=np.random.default_rng(5);l=np.full(W,hz-6.)
for x0 in r.uniform(0,W,430):
    h=r.uniform(40,130)*(1 if abs(x0-sx)>330 else .35);w=h*.2;q=np.abs(np.arange(W)-x0)/w;s=np.where(q<1,(1-q)*h+7*np.sign(np.sin(q*26)),0);l=np.minimum(l,hz-6-s)
m=np.clip((Y-l[None]),0,1)*(Y<hz);a=a*(1-m[...,None])+np.array([.035,.10,.085])*m[...,None]
rf=a[hz-(np.arange(H-hz)*1.45).astype(int).clip(0,hz-1)-1];wa=(6*np.sin(np.arange(H-hz)*.55)+5*rng.standard_normal(H-hz))*(np.arange(H-hz)/(H-hz)+.15);rf=np.stack([np.roll(rf[i],int(wa[i]),0) for i in range(H-hz)]);rf=np.stack([gf(rf[...,i],(2.2,1.2)) for i in range(3)],-1);a[hz:]=rf*np.array([.72,.82,.95])*.88
# canoa vermelha
im=Image.fromarray((np.clip(a,0,1)*255).astype('uint8'));dr=ImageDraw.Draw(im);bx,by=int(W*.33),int(H*.83)
dr.ellipse([bx-190,by+14,bx+190,by+60],fill=(18,30,52));dr.polygon([(bx-200,by-34),(bx-150,by+4),(bx+150,by+4),(bx+200,by-34),(bx+150,by+34),(bx-150,by+34)],fill=(214,40,32));dr.polygon([(bx-186,by-24),(bx-146,by+6),(bx+146,by+6),(bx+186,by-24),(bx+140,by-2),(bx-140,by-2)],fill=(110,18,16))
im=im.filter(ImageFilter.GaussianBlur(1));im.save('tl/lago.png')
# ceu estrelado
b=lerp([(0,(.002,.003,.012)),(.6,(.010,.018,.055)),(.85,(.05,.07,.13))],Y/H)
ang=np.deg2rad(-34);u=(X-W*.52)*np.sin(ang)+(Y-H*.40)*np.cos(ang);v=(X-W*.52)*np.cos(ang)-(Y-H*.4)*np.sin(ang);n1=ru(W,H,31,9,5,.62);n2=ru(W,H,32,9,7,.62)
f=np.exp(-(u/(175+90*n2))**2);br=np.exp(-(v/900)**2);du=np.clip((n1-.46)*5,0,1)*np.exp(-(u/70)**2);g=f*br*(.35+.9*n2)*(1-.85*du);b+=g[...,None]*np.array([.52,.46,.62])*.85+(np.exp(-(u/70)**2)*np.exp(-(v/420)**2)*(1-du))[...,None]*np.array([.55,.33,.22])*.5
st=np.zeros((H,W))
for N,s,p in((9000,.6,.9),(1700,1.0,4),(240,1.7,16),(36,2.6,46)):
    t=np.zeros((H,W));q=rng.random((N*3,2));ii=(q[:,0]*H).astype(int);jj=(q[:,1]*W).astype(int);k=rng.random(N*3)<(.33+.67*f[ii,jj]);t[ii[k],jj[k]]=rng.random(k.sum())**2*p*3;st+=gf(t,s)
b+=np.clip(st,0,1.2)[...,None]*np.array([.92,.95,1])
l=H*.87-H*.07*fr(W,.5,44,9,3);m=np.clip(Y-l[None],0,1)[...,None];b=b*(1-m)+np.array([.001,.001,.003])*m;sv('ceu',b)
# lua sobre preto (Mini LED: zonas)
z=np.zeros((H,W,3));cx,cy,R=W*.5,H*.48,330;d=np.hypot(X-cx,Y-cy);tx=ru(W,H,51,9,6,.6);cr=np.clip((ru(W,H,52,5,4,.5)-.48)*5,0,1);li=np.clip(((X-cx)*.75+(cy-Y)*.3)/R+.62,0,1)
mo=np.clip((R-d)/2,0,1)*(.62+.5*tx-.28*cr)*li;z+=mo[...,None]*np.array([1,.97,.9])*1.05;z+=(np.exp(-np.clip(d-R,0,9e9)/90)*(d>R)*.10)[...,None]*np.array([.6,.7,1]);sv('lua',np.clip(z,0,1))
# placas de luz
def placa(nx,ny,rad,zona,n):
    o=np.zeros((H,W));px,py=W/nx,H/ny;L=np.array(Image.fromarray((np.clip(mo+.5*np.exp(-np.clip(d-R,0,9e9)/60)*(1),0,1)*255).astype('uint8')).resize((nx,ny),Image.BOX))/255. if zona else np.ones((ny,nx))
    if zona:L=np.where(L>.12,.35+.65*np.clip(L*1.5,0,1),.03)
    yy,xx=(Y%py)-py/2,(X%px)-px/2;q=np.hypot(xx,yy);I=L[(Y//py).astype(int).clip(0,ny-1),(X//px).astype(int).clip(0,nx-1)]
    core=np.clip((rad-q)/2.5,0,1)
    if zona:gl=.5*gf(I,px*.5)
    else:gl=.42*np.exp(-(q/(px*.36))**2)*I
    base=np.array([.035,.042,.06]) if zona else np.array([.05,.06,.085]);gx=((X%px)<1.6)|((Y%py)<1.6);a=base*(1+.7*gx[...,None])+gl[...,None]*np.array([.62,.78,1])+(core*I)[...,None]*np.array([1,1,1])*1.1+(core*(I<.1))[...,None]*.10;sv(n,a)
placa(10,6,26,0,'led_g');placa(48,27,8.5,1,'led_m')
# filme de pontos quanticos
q=ru(W,H,61,8,60,.8);h=(X/W*.8+Y/H*.4);a=np.stack([.60+.35*np.sin(6.28*(h+.02)),.52+.36*np.sin(6.28*(h+.36)),.62+.34*np.sin(6.28*(h+.68))],-1);a=a*(.72+.5*q[...,None]);do=np.zeros((H,W,3))
for c in((1,.25,.12),(.2,1,.35)):
    t=np.zeros((H,W));t[rng.integers(0,H,5200),rng.integers(0,W,5200)]=60;do+=gf(t,2.4)[...,None]*np.array(c)
sv('quant',np.clip(a*.72+do*.55,0,1))
# pontos do OLED de perto: bolha de luz colorida, resto apagado
nx,ny=44,25;px,py=W/nx,H/ny;gx,gy=np.mgrid[0:ny,0:nx][::-1];c_=lerp([(0,(1,.25,.2)),(.35,(1,.75,.2)),(.65,(.3,.9,1)),(1,(.55,.4,1))],gx/nx);dd=np.hypot((gx-nx*.36)/1.0,(gy-ny*.46));e=np.clip((11.5-dd)/1.5,0,1)*(.75+.25*np.random.default_rng(3).random(dd.shape));o=np.zeros((H,W,3))+np.array([.004,.004,.006])
i=(Y//py).astype(int).clip(0,ny-1);j=(X//px).astype(int).clip(0,nx-1);fx=(X%px)/px;fy=(Y%py)/py
for k in range(3):
    m=np.clip((.115-np.abs(fx-(.2+.3*k)))/.02,0,1)*np.clip((.38-np.abs(fy-.5))/.03,0,1);co=np.zeros(3);co[k]=1;co=co*.92+np.array([.04,.05,.05]);o+=(m*(e*c_[...,k]**.8)[i,j])[...,None]*co*1.1+(m*(1-e)[i,j])[...,None]*.028
sv('pix',o)
# canal generico de noticias + marca que fica
F=lambda s,b=1:ImageFont.truetype(f'/usr/share/fonts/truetype/google-fonts/Poppins-{"Bold" if b else "Medium"}.ttf',s)
s=lerp([(0,(.04,.11,.30)),(.7,(.08,.24,.55)),(1,(.03,.07,.2))],Y/H);
for x0,w,al in((.12,.10,.10),(.30,.05,.08),(.62,.13,.10),(.84,.06,.09)):s+=(np.clip((w*W/2-np.abs(X-x0*W-(Y-H/2)*.25))/3,0,1)*al)[...,None]*np.array([.5,.8,1])
im=Image.fromarray((np.clip(s,0,1)*255).astype('uint8'));dr=ImageDraw.Draw(im)
# mapa de tempo: sol e nuvem genericos
dr.ellipse([1290,240,1590,540],fill=(255,196,60))
for x,y,r_ in((1230,560,120),(1370,500,160),(1540,540,130),(1650,590,90)):dr.ellipse([x-r_,y-r_,x+r_,y+r_],fill=(236,242,250))
dr.rounded_rectangle([1120,580,1740,680],50,fill=(236,242,250));dr.text((430,300),'TEMPO',font=F(130),fill='white');dr.text((430,450),'HOJE',font=F(210),fill=(255,207,51))
def gc(dr,c1,c2,c3,ct):
    dr.rounded_rectangle([W-330,70,W-90,190],22,fill=c1);dr.text((W-306,92),'CANAL',font=F(58),fill=ct)
    dr.rectangle([0,980,W,1130],fill=c2);dr.rectangle([0,980,430,1130],fill=c1);dr.text((52,1012),'AO VIVO',font=F(72),fill=ct);dr.text((480,1008),'NOTÍCIAS DA MANHÃ',font=F(80),fill=ct);dr.rectangle([0,1130,W,1218],fill=c3)
gc(dr,(214,38,44),(244,246,250),(16,24,60),'white');dr.text((480,1008),'NOTÍCIAS DA MANHÃ',font=F(80),fill=(20,30,70));dr.text((52,1142),'TRÂNSITO   •   ESPORTE   •   CULTURA   •   ECONOMIA   •   TEMPO',font=F(46,0),fill='white');im.save('tl/canal.png')
im=Image.new('RGB',(W,H),(150,154,160));dr=ImageDraw.Draw(im);gc(dr,(104,110,119),(119,125,134),(128,133,141),(138,143,150));im.filter(ImageFilter.GaussianBlur(3)).save('tl/marca.png')
# quadros decorativos
