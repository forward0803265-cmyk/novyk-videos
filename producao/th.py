import base64
from cap import page
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    g=page(p)
    s=g.evaluate('''()=>{const c=window.draw(STARTS[2]+5.2),o=document.createElement('canvas');o.width=1280;o.height=720;const x=o.getContext('2d');
    x.drawImage(c,170,52,1383,778,0,0,1280,720);
    let q=x.createLinearGradient(0,0,760,0);q.addColorStop(0,'#081440');q.addColorStop(.62,'rgba(8,20,64,.96)');q.addColorStop(1,'rgba(8,20,64,0)');x.fillStyle=q;x.fillRect(0,0,1280,720);
    x.font='700 84px Poppins';x.fillStyle='#fff';x.fillText('Roteador no',56,250);x.fillStyle='#ffd23f';x.beginPath();x.roundRect(46,276,598,118,24);x.fill();x.fillStyle='#081440';x.fillText('lugar errado',70,364);
    x.font='700 46px Poppins';x.fillStyle='#a9dcff';x.fillText('O Wi-Fi não chega',58,498);x.fillText('no quarto',58,556);x.font='700 34px Poppins';x.fillStyle='#fff';x.fillText('NOVYK',58,96);return o.toDataURL('image/jpeg',.93)}''')
    open('NOVYK-video-1-capa.jpg','wb').write(base64.b64decode(s[23:]))
