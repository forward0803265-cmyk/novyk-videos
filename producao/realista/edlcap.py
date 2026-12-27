import json,base64,sys,time,subprocess,os
from playwright.sync_api import sync_playwright
def page(p,sfx='F_'):
    b=p.chromium.launch();g=b.new_page();g.on('pageerror',lambda e:print('E',e));g.goto('about:blank')
    for n,w in(('Bold',700),('Medium',500)):
        g.evaluate("async([d,w])=>{const f=new FontFace('Poppins','url(data:font/ttf;base64,'+d+')',{weight:w});await f.load();document.fonts.add(f)}",[base64.b64encode(open(f'/usr/share/fonts/truetype/google-fonts/Poppins-{n}.ttf','rb').read()).decode(),str(w)])
    g.evaluate('window.IM={}')
    for n in('caixa','tampa','dupla','perto','cameras','carga'):
        g.evaluate("async([n,d])=>{const i=new Image();i.src='data:image/png;base64,'+d;await i.decode();IM[n]=await createImageBitmap(i)}",[n,base64.b64encode(open(f'{sfx}{n}.png','rb').read()).decode()])
    g.evaluate('([a,b])=>{window.DUR=a;window.CUES=b}',[json.load(open('dur.json')),json.load(open('cues.json'))]);g.add_script_tag(path='edl.js');return g
if __name__=='__main__':
    with sync_playwright() as p:
        full=sys.argv[1]=='render';g=page(p,'LF_' if full or sys.argv[1]=='alta' else 'L_')
        st=g.evaluate('STARTS');N=round(g.evaluate('TOTAL')*30)
        if full:
            f=subprocess.Popen('ffmpeg -y -v error -f image2pipe -c:v mjpeg -framerate 30 -i - -c:v libx264 -crf 17 -preset veryfast -vf scale=out_color_matrix=bt709:out_range=tv,format=yuv420p -colorspace bt709 -color_primaries bt709 -color_trc bt709 tmp_vl.mp4'.split(),stdin=subprocess.PIPE)
            for n in range(N):f.stdin.write(base64.b64decode(g.evaluate('t=>jpg(t)',n/30+1e-4)[23:]))
            f.stdin.close();print(N,f.wait());os.rename('tmp_vl.mp4','vl.mp4')
        else:
            for a in sys.argv[2:]:
                i,u=a.split(':');t=time.time();open(f'h_{a.replace(":","_")}.jpg','wb').write(base64.b64decode(g.evaluate('t=>jpg(t)',st[int(i)]+float(u))[23:]));print(a,round(time.time()-t,2))
