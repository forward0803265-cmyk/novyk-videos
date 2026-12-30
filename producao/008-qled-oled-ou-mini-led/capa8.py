import sys,os
from PIL import Image
from playwright.sync_api import sync_playwright
def p(n):return Image.open(f'H/{n}.png' if os.path.exists(f'H/{n}.png') else f't/{n}.png').convert('RGB').resize((1920,1080))
a,b=p('dia'),p('noite')
# mesma sala: metade de dia, metade de noite
c=(690,255,1340,633);d=a.crop(c);n=b.crop(c);w,h=d.size;m=Image.new('L',d.size,0);from PIL import ImageDraw as D;D.Draw(m).polygon([(w*.50,0),(w,0),(w,h),(w*.42,h)],fill=255);d.paste(n,(0,0),m);D.Draw(d).line([(w*.50,0),(w*.42,h)],fill='white',width=8);d.save('duo_capa.png')
s=open('capa.html').read();i=s.index('<div class=t>');j=s.index('<div style="position:absolute;left:-14px')
s=s[:i]+'''<div class=t><div class=a style="font-size:176px">OLED <small style="font-size:88px">ou</small></div><div class=b style="font-size:122px;margin-top:8px">MINI LED?</div></div>
<div class=c style="background:url(duo_capa.png) 50% 50%/100% 100%"></div><div class=p style="left:600px;top:634px;background:#2f6bf0">A luz da sala decide</div>'''+s[j:]
open('capa8.html','w').write(s)
with sync_playwright() as q:
    g=q.chromium.launch().new_page(viewport={'width':1280,'height':720});g.goto('file:///home/claude/w8/capa8.html');g.wait_for_timeout(500);g.screenshot(path='capa.jpg',type='jpeg',quality=90)
Image.open('capa.jpg').resize((320,180)).save('t/capa_p.png')
