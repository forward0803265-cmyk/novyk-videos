import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000;x,_=sf.read('mix2.wav');N=len(x);rng=np.random.default_rng(5);y=np.zeros((N,2))
CUT=[2.42,4.5,6.35,8.85,11.6,14.75,18.68,21.2,24.25,26.7,28.0,31.85,34.38,36.5,40.0,43.2,46.1,50.55]
POP=[.35,1.2,3.1,9.3,9.58,11.85,12.6,16.05,17.45,19.2,21.55,21.83,24.85,25.15,28.25,32.75,35.28,36.9,40.3,40.58,40.86,43.5,43.78,46.45,51.05,52.05]
def add(t,s,g,p=.5):
    i=max(0,int(t*sr));L=min(len(s),N-i);y[i:i+L,0]+=s[:L]*g*(1-p)*2;y[i:i+L,1]+=s[:L]*g*p*2
L=int(.42*sr);q=np.arange(L)/L
for k,t in enumerate(CUT):
    n=rng.standard_normal(L);a=sosfilt(butter(2,[300,1800],'band',fs=sr,output='sos'),n);b=sosfilt(butter(2,[1500,7000],'band',fs=sr,output='sos'),n)
    e=np.where(q<.45,(q/.45)**2.2,np.exp(-(q-.45)*8));add(t-.19,(a*(1-q)+b*q)*e,.10,.35+.3*(k%2))
P=int(.12*sr);tp=np.arange(P)/sr
for k,t in enumerate(POP):
    f=(620,780,930)[k%3]*(1+.35*np.exp(-tp*60));add(t,np.sin(2*np.pi*np.cumsum(f)/sr)*np.exp(-tp*42)*np.minimum(1,tp/.002),.055,.6)
o=x+y;o*=.95/np.abs(o).max();sf.write('mix3.wav',o,sr)
