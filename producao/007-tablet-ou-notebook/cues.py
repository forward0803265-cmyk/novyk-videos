import json,re,numpy as np,soundfile as sf
src=open('falas.py').read();ns={};exec(src,ns);L=ns['L'];D=json.load(open('dur.json'))['dur'];out=[];a=0;st=[]
for i,d in enumerate(D):
    st.append(a);x,sr=sf.read(f'v{i}.wav');n=int(sr*.02);e=np.array([np.sqrt(np.mean(x[j:j+n]**2)) for j in range(0,len(x),n)]);sil=[];k=0
    q=e<.012
    while k<len(q):
        if q[k]:
            z=k
            while k<len(q) and q[k]:k+=1
            if k-z>=3 and z>3:sil.append(((z+k)/2*.02,(k-z)*.02))
        k+=1
    C=L[i][0].split('|');V=L[i][1].split('|');w=[len(v)+3*len(re.findall(r'[,.?:]',v)) for v in V];T=sum(w);b=[0];c=0
    for v in w[:-1]:
        c+=v;p=c/T*d;q2=[s for s in sil if abs(s[0]-p)<.7 and s[0]>b[-1]+.4];b.append(max(q2,key=lambda s:s[1]-abs(s[0]-p)*.25)[0] if q2 else p)
    b.append(d)
    for t,x0,x1 in zip(C,b,b[1:]):out.append([round(a+.5+x0-(0 if x0 else .05),2),round(a+.5+x1+(.25 if x1==d else 0),2),t])
    a+=d+.5+(2.6 if i==len(D)-1 else .35)
json.dump(out,open('cues.json','w'),ensure_ascii=False,indent=0)
print('total',round(a,2));[print(*o) for o in out]
