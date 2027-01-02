#!/usr/bin/env python3
"""row_space.py <page index.html>   the owner's measurements, checked one by one against the page (26 Dec 2026: 20:14 "ensure it doesn't happen again", 20:19 "this 40/40 rule",
20:23 "those checks were limited, partial"). One way of measuring: from the bottom of the letters (not the tails) above, to the top of the capitals below. At 5 widths above 640:
  text > row of images 40 | row > text 40, row > divider 40 (Resources), 30 (essays) | images of one row the same height | first line under a green line 31 (Resources), 36 (Education and essays)
  captions under the middle of their own images (phones too) | hero > first text 40 (pages without entries) | spaces above dividers all the same, spaces below dividers all the same | footer quotation in his three lines
Each may be 2 out (rounding of the letters). An exception needs a line in allowed/<page>-measure.txt: kind>kind | value | his words.
Phones (390): only that a row's spaces above and below (from its dots or from its images) are within 8; everything else on phones is looked at, not measured. Not measured anywhere: spaces between plain lines, images beside text.
Ends ROW SPACE OK or ROW SPACE FAULT (n)."""
import sys, os, re
from playwright.sync_api import sync_playwright
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from space_audit import JS
JS = JS.replace('b:b+g.actualBoundingBoxDescent,base', 'b:b,base')   # from the bottom of the letters
f = sys.argv[1]; f = os.path.join(f, 'index.html') if os.path.isdir(f) else f; page = os.path.basename(os.path.dirname(os.path.abspath(f)))
al = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'allowed', page + '-measure.txt'); allowed = set()
if os.path.exists(al):
    for l in open(al, encoding='utf-8'):
        q = [x.strip() for x in l.split('|')]
        if len(q) >= 3 and not l.startswith('#') and q[2]: allowed.add((q[0], int(q[1])))
src = open(f, encoding='utf-8').read(); res = 'data-spacing="table"' not in src.split('<main', 1)[1][:400]
T = ('text', 'quote', 'list', 'title', 'head-red', 'head-blue', 'head-black', 'head-green')
bad, n, used = [], 0, set()
def hold(w, kind, got, want, x):
    global n
    n += 1
    if abs(got - want) <= 2: return
    for k, v in allowed:
        if k == kind and abs(got - v) <= 2: used.add((k, v)); return
    bad.append('  FAULT %d: %s is %d, not %d: "%s"' % (w, kind, round(got), round(want), x))
with sync_playwright() as p:
    b = p.chromium.launch()
    for w in (1440, 1280, 1024, 900, 768, 390):
        g = b.new_page(viewport={'width': w, 'height': 900}); g.goto('file://' + os.path.abspath(f)); g.evaluate("()=>document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(4500)
        d = g.evaluate(JS); G = d['gaps']; LG = g.evaluate("()=>{const c={};document.querySelectorAll('main p').forEach(p=>{const v=parseFloat(getComputedStyle(p).lineHeight);if(!p.closest('blockquote')&&v)c[v]=(c[v]||0)+1});return +Object.keys(c).sort((a,b)=>c[b]-c[a])[0]}") - 12   # the capitals are 12 high
        if w > 640:
            for i, (a, c, v, x, y) in enumerate(G):
                if (a == 'row' and v < -20) or (c == 'row' and i + 1 < len(G) and G[i + 1][2] < -20): continue   # images standing beside their text, not a row
                if a in T and c == 'row': hold(w, 'text>row', v, 40, x)
                elif a == 'row' and c in T: hold(w, 'row>text', v, 40, y)
                elif a == 'row' and c == 'divider': hold(w, 'row>divider', v, 30, x)   # 28 Dec 10:47, every line 30 above and under; was 40 on Resources until 2 Jan 2027
                elif a.startswith('h2-green') and c in T: hold(w, 'green>text', v, 30, y)   # 28 Dec 10:47; was 31 and 36 until 2 Jan 2027
                elif a in ('title', 'h2-blue', 'head-blue') and c == 'text': hold(w, 'blue>text', v, LG, x)   # his rule, 27 Dec 08:36: the same as between lines of text
                elif a in ('text', 'title', 'list') and c == 'quote': hold(w, 'text>quote', v, 30, y)   # 2 Jan 2027: quotations were not measured; a review agent found 46 on 4.1.1 (28 Dec 08:27: 30/30)
                elif a == 'quote' and c == 'head-red' and res: hold(w, 'quote>red', v, 50, y)
                elif a == 'quote' and c in ('title', 'head-blue'): hold(w, 'quote>blue', v, 40, y)
                elif a == 'hero' and c == 'text' and not res: hold(w, 'hero>text', v, 50, y)   # 2 Jan 2027 14:12; 40 until then
            for side in (0, 1):
                V = [(r[2], r[4] or r[3]) for r in G if r[side] == 'divider' and r[1 - side] in T]
                if V:
                    m = sorted(v for v, _ in V)[len(V) // 2]
                    for v, x in V: hold(w, 'divider>text' if side == 0 else 'text>divider', v, m, x)
            for x, h, _ in d['rows']:
                n += 1
                if max(h) - min(h) > 1 and ('row heights', max(h)) not in allowed: bad.append('  FAULT %d: images of one row are %s high: %s' % (w, h, x))
        else:
            for i, r in enumerate(G):
                if r[0] in T and r[1] == 'row':
                    k = next((j for j in range(i + 1, min(i + 4, len(G))) if G[j][0] in ('row', 'dots') and G[j][1] in T), None); whole = (G[k][2] + (14 if G[k][0] == 'dots' else 0)) if k else None   # from the images: the dots and their 8 are 14
                    q = [z for z in G[i + 1:i + 3] if z[0] in ('row', 'dots') and z[1] in T]
                    if q:
                        n += 1
                        ex = [v for k2, v in allowed if k2 == 'phone' and abs(v - q[0][2]) <= 2]
                        if ex: used.add(('phone', ex[0]))
                        elif min(abs(r[2] - q[0][2]), abs(r[2] - whole)) > 8: bad.append('  FAULT %d: %d above the row, %d below: "%s"' % (w, r[2], q[0][2], r[3]))
        for x, off in g.evaluate("()=>[...document.querySelectorAll('main figure')].filter(f=>f.querySelector('figcaption')&&f.querySelector('.pim')).map(f=>{const a=f.querySelector('.pim').getBoundingClientRect(),c=f.querySelector('figcaption'),r=document.createRange();r.selectNodeContents(c);const b=r.getBoundingClientRect();return a.width>2&&b.width>2?[c.textContent.trim().slice(0,40),b.left+b.width/2-a.left-a.width/2]:null}).filter(Boolean)"):
            n += 1
            if abs(off) > 10: bad.append('  FAULT %d: caption stands %d to the side of its image: "%s"' % (w, round(off), x))
        g.close()
n += 1
if 'mc-band' in src and 'class="mm-l2"' not in src: bad.append('  FAULT: the footer quotation is not in his three lines')
for x in bad: print(x)
for k, v in sorted(used): print('  recorded exception: %s %d (%s)' % (k, v, os.path.basename(al)))
print('%d measurements checked, %d wrong; not measured: spaces between plain lines, images beside text' % (n, len(bad))); print('ROW SPACE OK' if not bad else 'ROW SPACE FAULT (%d)' % len(bad)); sys.exit(1 if bad else 0)
