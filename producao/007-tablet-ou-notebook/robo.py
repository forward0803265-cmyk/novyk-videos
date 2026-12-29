import sys,json,base64,time,subprocess,os
from playwright.sync_api import sync_playwright
def page(p,w,h):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']);g=b.new_page()
    g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else None);g.on('pageerror',lambda e:print('E',e));g.goto('about:blank')
    g.evaluate('([d,w,h])=>{window.DUR=d;window.RW=w;window.RH=h}',[json.load(open('dur.json')),w,h]);g.add_script_tag(path='robo_out.js');return g
with sync_playwright() as p:
    if sys.argv[1]=='t':
        for m,w,h in(('g',1920,1080),('p',480,480),('v',1080,1920)):
            g=page(p,w,h);t=time.time();open(f'rob_{m}.jpg','wb').write(base64.b64decode(g.evaluate('([t,m])=>robo(t,m)',[8.3,m])[23:]));g.evaluate('([t,m])=>robo(t,m)',[8.5,m]);print(m,time.time()-t)
    else:
        m,w,h,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]),int(sys.argv[5]);g=page(p,w,h);os.makedirs('R'+m,exist_ok=True)
        for n in range(a,b,2 if m=='p' else 1):
            if os.path.exists(f'R{m}/{n:05d}.jpg'):continue
            open(f'R{m}/{n:05d}.jpg','wb').write(base64.b64decode(g.evaluate('([t,m])=>robo(t,m)',[n/30+1e-4,m])[23:]))
        print('fim',a,b)
