"""changed_parts.py <old preview index.html> <new preview index.html> [out dir]
24 Dec 2026 (owner 11:31, item 4: "after a small edit, agents check only the changed part at every width plus a quick look at the rest").
Opens both pages at 8 widths. A block of main (each visible child of each section) counts as changed if its code is new, gone or
different. If any style or script on the page changed, anything could move, so it stops and asks for the full check
(exit 2). Pictures are taken screen by screen (a full-page screenshot resizes the window and the spacing scripts re-run). For every changed block it saves one picture
per width with the block above and below in view (out/<width>-<nn>.png), plus a whole-page picture of the new page at 1440
and 390 for the quick look (out/full-1440.png, out/full-390.png). Agents check every changed picture closely and look over
the two whole-page pictures. Ends with CHANGED: <n> blocks, or NO CHANGES (the pages render the same at every width)."""
import sys, os, asyncio, json, shutil, functools, threading, http.server
from playwright.async_api import async_playwright
import io, difflib
from PIL import Image, ImageChops
Image.MAX_IMAGE_PIXELS = None

old, new = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2])
out = sys.argv[3] if len(sys.argv) > 3 else '/home/claude/preview-check/changed'
W = [1440, 1280, 1024, 900, 768, 641, 480, 390]
shutil.rmtree(out, True); os.makedirs(out)

class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(self, *a): pass
def serve(d):
    s = http.server.ThreadingHTTPServer(('127.0.0.1', 0), functools.partial(Q, directory=d))
    threading.Thread(target=s.serve_forever, daemon=True).start(); return s

BLOCKS = """()=>{const r=[];document.querySelectorAll('main > *, main .section > *').forEach(e=>{
 if(e.matches('main > .section, script, style, link, meta, noscript')) return; const b=e.getBoundingClientRect();
 let t=b.top, bo=b.bottom; e.querySelectorAll('*').forEach(c=>{const q=c.getBoundingClientRect(); if(q.height>0){t=Math.min(t,q.top); bo=Math.max(bo,q.bottom)}});
 if(bo-t<1) return;
 r.push({top:t+scrollY, h:bo-t, text:(e.textContent||'').trim().replace(/\\s+/g,' ').slice(0,70)})});return r}"""

async def shot(b, url, w):
    pg = await b.new_page(viewport={'width': w, 'height': 900})
    await pg.goto(url, wait_until='load'); await pg.wait_for_timeout(4000)
    for y in range(0, 60000, 800): await pg.evaluate('scrollTo(0,%d)' % y); await pg.wait_for_timeout(30)
    await pg.wait_for_timeout(3000); await pg.evaluate('scrollTo(0,0)'); await pg.wait_for_timeout(500)
    r = await pg.evaluate(BLOCKS)
    # 24 Dec 2026: a full-page screenshot resizes the window, and the page's spacing scripts re-run on resize, so the text moved
    # mid-picture. The picture is now taken screen by screen at the same window size; fixed bars are hidden (no layout change).
    await pg.evaluate("()=>document.querySelectorAll('*').forEach(e=>{const p=getComputedStyle(e).position;if(p==='fixed'||p==='sticky')e.style.visibility='hidden'})")
    H = await pg.evaluate('document.documentElement.scrollHeight'); im = Image.new('RGB', (w, H)); y = 0
    while y < H:
        await pg.evaluate('scrollTo(0,%d)' % y); await pg.wait_for_timeout(60)
        sy = await pg.evaluate('scrollY'); t = Image.open(io.BytesIO(await pg.screenshot(animations='disabled'))).convert('RGB')
        im.paste(t.crop((0, 0, w, min(900, H - sy))), (0, sy)); y = sy + 900
        if sy + 900 >= H: break
    await pg.close(); return r, im

def crop(im, top, h, w): return im.crop((0, round(top), w, round(top) + round(h)))
def differs(a, b):   # more than 30 pixels off by more than 48 in some colour: a real change, not anti-aliasing at a fractional position
    d = ImageChops.difference(a, b).convert('L').point(lambda v: 255 if v > 48 else 0)
    return d.histogram()[255] > 30

def source_blocks(path):
    from bs4 import BeautifulSoup
    soup = BeautifulSoup(open(path, encoding='utf-8').read(), 'html.parser'); vis, hidden = [], []
    for e in soup.select('main > *, main .section > *'):
        if 'section' in (e.get('class') or []) and e.parent.name == 'main': continue
        (hidden if e.name in ('script', 'style', 'link', 'meta', 'noscript') else vis).append(e)
    head = [str(x) for x in soup.find_all(['style', 'script'])]   # every style and script on the page, inside main or not
    txt = lambda e: e.get_text(' ', strip=True).replace('\xa0', ' ')
    return [(str(e), ' '.join(txt(e).split())[:70]) for e in vis], head

async def main():
    ob, oh = source_blocks(old); nb, nh = source_blocks(new)
    if oh != nh:
        print('STYLES OR SCRIPTS CHANGED: a change there can move anything - run the full check (preview_check.py), not this one'); sys.exit(2)
    sm = difflib.SequenceMatcher(None, [x[0] for x in ob], [x[0] for x in nb], autojunk=False); names = []
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal': continue
        if j2 > j1: names += [nb[k][1] for k in range(j1, j2)]
        else: names.append('(removed) ' + ob[i1][1])
    if not names: print('NO CHANGES (the page code is the same)'); return
    sn = serve(os.path.dirname(new)); un = 'http://127.0.0.1:%d/%s' % (sn.server_address[1], os.path.basename(new))
    async with async_playwright() as p:
        b = await p.chromium.launch()
        for w in W:
            rn, im = await shot(b, un, w); texts = [' '.join(x['text'].split())[:60] for x in rn]
            for n, t in enumerate(names, 1):
                key = ' '.join(t.replace('(removed) ', '').split())[:60]
                hits = [k for k, x in enumerate(texts) if x[:40] == key[:40]]
                if not hits: continue
                i = hits[0]; lo, hi = max(0, i - 1), min(len(rn) - 1, i + 1)
                y0 = max(0, rn[lo]['top'] - 20); y1 = min(im.height, rn[hi]['top'] + rn[hi]['h'] + 20)
                im.crop((0, int(y0), w, int(y1))).save('%s/%d-%02d.png' % (out, w, n))
            if w in (1440, 390): im.save('%s/full-%d.png' % (out, w))
        await b.close()
    sn.shutdown()
    for n, t in enumerate(names, 1): print('%02d  %s' % (n, t))
    json.dump({'old': old, 'new': new, 'changed': names}, open(out + '/changed.json', 'w'), indent=1)
    print('CHANGED: %d blocks (pictures at %d widths in %s; whole page at 1440 and 390 for the quick look)' % (len(names), len(W), out))
asyncio.run(main())
