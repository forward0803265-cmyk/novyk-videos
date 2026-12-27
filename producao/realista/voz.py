import json,soundfile as sf,numpy as np
from kokoro_onnx import Kokoro
k=Kokoro('kokoro-v1.0.onnx','voices-v1.0.bin')
L=json.load(open('falas.json'))
out=[];env=[]
for i,t in enumerate(L):
    a,sr=k.create(t[1],voice='pf_dora',speed=1.02,lang='pt-br'); idx=np.where(abs(a)>.01)[0]; a=a[max(0,idx[0]-400):idx[-1]+1600]
    sf.write(f'v{i}.wav',a,sr); out.append(len(a)/sr)
    n=sr//30; env.append([round(float(np.sqrt(np.mean(a[j:j+n]**2))),3) for j in range(0,len(a),n)])
json.dump({'dur':out,'env':env},open('dur.json','w'));print([round(x,2) for x in out],sum(out))
