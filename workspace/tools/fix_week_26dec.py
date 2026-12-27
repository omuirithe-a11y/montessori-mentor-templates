#!/usr/bin/env python3
"""fix_week_26dec.py <folder of live pages> <out folder>   (26 Dec 2026, owner 20:19-20:27: correct the pages made this week so that they match his measurements)
Changes the wrong figures themselves; no script is added over the template's.
 rows: data-above 40 -> 35 where text stands above (the template's older script counts from the tails of the letters, 5 lower than its newer one, which counts from the
   bottom of the letters: at 35 both give 40); the space under a row before text 33 -> 40
 first red name under a green line: the 66 meant for the space under the top image is taken off it, so it stands like every other
 english-resources-6: its two images side by side 180 -> 150 high, 40 above and below (were 42 and 69); the text under the first title 66 -> 25 like every other
 phones, english-resources-3 and the-outdoor-environment: under some rows' dots 34-40 where 24-26 stands above: now the same
 english-resources-3: three empty lines under rows (p.mm-gl) made 30 + 30 = 60: now 20 + 20 = 40"""
import sys, re, os
from bs4 import BeautifulSoup
A, B = sys.argv[1:3]
GAP = "<script id=\"mm-first-name-gap\">document.addEventListener('DOMContentLoaded',function(){[].forEach.call(document.querySelectorAll('main h2 + .res-entry > h3[data-gap=\"66\"]'),function(h){h.removeAttribute('data-gap');});});</script>"
def css(t, ph=''): return '<style id="mm-row-space">' + ('@media (min-width:641px){%s}' % t if t else '') + ('@media (max-width:640px){%s}' % ph if ph else '') + '</style>'
P = {'english-resources-6': dict(gap6=1, css='html body main .mm-hcrow figure,html body main .mm-hcrow .pim{height:150px !important;width:auto !important;flex:none !important}html body main .mm-hcrow{margin-top:28px !important;margin-bottom:-27px !important}'),
     'english-resources-1': dict(gap=1), 'english-resources-4': dict(gap=1), 'english-resources-3': dict(rows=1, gl=1, ph='html body main .mm-row:is([data-level="1"],[data-level="4"],[data-level="5"]) + .mm-dots{margin-bottom:-8px !important}'),
     'the-outdoor-environment': dict(rows=1, css='html body main .section > .mm-row{margin-bottom:27px}html body main .section div:not([class]) > .mm-row:first-child{margin-top:28px !important}', ph='html body main .mm-row[data-level="12"] + .mm-dots{margin-bottom:-10px !important}')}
for p, o in P.items():
    s = open(f'{A}/{p}/index.html', encoding='utf-8', newline='').read(); n = {}
    if o.get('rows'):
        d = BeautifulSoup(s, 'html.parser'); R = d.select('main .mm-row[data-above]'); k = []
        for r in R:
            q = r.find_previous_sibling()
            while q is not None and 'mm-float' in (q.get('class') or []): q = q.find_previous_sibling()
            k.append(q is not None and 'mm-row' not in (q.get('class') or []))
        i = -1
        def f(m):
            global i
            i += 1; return m.group(0).replace('data-above="40"', 'data-above="35"') if k[i] else m.group(0)
        s, c = re.subn(r'<div class="mm-row" data-above="40"[^>]*>', f, s); assert c == len(R); n['rows'] = sum(k)
    if o.get('gl'): s, n['empty lines'] = re.subn(r'<p class="mm-gl">', '<p class="mm-gl" data-rule-gap="20">', s)
    if o.get('css') or o.get('ph'): s = s.replace('</head>', css(o.get('css', ''), o.get('ph', '')) + '</head>', 1)
    if o.get('gap'): assert s.count('</body>') == 1; s = s.replace('</body>', GAP + '</body>')
    if o.get('gap6'): assert s.count('</body>') == 1; s = s.replace('</body>', GAP.replace('main h2 + .res-entry > h3[data-gap="66"]', 'main .res-entry > p[data-gap="66"]').replace("h.removeAttribute('data-gap')", "h.setAttribute('data-gap','25')") + '</body>')
    os.makedirs(f'{B}/{p}', exist_ok=True); open(f'{B}/{p}/index.html', 'w', encoding='utf-8', newline='').write(s); print(p, n)
# the-history-of-education: the footer quotation in his three lines (20 Oct), and 40 under the hero (was 33)
p = 'the-history-of-education'; s = open(f'{A}/{p}/index.html', encoding='utf-8', newline='').read()
a = 'but I must confess that, while my efforts showed themselves in the intellectual progress of my pupils, a peculiar form of exhaustion prostrated me.</p><p>It was as if'
assert s.count(a) == 1
s = s.replace(a, 'but I must confess that,</p><p><span class="mm-l2">while my efforts showed themselves in the intellectual progress of my pupils, a peculiar form of exhaustion prostrated me.</span><br class="mm-br"> It was as if')
c = open(f'{A}/comenius/index.html', encoding='utf-8', newline='').read()   # the other pages' own footer style and script
st = re.search(r'<style id="mm-band">.*?</style>', c, re.S).group(0); js = [x for x in re.findall(r'<script[^>]*>.*?</script>', c, re.S) if ".mc-band .mm-l2'" in x]; assert len(js) == 1
s = s.replace('</head>', st + '<style id="mm-hero-space">@media (min-width:641px){html body main > .section:first-child{padding-top:7px}}</style></head>', 1).replace('</body>', js[0] + '</body>')
os.makedirs(f'{B}/{p}', exist_ok=True); open(f'{B}/{p}/index.html', 'w', encoding='utf-8', newline='').write(s); print(p)

# 27 Dec 08:19, his words: "English Resources 3 - add a divider above sourcing objects for the sound game"
f = f'{B}/english-resources-3/index.html'; s = open(f, encoding='utf-8', newline='').read()
a = '<div class="res-entry"><h3 class="material-name res-src">Sourcing objects for The Sound Game</h3>'; assert s.count(a) == 1
open(f, 'w', encoding='utf-8', newline='').write(s.replace(a, '<div class="beige-rule mm-org-rule"></div>' + a))
# 27 Dec 08:22 "increase the spacing above each of these blue names" (the seven shops, 25 -> 40, his figure above blue titles); 08:23 "make this 150"
# (Evolution of the Alphabet, was 120); 08:24 "reduce the space above this image" (the leaf chart: 71 -> 40 below the last line that stands over it)
f = f'{B}/english-resources-3/index.html'; s = open(f, encoding='utf-8', newline='').read()
assert s.count('<p class="res-desc mm-shop">') == 7
s = s.replace('<p class="res-desc mm-shop">', '<p class="res-desc mm-shop" data-gap="40">')
s = s.replace('</head>', '<style id="mm-edits-27dec">@media (min-width:641px){html body main #mm-namc.mm-float .mm-imgs .pim{height:150px !important;max-height:none !important;width:auto !important}}</style></head>', 1)
# the chart keeps its bottom level with the last line (his 24 Dec 08:32); the title and the chart move up together
a = "var gap=textBox(pv)[1]+30-f.querySelector('.pim').getBoundingClientRect().top;"; assert s.count(a) == 1
s = s.replace(a, "var qi=f.querySelector('.pim').getBoundingClientRect(),rp=document.createRange(),pb=0,cc=document.createElement('canvas').getContext('2d'),sp=getComputedStyle(pv);cc.font=sp.fontWeight+' '+sp.fontSize+' '+sp.fontFamily;var ds=cc.measureText('H').fontBoundingBoxDescent;rp.selectNodeContents(pv);[].forEach.call(rp.getClientRects(),function(q){if(q.right>qi.left-24&&q.left<qi.right)pb=Math.max(pb,q.bottom-ds)});var gap=pb+40-qi.top;")
open(f, 'w', encoding='utf-8', newline='').write(s)
# 27 Dec 08:36, his rule: "the number under the blue sub-headings should be the same and between lines of text. unless I have specifically asked for it to be bigger/different": 25 on this page (was 30 nine times, 36, 40)
f = f'{B}/english-resources-3/index.html'; s = open(f, encoding='utf-8', newline='').read()
assert s.count('<p data-gap="30">') == 9; s = s.replace('<p data-gap="30">', '<p data-gap="25">')
for a, b in (('<p>A selection of different lists.</p>', '<p data-gap="25">A selection of different lists.</p>'), ('<p class="res-desc">The following samples come from', '<p class="res-desc" data-gap="25">The following samples come from')):
    assert s.count(a) == 1; s = s.replace(a, b)
open(f, 'w', encoding='utf-8', newline='').write(s)
