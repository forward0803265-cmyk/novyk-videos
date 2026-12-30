import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000;x,_=sf.read('mix2.wav');N=len(x);rng=np.random.default_rng(5);y=np.zeros((N,2))
CUT=[2.0,4.3,7.06,12.0,13.6,17.47,19.02,20.11,24.12,26.47,28.7,30.29,33.6,36.69,37.88,39.4,40.7,41.73,44.4,46.01,48.6,50.26,52.68,53.94,56.6,61.6,64.0,66.9]
POP=[.1,.45,1.0,4.35,4.85,7.06,7.46,10.3,12.45,24.47,25.22,29.1,29.7,33.27,38.18,42.03,46.31,48.75,51.0,51.86,56.7,56.95,57.25,61.7,65.7]
def add(t,s,g,p=.5):
    i=max(0,int(t*sr));L=min(len(s),N-i);y[i:i+L,0]+=s[:L]*g*(1-p)*2;y[i:i+L,1]+=s[:L]*g*p*2
L=int(.42*sr);q=np.arange(L)/L
for k,t in enumerate(CUT):
    n=rng.standard_normal(L);a=sosfilt(butter(2,[300,1800],'band',fs=sr,output='sos'),n);b=sosfilt(butter(2,[1500,7000],'band',fs=sr,output='sos'),n)
    e=np.where(q<.45,(q/.45)**2.2,np.exp(-(q-.45)*8));add(t-.19,(a*(1-q)+b*q)*e,.10,.35+.3*(k%2))
P=int(.12*sr);tp=np.arange(P)/sr
for k,t in enumerate(POP):
    f=(620,780,930)[k%3]*(1+.35*np.exp(-tp*60));add(t,np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tp*42)*np.minimum(1,tp/.002),.055,.6)
# ---- sons da cena (melhoria do 008), todos sintetizados
def filt(n,a,b):return sosfilt(butter(2,[a,b],'band',fs=sr,output='sos'),n)
def toque(t,g=.16,p=.4):  # peca encostando na madeira
    L=int(.22*sr);q=np.arange(L)/sr;add(t,(np.sin(2*np.pi*(150+60*np.exp(-q*70))*q)*np.exp(-q*30)+.5*filt(rng.standard_normal(L),500,2600)*np.exp(-q*85))*np.minimum(1,q/.0015),g,p)
def clique(t,g=.12,p=.6):  # botao do controle: aperta e solta
    for d,k,f in((0,1,2300),(.075,.6,2900)):
        L=int(.03*sr);q=np.arange(L)/sr;add(t+d,(np.sin(2*np.pi*f*q)*.5+filt(rng.standard_normal(L),1500,8000))*np.exp(-q*260),g*k,p)
def cortina(t,d=.75,g=.10):  # trilho e tecido correndo
    L=int(d*sr);q=np.arange(L)/L;n=filt(rng.standard_normal(L),900,5200)*np.sin(np.pi*q)**1.3*(1+.5*np.sin(2*np.pi*q*13));add(t,n,g,.25)
def liga(t,g=.05):  # tv ligando: nota grave que sobe de leve
    L=int(.9*sr);q=np.arange(L)/sr;add(t,sum(np.sin(2*np.pi*f*q)*a for f,a in((220,1),(330,.6),(440,.4)))*np.minimum(1,q/.12)*np.exp(-q*3.6),g,.5)
def plim(t,g=.035):  # pontos de luz acendendo
    for k,f in enumerate((1568,1976,2349,3136)):
        L=int(.5*sr);q=np.arange(L)/sr;add(t+k*.085,np.sin(2*np.pi*f*q)*np.exp(-q*9)*np.minimum(1,q/.003),g,.3+.13*k)
for t,p in((9.62,.3),(9.80,.45),(9.98,.6),(15.22,.35),(15.44,.6),(22.62,.5)):toque(t,.15,p)
clique(1.72);liga(1.86);plim(24.2);cortina(28.45);clique(31.62);liga(31.72);clique(35.5,.13,.7);liga(35.62,.04);clique(44.93,.12,.7);clique(63.8)
o=x+y;o*=.95/np.abs(o).max();sf.write('mix3.wav',o,sr)
