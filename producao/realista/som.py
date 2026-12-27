import numpy as np,json,soundfile as sf
from scipy.signal import resample_poly,butter,sosfilt
D=json.load(open('dur.json'))['dur'];sr=48000
st=[];a=0
for i,d in enumerate(D): st.append(a);a+=d+.5+(2.6 if i==len(D)-1 else .35)
N=int(a*sr);v=np.zeros(N)
for i in range(len(D)):
    x,s=sf.read(f'v{i}.wav');x=resample_poly(x,2,1);j=int((st[i]+.5)*sr);v[j:j+len(x)]+=x[:N-j]
t=np.arange(N)/sr;m=np.zeros((N,2));bpm=92;b=60/bpm
ch=[[57,64,69,73],[54,61,66,69],[50,57,62,66],[52,59,64,68]]
f=lambda n:440*2**((n-69)/12)
def nt(n,s,d,g,p,k):
    i=int(s*sr);L=min(int(d*sr),N-i)
    if L<=0:return
    q=np.arange(L)/sr;fr=f(n)
    if k=='pad': y=sum(np.sin(2*np.pi*fr*(1+e)*q)+.25*np.sin(4*np.pi*fr*(1+e)*q) for e in(-.0015,.0015))*np.minimum(1,q/.7)*np.minimum(1,(d-q)/.9).clip(0)
    else: y=(np.sin(2*np.pi*fr*q)+.35*np.sin(4*np.pi*fr*q)*np.exp(-q*9)+.12*np.sin(8*np.pi*fr*q)*np.exp(-q*16))*np.exp(-q*4.5)*np.minimum(1,q/.004)
    m[i:i+L,0]+=g*(1-p)*y;m[i:i+L,1]+=g*p*y
bar=4*b;k=0
while k*bar<a:
    c=ch[k%4]
    for n in c: nt(n-12,k*bar,bar+.9,.05,.5,'pad')
    nt(c[0]-24,k*bar,bar,.13,.5,'pl')
    for j,n in enumerate([c[0],c[2],c[3],c[1]+12,c[2]+12,c[3],c[2],c[1]+12]): nt(n+12,k*bar+j*b/2,.9,.055,.3+.4*(j%2),'pl')
    k+=1
# suave swish nas trocas
rng=np.random.default_rng(4);so=butter(2,[500,3500],'band',fs=sr,output='sos')
for s in st[1:]:
    L=int(.5*sr);i=max(0,int((s-.25)*sr));y=sosfilt(so,rng.standard_normal(L))*np.hanning(L)**2*.05;m[i:i+L]+=y[:,None]
m*=np.minimum(1,t/1.2)[:,None]*np.minimum(1,(a-t)/2)[:,None]
e=np.convolve(np.abs(v),np.ones(sr//4)/(sr//4),'same');m*=(1-.5*np.clip(e*14,0,1))[:,None]
sf.write('mix.wav',(v[:,None]*1.0+m*.62)/max(1,np.abs(v[:,None]+m*.62).max()),sr)
F=json.load(open('falas.json'));h=lambda x:'%02d:%02d:%02d,%03d'%(x//3600,x%3600//60,x%60,round(x%1*1000)%1000)
import re
o=[];n=1
for i,(tx,_) in enumerate(F):
    P=[q for q in re.split(r'(?<=[.?!])\s+',tx) if q];T=sum(map(len,P));s=st[i]+.5
    P2=[]
    for q in P:
        if len(q)>62:
            c=q.find(', ',len(q)//3);c=c+1 if c>0 else q.find(' ',len(q)//2);P2+=[q[:c].strip(),q[c:].strip()]
        else:P2.append(q)
    for q in P2:
        d=D[i]*len(q)/sum(map(len,P2));o.append(f'{n}\n{h(s)} --> {h(s+d)}\n{q}\n');s+=d;n+=1
open('legenda.srt','w').write('\n'.join(o))
