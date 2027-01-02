#!/usr/bin/env python3
"""line_thickness.py PAGE_DIR - 2 Jan 2027 (his screenshot 11:08: one divider 2 thick, the next 1). Every divider on the page, measured in screen dots on a still picture, with the browser itself running at seven zooms (not Playwright's device_scale_factor, which only scales the picture).
All must be equally thick and of one colour. Ends LINES OK or LINES FAULT."""
import sys,os,io,collections
from playwright.sync_api import sync_playwright
from PIL import Image
f=os.path.abspath(os.path.join(sys.argv[1],'index.html'));bad=0
with sync_playwright() as p:
    for z in ([float(v) for v in sys.argv[2:]] or (.75,.8,.9,1,1.1,1.25,1.5,2)):
        B=p.chromium.launch(args=['--force-device-scale-factor=%g'%z]);c=B.new_context(no_viewport=True);g=c.new_page();g.goto('file://'+f);g.evaluate("()=>document.querySelectorAll('img').forEach(i=>i.loading='eager')");g.wait_for_timeout(9000);g.screenshot(full_page=True);g.wait_for_timeout(2500)   # the page settles, also after the first picture
        D=g.evaluate("()=>[devicePixelRatio,innerWidth,[...document.querySelectorAll('main .beige-rule,main .mm-org-rule,main p.mm-gl')].map(e=>{const q=e.getBoundingClientRect();return [q.left+scrollX+q.width/3,q.top+scrollY,q.width]}).filter((q,i)=>q[2]>5&&getComputedStyle([...document.querySelectorAll('main .beige-rule,main .mm-org-rule,main p.mm-gl')][i]).visibility!=='hidden')]")
        if not D[2]: print('no dividers on this page');print('LINES OK');sys.exit()
        im=Image.open(io.BytesIO(g.screenshot(full_page=True))).convert('RGB');s=im.width/D[1];t=collections.Counter();cols=collections.Counter()
        # found in the picture itself: a row of dots that is not the page's colour and is one and the same colour at nine places across the text
        L=g.evaluate("()=>{const q=[...document.querySelectorAll('main .beige-rule,main .mm-org-rule,main p.mm-gl')].find(e=>getComputedStyle(e).visibility!=='hidden'&&e.getBoundingClientRect().width>5).getBoundingClientRect();return [q.left,q.width]}");xs=[int((L[0]+L[1]*k/10)*s) for k in range(1,10)];k=0
        for y in range(im.height):
            q={im.getpixel((x,y)) for x in xs};c1=next(iter(q))
            if len(q)==1 and all(abs(i-j)<=14 for i,j in zip(c1,(217,201,171))): k+=1;cols['%02X%02X%02X'%c1]+=1
            elif k: t[k]+=1;k=0
        ok=sum(t.values())==len(D[2]) and len(t)==1 and len(cols)==1;bad+=not ok
        print('zoom %d%% (browser says %.2f, picture %.2f): %d dividers, thickness %s, colours %s%s'%(z*100,D[0],s,len(D[2]),dict(t),dict(cols),'' if ok else '  <- FAULT'),flush=True);B.close()
print('LINES OK' if not bad else 'LINES FAULT (%d)'%bad)
