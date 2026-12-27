import sys,json,base64,subprocess,time
from playwright.sync_api import sync_playwright
def page(p):
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    g=b.new_page();g.on('console',lambda m:print('C',m.text[:300]) if m.type=='error' else None);g.on('pageerror',lambda e:print('E',e))
    g.goto('about:blank')
    F='/usr/share/fonts/truetype/google-fonts/Poppins-%s.ttf'
    for n,w in(('Bold',700),('Medium',500)):
        d=base64.b64encode(open(F%n,'rb').read()).decode()
        g.evaluate("async([d,w])=>{const f=new FontFace('Poppins','url(data:font/ttf;base64,'+d+')',{weight:w});await f.load();document.fonts.add(f)}",[d,str(w)])
    g.evaluate('d=>{window.DUR=d}',json.load(open('dur.json')));g.evaluate('c=>{window.CUES=c}',json.load(open('cues.json')));g.add_script_tag(path='out_v.js');return g
if __name__=='__main__':
    with sync_playwright() as p:
        g=page(p);st=g.evaluate('STARTS');print([round(x,2) for x in st],g.evaluate('TOTAL'))
        for a in sys.argv[1:]:
            i,u=a.split(':');t=time.time();s=g.evaluate('t=>jpg(t)',st[int(i)]+float(u));open(f'fv_{i}_{u}.jpg','wb').write(base64.b64decode(s[23:]));print(a,round(time.time()-t,2))
