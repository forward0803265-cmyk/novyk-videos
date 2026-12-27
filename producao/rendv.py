import sys,base64,subprocess,os
from capv import page
from playwright.sync_api import sync_playwright
with sync_playwright() as p:
    g=page(p);st=g.evaluate('STARTS');tot=g.evaluate('TOTAL');N=round(tot*30);ed=[round(x*30) for x in st]+[N]
    for i in map(int,sys.argv[1:]):
        tmp=f'tmpv_{i}.mp4'
        f=subprocess.Popen(['ffmpeg','-y','-v','error','-f','image2pipe','-c:v','mjpeg','-framerate','30','-i','-','-c:v','libx264','-crf','17','-preset','veryfast','-threads','1','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-video_track_timescale','15360',tmp],stdin=subprocess.PIPE)
        for n in range(ed[i],ed[i+1]): f.stdin.write(base64.b64decode(g.evaluate('t=>jpg(t)',n/30+1e-4)[23:]))
        f.stdin.close()
        if f.wait()==0: os.rename(tmp,f'cv_{i}.mp4');print('ok',i,ed[i+1]-ed[i],flush=True)
