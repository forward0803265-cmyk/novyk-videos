# Trilha original (composição própria) tocada com banco de instrumentos General MIDI. Uso: python3 musica.py -> mix2.wav, trilha.wav
import numpy as np,json,soundfile as sf,tinysoundfont as T,random
from scipy.signal import resample_poly,butter,sosfilt,fftconvolve
random.seed(7);rng=np.random.default_rng(7);sr=48000
D=json.load(open('dur.json'))['dur'];st=[];a=0
for i,d in enumerate(D): st.append(a);a+=d+.5+(2.6 if i==len(D)-1 else .35)
N=int(a*sr);bpm=104;b=60/bpm;bar=4*b;nb=int(np.ceil(a/bar))
C=[([57,60,64,67,71],45),([53,57,60,64,67],41),([48,55,59,64,67],48),([55,59,62,66,69],43)]  # Am9 Fmaj9 Cmaj7 Gmaj9
G={'ep':(4,0),'baixo':(33,1),'pad':(89,2),'guit':(28,3),'mel':(11,4),'bat':(0,9)}
ev={k:[] for k in G}
def n(k,p,s,d,v):
    s+=rng.normal(0,.004);v=int(np.clip(v+rng.normal(0,4),1,127));ev[k]+= [(max(0,s),1,p,v),(max(0,s)+d,0,p,0)]
sw=.045  # balanço
MEL=[(0,76,1.5),(1.5,74,.5),(2,71,1),(3,72,1)],[(0,69,2),(2.5,67,.5),(3,69,1)],[(0,71,1.5),(1.5,72,.5),(2,74,2)],[(0,71,1),(1,69,1),(2,67,2)]
for k in range(nb):
    s=k*bar;ch,r=C[k%4];sec=(k//4)%3;fim=s>a-bar*1.6
    for p in ch: n('pad',p,s,bar*.98,44)
    if k>=1:
        for q,l,v in ((0,1.4,66),(1.5,.4,50),(2.5,1.2,60)):
            for j,p in enumerate(ch[:4]): n('ep',p,s+q*b+j*.008,l*b,v-(j==0)*8)
    if k>=2 and not fim:
        for q,p,l,v in ((0,r,.9,92),(1.5,r,.4,74),(2,r+12,.35,66),(2.5,r,.9,84),(3.5,r+7,.4,70)): n('baixo',p-12 if p>50 else p,s+q*b,l*b,v)
        for q in range(8):
            n('bat',42 if q!=7 else 46,s+q*b/2+(sw if q%2 else 0),.1,58 if q%2==0 else 38)
        for q in (0,2.5): n('bat',36,s+q*b,.2,104)
        for q in (1,3): n('bat',37 if sec==0 else 38,s+q*b,.2,70);n('bat',39,s+q*b,.2,34 if sec else 0+1)
        if k%4==3:
            for j,q in enumerate((3.25,3.5,3.75)): n('bat',38,s+q*b,.1,40+j*10)
    if sec>=1 and not fim:
        for q in (.5,1.75,2.75,3.5): n('guit',ch[int(q*4)%3+1]+12,s+q*b,.18,46)
    if sec==2 and not fim:
        for q,p,l in MEL[k%4]: n('mel',p+12,s+q*b,l*b*.95,50)
    if fim and s<a:
        pass
S='/usr/share/sounds/sf2/TimGM6mb.sf2'
def rend(k):
    y=T.Synth(samplerate=sr,gain=-6);i=y.sfload(S);pr,_=G[k];y.program_select(0,i,128 if k=='bat' else 0,pr,)  if k!='bat' else y.program_select(0,i,128,0,True)
    E=sorted(ev[k]);o=np.zeros((N+sr,2),np.float32);pos=0
    for t,on,p,v in E+[(a+1,2,0,0)]:
        e=min(N+sr,int(t*sr))
        if e>pos:o[pos:e]=np.frombuffer(bytes(y.generate(e-pos)),np.float32).reshape(-1,2);pos=e
        if on==1:y.noteon(0,p,v)
        elif on==0:y.noteoff(0,p)
    o=o[:N];print(k,len(E),round(float(np.abs(o).max()),3),round(float(o.std()),4));return o/(o.std()+1e-9)
tr={k:rend(k) for k in G}
lp=lambda x,f:sosfilt(butter(2,f,'low',fs=sr,output='sos'),x,axis=0)
hp=lambda x,f:sosfilt(butter(2,f,'high',fs=sr,output='sos'),x,axis=0)
L=int(1.6*sr);ir=rng.standard_normal((L,2))*np.exp(-np.arange(L)/sr*4.2)[:,None];ir=hp(lp(ir,5200),250);ir/=np.sqrt((ir**2).sum(0))
mus=.62*hp(lp(tr['ep'],5500),140)+.55*lp(tr['baixo'],1400)+.30*hp(lp(tr['pad'],3500),200)+.24*hp(tr['guit'],300)+.26*hp(lp(tr['mel'],6000),300)+.60*tr['bat']
env=.5*hp(tr['ep'],200)+.35*tr['pad']+.4*tr['guit']+.5*tr['mel']+.10*tr['bat']
mus+=.22*np.stack([fftconvolve(env[:,c],ir[:,c])[:N] for c in(0,1)],1)
t=np.arange(N)/sr;mus*=np.minimum(1,t/.4)[:,None]*np.clip((a-t)/2.2,0,1)[:,None];mus=np.tanh(mus/mus.std()*.16*1.1)/1.1
sf.write('trilha.wav',mus,sr)
v=np.zeros(N)
for i in range(len(D)):
    x,_=sf.read(f'v{i}.wav');x=resample_poly(x,2,1);j=int((st[i]+.5)*sr);v[j:j+len(x)]+=x[:N-j]
e=np.convolve(np.abs(v),np.hanning(sr//3)/np.hanning(sr//3).sum(),'same');g=1-.62*np.clip(e*16,0,1)
v=v/ v[np.abs(v)>.01].std()*.13
m=mus*g[:,None]*.27;o=v[:,None]+m
fala=e>.02;print('voz-musica dB na fala',round(20*np.log10(v[fala].std()/m[fala].std()),1));o*=.95/np.abs(o).max();sf.write('mix2.wav',o,sr)
