import json,base64,sys,time,subprocess,os
from playwright.sync_api import sync_playwright
N=1673
def uri(p,m='jpeg'):return f'data:image/{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
SET="async([n,d])=>{const i=new Image();i.src=d;await i.decode();window[n]=await createImageBitmap(i)}"
def page(p,pre):
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('E',e));g.goto('about:blank')
    for n,w in(('Bold',700),('Medium',500)):
        g.evaluate("async([d,w])=>{const f=new FontFace('Poppins','url(data:font/ttf;base64,'+d+')',{weight:w});await f.load();document.fonts.add(f)}",[base64.b64encode(open(f'/usr/share/fonts/truetype/google-fonts/Poppins-{n}.ttf','rb').read()).decode(),str(w)])
    g.evaluate('window.IM={}')
    for n in('caixa','tampa','dupla','perto','cameras','cameras_m','carga','carga_m'):
        f=f'{pre}{n}.png';f=f if os.path.exists(f) else f't_{n}.png'
        if not os.path.exists(f):print('falta',n);f='t_dupla.png'
        g.evaluate("async([n,d])=>{const i=new Image();i.src=d;await i.decode();IM[n]=await createImageBitmap(i)}",[n,uri(f,'png')])
    g.evaluate('([c,t])=>{window.CUES=c;window.TOT=t}',[json.load(open('cues.json')),55.75]);g.add_script_tag(path='est.js');return g
def quadro(g,n):
    t=n/30+1e-4
    if g.evaluate('t=>cheio(t)',t):
        f=f'Rg/{n:05d}.jpg';g.evaluate(SET,['RG',uri(f if os.path.exists(f) else 'rob_g.jpg')])
    else:
        f=f'Rp/{n:05d}.jpg';g.evaluate(SET,['RP',uri(f if os.path.exists(f) else 'rob_p.jpg')])
    return base64.b64decode(g.evaluate('t=>jpg(t)',t)[23:])
if __name__=='__main__':
    with sync_playwright() as p:
        g=page(p,'H_')
        if sys.argv[1]=='render':
            a,b,o=int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]
            f=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -c:v mjpeg -framerate 30 -i - -c:v libx264 -crf 17 -preset veryfast -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{o}'.split(),stdin=subprocess.PIPE)
            for n in range(a,b):f.stdin.write(quadro(g,n))
            f.stdin.close();print(f.wait());os.rename('tmp_'+o,o)
        else:
            for a in sys.argv[2:]:t=time.time();open(f'x_{float(a):05.1f}.jpg','wb').write(quadro(g,round(float(a)*30)));print(a,round(time.time()-t,2))
