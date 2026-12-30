import sys,json,base64,time,subprocess,os
from playwright.sync_api import sync_playwright
def page(p,v):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page()
    g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else None);g.on('pageerror',lambda e:print('E',e));g.goto('about:blank')
    for w in(500,700,800,900):
        d=base64.b64encode(open(f'node_modules/@fontsource/poppins/files/poppins-latin-{w}-normal.woff2','rb').read()).decode()
        g.evaluate("async([d,w])=>{const f=new FontFace('Poppins','url(data:font/woff2;base64,'+d+')',{weight:w});await f.load();document.fonts.add(f)}",[d,str(w)])
    g.evaluate('d=>{window.DUR=d}',json.load(open(f'{v}/dur.json')));[g.evaluate("async([n,d])=>{const i=new Image();i.src='data:image/jpeg;base64,'+d;await i.decode();(window.FOTO=window.FOTO||{})[n]=i}",[n[:-4],base64.b64encode(open(f'{v}/foto/{n}','rb').read()).decode()]) for n in (os.listdir(f'{v}/foto') if os.path.isdir(f'{v}/foto') else [])];g.add_script_tag(path=f'{v}/out.js');return g
def shot(g,t):return base64.b64decode(g.evaluate('t=>jpg(t)',t)[23:])
if __name__=='__main__':
    v=sys.argv[1]
    with sync_playwright() as p:
        g=page(p,v);st=g.evaluate('STARTS');tot=g.evaluate('TOTAL')
        if sys.argv[2]=='r':
            N=round(tot*30);a,b=[(0,N//2),(N//2,N)][int(sys.argv[3])];o=f'{v}/p{sys.argv[3]}.mp4'
            f=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -c:v mjpeg -framerate 30 -i - -c:v libx264 -crf 18 -preset veryfast -threads 1 -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 -video_track_timescale 15360 {v}/tmp{sys.argv[3]}.mp4'.split(),stdin=subprocess.PIPE)
            for n in range(a,b):f.stdin.write(shot(g,n/30+1e-4))
            f.stdin.close();f.wait()==0 and os.rename(f'{v}/tmp{sys.argv[3]}.mp4',o);print('ok',o,b-a)
        else:
            t0=time.time();fs=[]
            for k,a in enumerate(sys.argv[2:]):
                i,u=a.split(':');open(f'{v}/q{k:02d}.jpg','wb').write(shot(g,st[int(i)]+float(u)))
            n=len(sys.argv)-2;print('total',round(tot,1),'s/quadro',round((time.time()-t0)/n,2))
            subprocess.run(f'ffmpeg -y -v error -i {v}/q%02d.jpg -vf scale=400:-1,tile=6x{-(-n//6)} -frames:v 1 {v}/folha.jpg',shell=True)
