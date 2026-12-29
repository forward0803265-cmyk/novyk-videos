import numpy as np,soundfile as sf
from scipy.signal import butter,sosfilt
sr=48000;x,_=sf.read('mix2.wav');N=len(x);rng=np.random.default_rng(5);y=np.zeros((N,2))
CUT=[1.93, 4.62, 6.68, 8.34, 10.72, 12.85, 15.46, 17.3, 19.62, 21.84, 25.08, 27.95, 31.6, 33.54, 35.02, 37.3, 38.97, 40.64, 43.04, 44.98, 46.3, 48.9, 50.51, 52.81, 56.1, 58.45, 60.95, 63.45, 66.98, 69.1, 72.3]
POP=[0.2, 2.28, 2.68, 3.08, 8.79, 10.72, 13.0, 14.0, 14.6, 15.81, 25.08, 28.25, 28.95, 29.95, 30.85, 37.3, 41.59, 42.24, 49.05, 50.61, 51.26, 52.06, 53.96, 57.4, 59.55, 63.55, 63.8, 64.1, 67.08, 70.75]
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
