import json,base64,sys,time,subprocess,os,glob
from playwright.sync_api import sync_playwright
D=json.load(open('dur.json'))['dur'];TOT=sum(D)+.5*len(D)+.35*(len(D)-1)+2.6;N=int(TOT*30)
def uri(p,m='jpeg'):return f'data:image/{m};base64,'+base64.b64encode(open(p,'rb').read()).decode()
SET="async([n,d])=>{const i=new Image();i.src=d;await i.decode();window[n]=await createImageBitmap(i)}"
FO=['dia','noite','noite_m','reflexo','brilho','qled','qled_m','mini','mini_m','oled','oled_m','pix','sofal','lado','lado_m','tarde','parada','parada_m','marca','controle','dia_m']
def page(p,vert):
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('E',e));g.goto('about:blank')
    for n,w in(('Bold',700),('Medium',500)):
        g.evaluate("async([d,w])=>{const f=new FontFace('Poppins','url(data:font/ttf;base64,'+d+')',{weight:w});await f.load();document.fonts.add(f)}",[base64.b64encode(open(f'/usr/share/fonts/truetype/google-fonts/Poppins-{n}.ttf','rb').read()).decode(),str(w)])
    g.evaluate('window.IM={}')
    for n in FO+(['v_'+x for x in FO if not x.endswith('_m') or x=='noite_m'] if vert else []):
        f=f'H/{n}.png'
        if not os.path.exists(f):print('falta',n);f=f't/{n}.png'
        g.evaluate("async([n,d])=>{const i=new Image();i.src=d;await i.decode();IM[n]=await createImageBitmap(i)}",[n,uri(f,'png')])
    M=sorted(glob.glob(f'H/m30{"V" if vert else "L"}/*.jpg')) or [f"{'H' if os.path.exists('H/dia.png') else 't'}/dia.png"]
    g.evaluate('window.MV=[]')
    for f in M:g.evaluate("async d=>{const i=new Image();i.src=d;await i.decode();MV.push(await createImageBitmap(i))}",uri(f,'png' if f.endswith('png') else 'jpeg'))
    g.evaluate('([c,t,v])=>{window.CUES=c;window.TOT=t;window.VERT=v}',[json.load(open('cues.json')),TOT,vert]);g.add_script_tag(path='est8.js');return g
VERT=sys.argv[1]=='V'
def quadro(g,n):
    t=n/30+1e-4;c=g.evaluate('t=>cheio(t)',t);m=('v' if VERT else 'g') if c else 'p';k=n if c else n//2*2;f=f'R{m}/{k:05d}.jpg'
    g.evaluate(SET,['RP' if m=='p' else 'RG',uri(f if os.path.exists(f) else f'rob_{m}.jpg')]);return base64.b64decode(g.evaluate('t=>jpg(t)',t)[23:])
if __name__=='__main__':
    vert=sys.argv[1]=='V'
    with sync_playwright() as p:
        g=page(p,vert)
        if sys.argv[2]=='render':
            a,b,o=int(sys.argv[3]),min(N,int(sys.argv[4])),sys.argv[5]
            f=subprocess.Popen(f'ffmpeg -y -v error -f image2pipe -c:v mjpeg -framerate 30 -i - -c:v libx264 -crf 18 -preset veryfast -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_{o}'.split(),stdin=subprocess.PIPE)
            for n in range(a,b):f.stdin.write(quadro(g,n))
            f.stdin.close();print(f.wait());os.rename('tmp_'+o,o)
        elif sys.argv[2]=='cortes':print(json.dumps(g.evaluate('CORTES')),[(c) for c in g.evaluate('CORTES') if g.evaluate('t=>cheio(t)',c+.01)],TOT,N)
        else:
            for a in sys.argv[3:]:t=time.time();open(f'x/{sys.argv[1]}_{float(a):05.1f}.jpg','wb').write(quadro(g,round(float(a)*30)));print(a,round(time.time()-t,2))
