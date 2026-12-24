"""overlap_check.py <page index.html> (23 Dec 2026): the preview check measured sizes but passed b21 of Resources 3 with the row of six
images lying over "Evolution 3" and its text. This opens the page at 8 widths, loads every image, and fails on any line of text that an
image covers, or a page that scrolls sideways. Ends OVERLAP CHECK PASSED or OVERLAP CHECK FAILED."""
import sys, os
from playwright.sync_api import sync_playwright
page = os.path.abspath(sys.argv[1]); bad = []
JS = """()=>{var bad=[];var ims=[...document.querySelectorAll('main figure, main .mm-float .pim')].map(e=>e.getBoundingClientRect()).filter(q=>q.width>2);var rg=document.createRange();var w=document.createTreeWalker(document.querySelector('main'),NodeFilter.SHOW_TEXT);var n;while((n=w.nextNode())){if(!n.nodeValue.trim())continue;var el=n.parentElement;if(el.closest('figure'))continue;if(el.closest('[aria-hidden=true]'))continue;rg.selectNodeContents(n);for(const q of rg.getClientRects()){if(q.width<2)continue;for(const m of ims){if(q.left<m.right-1&&q.right>m.left+1&&q.top<m.bottom-1&&q.bottom>m.top+1){bad.push(n.nodeValue.trim().slice(0,40));break}}}}return [...new Set(bad)]}"""
with sync_playwright() as p:
    b = p.chromium.launch()
    for W in (1440, 1280, 1024, 900, 768, 641, 480, 390):
        pg = b.new_page(viewport={'width': W, 'height': 900}); pg.goto('file://' + page)
        H = pg.evaluate('document.body.scrollHeight')
        for y in range(0, H, 800): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(40)
        pg.wait_for_timeout(4000)
        for t in pg.evaluate(JS): bad.append('%d: text under an image: %s' % (W, t))
        if pg.evaluate('document.documentElement.scrollWidth') > W: bad.append('%d: the page scrolls sideways' % W)
        pg.close()
    b.close()
for x in bad: print('  FAULT ' + x)
print('OVERLAP CHECK PASSED' if not bad else 'OVERLAP CHECK FAILED')
sys.exit(1 if bad else 0)
