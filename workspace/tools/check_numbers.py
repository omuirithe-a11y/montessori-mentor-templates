#!/usr/bin/env python3
"""check_numbers.py <page index.html> [family] - every number in numbers.txt measured on the page (27 Dec 2026). Prints each fault, then for EVERY line of the list how many places were measured:
a line with 0 places is named, never passed over. Ends NUMBERS OK or NUMBERS FAULT (n)."""
import sys, os, re, collections
from playwright.sync_api import sync_playwright
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
from space_audit import JS
JS = JS.replace('b:b+g.actualBoundingBoxDescent,base', 'b:b,base')
f = sys.argv[1]; f = os.path.join(f, 'index.html') if os.path.isdir(f) else f; page = os.path.basename(os.path.dirname(os.path.abspath(f)))
src = open(f, encoding='utf-8').read(); m = src.split('<main', 1)[1]
EDU = ('active-learning', 'constructivism', 'comenius', 'the-intellectual-roots-of-the-montessori-method', 'the-history-of-education')
fam = sys.argv[2] if len(sys.argv) > 2 else 'resources' if 'res-entry' in m and 'id="mm-education"' not in src else 'education' if page in EDU or 'id="mm-education"' in src else 'essay' if 'data-spacing="table"' in m[:400] else 'resources'
L = {}
for l in open(os.path.join(H, 'numbers.txt'), encoding='utf-8'):
    if l.startswith('#') or l.count('|') < 5: continue
    q = [x.strip() for x in l.split('|')]; L[q[0]] = (q[{'resources': 1, 'essay': 2, 'education': 3}[fam]], q[4])
allow = collections.defaultdict(list); al = os.path.join(H, 'allowed', page + '-measure.txt')
OLD = {'text>row': 'row-above', 'row>text': 'row-below', 'blue>text': 'blue-under', 'divider>text': 'divider-below', 'text>divider': 'divider-above', 'hero>text': 'hero-under'}
if os.path.exists(al):
    for l in open(al, encoding='utf-8'):
        q = [x.strip() for x in l.split('|')]
        if len(q) >= 3 and not l.startswith('#') and q[2]: allow[OLD.get(q[0], q[0])].append((float(q[1]), q[2]))
bad, cnt, used = collections.OrderedDict(), collections.Counter(), {}
def hold(w, k, got, x='', tol=2):
    want = L[k][0]
    if want == '-': return
    cnt[k] += 1
    if isinstance(got, str):
        if got.upper() == want.upper(): return
    else:
        if abs(got - float(want)) <= tol: return
        for v, why in allow[k]:
            if abs(got - v) <= 2: used[(k, v)] = why; return
        got = round(got, 1)
    bad.setdefault((k, str(x)[:46]), []).append('%s at %d' % (got, w))
E2 = r"""()=>{const o={};const cs=e=>getComputedStyle(e),vis=e=>{const q=e.getBoundingClientRect();return q.width>2&&q.height>2&&cs(e).visibility!=='hidden'},cv=document.createElement('canvas').getContext('2d');
const ink=(n,a,b)=>{const r=document.createRange();r.setStart(n,a);r.setEnd(n,b);const q=r.getClientRects()[0];if(!q)return null;const s=cs(n.parentElement);cv.font=s.fontStyle+' '+s.fontWeight+' '+s.fontSize+' '+s.fontFamily;const m=cv.measureText('H');const base=q.top+(q.height-(m.fontBoundingBoxAscent+m.fontBoundingBoxDescent))/2+m.fontBoundingBoxAscent;return {cap:base-m.actualBoundingBoxAscent,base,l:q.left,r:q.right}};
const first=e=>{const w=document.createTreeWalker(e,4);let n;while(n=w.nextNode()){const i=n.data.search(/\S/);if(i>=0&&vis(n.parentElement))return ink(n,i,i+1)}return null};
const last=e=>{const w=document.createTreeWalker(e,4);let n,z=null;while(n=w.nextNode()){if(!n.data.trim()||!vis(n.parentElement))continue;const k=n.data.trimEnd().length;const t=ink(n,k-1,k);if(t&&(!z||t.base>z.base))z=t}return z};
const S=(sel,f)=>[...document.querySelectorAll(sel)].filter(e=>vis(e)&&e.textContent.trim()&&!(f&&!f(e))).map(e=>[parseFloat(cs(e).fontSize),+cs(e).fontWeight,e.textContent.trim().slice(0,40)]);
o.hero=S('.hero h1');o.head=S('main h2,main h3,main .res-title,main p.mm-name');o.text=S('main p,main li',e=>!e.closest('blockquote,.toc,figure')&&!e.matches('.mm-name,.mm-gl'));o.quote=S('main blockquote p,main blockquote');o.cap=S('main figcaption,main .mm-rowcaption');o.band=S('.mc-band p');o.foot=S('.site-foot-in>*,.site-foot a');
const toc=document.querySelector('nav.toc,.toc');o.toc=!!(toc&&vis(toc));if(o.toc){const lab=[...toc.querySelectorAll('*')].find(e=>e.textContent.trim()==='Table of contents'&&!e.children.length);o.tocl=lab?parseFloat(cs(lab).fontSize):null;o.toce=[...toc.querySelectorAll('li a')].filter(vis).map(a=>parseFloat(cs(a).fontSize));o.toct=lab?first(lab).cap:null;const as=[...toc.querySelectorAll('li')].filter(vis).map(a=>last(a)).filter(Boolean);o.tocb=as.length?Math.max(...as.map(z=>z.base)):null}
const he=document.querySelector('.hero');o.herob=he.getBoundingClientRect().bottom;
const pitch=(e)=>{const r=document.createRange();r.selectNodeContents(e);const t=[...new Set([...r.getClientRects()].filter(q=>q.width>4).map(q=>Math.round(q.bottom)))].sort((a,b)=>a-b);const d=t.slice(1).map((v,i)=>v-t[i]).filter(v=>v>14);return d.length?d.sort((a,b)=>a-b)[d.length>>1]:null};
const cap=18*0.65;o.lines=[...document.querySelectorAll('main p')].filter(e=>vis(e)&&!e.closest('blockquote,.toc,figure,table')&&!(e.querySelectorAll('a:not(.pdf)').length>4&&[...e.querySelectorAll('a')].map(a=>a.textContent).join('').replace(/\s/g,'').length>.9*e.textContent.replace(/\s/g,'').length)&&e.textContent.length>260).map(e=>[pitch(e),e.textContent.trim().slice(0,40)]).filter(z=>z[0]);o.ql=[...document.querySelectorAll('main blockquote p,main blockquote:not(:has(p))')].filter(e=>vis(e)&&e.textContent.length>260).map(e=>[pitch(e),e.textContent.trim().slice(0,40)]).filter(z=>z[0]);
const M=document.querySelector('main'),ref=[...M.querySelectorAll('p')].find(e=>vis(e)&&e.textContent.length>80&&!e.closest('blockquote'));const left=ref?ref.getBoundingClientRect().left:0;
o.li=[...M.querySelectorAll('ol>li,ul>li')].filter(e=>vis(e)&&!e.closest('.toc,blockquote')&&!e.parentElement.closest('li')).map(e=>{const z=first(e);return z?[e.parentElement.tagName,z.l-e.parentElement.parentElement.getBoundingClientRect().left,e.textContent.trim().slice(0,30)]:null}).filter(Boolean);
o.beside=[...M.querySelectorAll('.mm-float,.mm-edimg')].filter(e=>cs(e).cssFloat!=='none').map(e=>{const ps=[...e.querySelectorAll('.pim')].filter(vis);if(!ps.length)return null;const t=ps[0].getBoundingClientRect();let best=null;const w=document.createTreeWalker(M,4);let n;while(n=w.nextNode()){if(!n.data.trim()||!vis(n.parentElement)||n.parentElement.closest('figure,script,style,a.pdf'))continue;const r=document.createRange();r.selectNodeContents(n);for(const q of r.getClientRects()){if(q.bottom<t.top-6||q.top>t.top+40||q.width<3||(q.left<t.right&&q.right>t.left))continue;const s=cs(n.parentElement);cv.font=s.fontStyle+' '+s.fontWeight+' '+s.fontSize+' '+s.fontFamily;const m=cv.measureText('H');const c=q.top+(q.height-(m.fontBoundingBoxAscent+m.fontBoundingBoxDescent))/2+m.fontBoundingBoxAscent-m.actualBoundingBoxAscent;if(best===null||Math.abs(c-t.top)<Math.abs(best))best=c-t.top}}return [ps.map(z=>z.getBoundingClientRect().height),best,(e.querySelector('img')||{getAttribute:()=>''}).getAttribute('src')]}).filter(Boolean);
o.rows=[...M.querySelectorAll('.mm-row')].filter(vis).map(r=>{const p=[...r.querySelectorAll('.pim')].filter(vis).map(e=>e.getBoundingClientRect());let n=r.nextElementSibling;while(n&&n.matches('.mm-dots'))n=n.nextElementSibling;return p.length?[Math.max(...p.map(q=>q.height)),Math.min(...p.map(q=>q.height)),p[0].left,p[p.length-1].right,r.parentElement.getBoundingClientRect().width,!!(n&&n.matches('.mm-row')),r.querySelector('img').getAttribute('src')]:null}).filter(Boolean);
const RR=[];{const w=document.createTreeWalker(M,4);let n;while(n=w.nextNode()){if(!n.data.trim()||!vis(n.parentElement)||n.parentElement.closest('a.pdf,script,style'))continue;const k=n.data.trimEnd().length,i=n.data.search(/\S/),r=document.createRange();r.setStart(n,i);r.setEnd(n,k);for(const q of r.getClientRects())if(q.width>1)RR.push([q.right,q.top,q.bottom,n.data.trim().slice(-40)])}}
o.pdf=[...M.querySelectorAll('a.pdf')].filter(vis).map(a=>{const q=a.getBoundingClientRect(),m=(q.top+q.bottom)/2,c=RR.filter(z=>z[1]<m&&z[2]>m&&z[0]<=q.left+1);if([...M.querySelectorAll('a.pdf')].some(b=>{const z=b.getBoundingClientRect();return b!==a&&Math.abs(z.top-q.top)<4&&z.right<=q.left&&!c.some(y=>y[0]>z.right)}))return null;if(!c.length)return [-1,'ALONE ON ITS LINE: '+(a.parentElement.textContent.trim().slice(0,30)),Math.round(q.left)];const b=c.reduce((x,y)=>y[0]>x[0]?y:x);return [q.left-b[0],b[3],Math.round(q.left)]}).filter(Boolean);
o.para=[...M.querySelectorAll('p')].filter(e=>vis(e)&&!e.closest('blockquote,figure,.mm-float,table,li')&&!e.matches('.mm-hanglab,.mm-gl')&&!(e.querySelectorAll('a:not(.pdf)').length>4&&[...e.querySelectorAll('a')].map(a=>a.textContent).join('').replace(/\s/g,'').length>.9*e.textContent.replace(/\s/g,'').length)&&e.textContent.trim().length>=80).map(e=>{const p=e.previousElementSibling;if(!p||!p.matches('p:not(.mm-hanglab):not(.mm-gl)')||!vis(p)||p.textContent.trim().length<80)return null;const a=last(p),b=first(e);return a&&b?[b.cap-a.base,e.textContent.trim().slice(0,40)]:null}).filter(Boolean);
o.div=[...M.querySelectorAll('.beige-rule,.mm-org-rule,.mm-rule2,.mm-rule3,p.mm-gl')].filter(e=>{const q=e.getBoundingClientRect();return q.width>5&&q.height>=1&&!e.textContent.trim()}).map(e=>{const c=e.matches('p.mm-gl')&&getComputedStyle(e,'::before').borderTopStyle==='solid'?getComputedStyle(e,'::before'):cs(e);for(const v of [c.backgroundColor,c.borderTopColor]){const m=v.match(/[\d.]+/g).map(Number);if(m.length<4||m[3]>0){if(v===c.borderTopColor&&parseFloat(c.borderTopWidth)<1)continue;return m.slice(0,3).map(x=>x.toString(16).padStart(2,'0')).join('')}}return 'none'});
o.capt=[...M.querySelectorAll('figure')].filter(f=>f.querySelector('figcaption')&&f.querySelector('.pim')).map(f=>{const a=f.querySelector('.pim').getBoundingClientRect(),c=f.querySelector('figcaption'),r=document.createRange();r.selectNodeContents(c);const b=r.getBoundingClientRect();return a.width>2&&b.width>2?[b.left+b.width/2-a.left-a.width/2,c.textContent.trim().slice(0,40)]:null}).filter(Boolean);
o.line=[...M.querySelectorAll('h2,p.mm-name')].filter(e=>vis(e)&&parseFloat(cs(e).borderBottomWidth)>0).map(e=>[e.getBoundingClientRect().bottom-parseFloat(cs(e).borderBottomWidth)-last(e).base,e.textContent.trim().slice(0,40)]);
const bd=document.querySelector('.mc-band');o.bl=bd?bd.querySelectorAll('.mm-l2').length&&bd.querySelectorAll('p').length?3:0:3;const tx=M.innerText;o.ld=(tx.match(/[\u2013\u2014]/g)||[]).length;o.alt=[...document.images].filter(i=>i.alt).length;
o.just=[...M.querySelectorAll('p')].filter(e=>vis(e)&&e.textContent.length>260&&!e.closest('blockquote,figure,table,.toc')&&!(e.querySelectorAll('a:not(.pdf)').length>4&&[...e.querySelectorAll('a')].map(a=>a.textContent).join('').replace(/\s/g,'').length>.9*e.textContent.replace(/\s/g,'').length)&&cs(e).textAlign!=='justify').map(e=>e.textContent.trim().slice(0,40));return o}"""
T = ('text', 'list')
with sync_playwright() as p:
    b = p.chromium.launch()
    for w in (1440, 1024, 768, 390):
        g = b.new_page(viewport={'width': w, 'height': 900}); g.goto('file://' + os.path.abspath(f)); g.evaluate("()=>document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(5000)
        o = g.evaluate(E2)
        for v, x in o['capt']: hold(w, 'caption-centre', v, x, 10)
        if w == 390: g.close(); continue
        G = g.evaluate(JS)['gaps']
        for s, k in (('hero', 'hero-size'), ('head', 'heading-size'), ('text', 'text-size'), ('quote', 'quote-size'), ('cap', 'caption-size'), ('band', 'band-size'), ('foot', 'footer-size')):
            for z in o[s]:
                hold(w, k, z[0], z[2], .4); hold(w, 'weight', z[1], s + ': ' + z[2], 1)
        if L['no-toc'][0] != '-': hold(w, 'no-toc', 1 if o['toc'] else 0, 'table of contents', 0)
        if o['toc'] and L['toc-label'][0] != '-':
            if o['tocl']: hold(w, 'toc-label', o['tocl'], 'Table of contents', .4)
            for v in o['toce']: hold(w, 'toc-entry', v, 'contents entry', .4)
            if o['toct'] is not None: hold(w, 'toc-above', o['toct'] - o['herob'], 'Table of contents')
        elif G[0][0] == 'hero': hold(w, 'hero-under', G[0][2], G[0][4])
        if o['toc'] and o.get('tocb') and G[0][0] == 'hero' and G[0][1] != 'divider': hold(w, 'toc-under', G[0][2] + o['herob'] - o['tocb'], G[0][4])
        for v, x in o['lines']: hold(w, 'lines', v - 12, x)
        for v, x in o['ql']: hold(w, 'quote-lines', v - 12, x)
        for i, (a, c, v, x, y) in enumerate(G):
            if (a == 'row' and v < -20) or (c == 'row' and i + 1 < len(G) and G[i + 1][2] < -20) or a in ('beside-end', 'hero', 'image'): continue
            t = y or x
            if c == 'quote' and a in T: hold(w, 'quote-above', v, t)
            elif a == 'quote' and c in T: hold(w, 'quote-below', v, t)
            elif c == 'row' and (a in T or a in ('quote', 'title') or a.startswith('head')): hold(w, 'row-above', v, x)
            elif a == 'row' and (c in T or c in ('quote', 'title') or c.startswith('head')): hold(w, 'row-below', v, y)
            elif a == 'row' and c == 'divider': hold(w, 'row-divider', v, x)
            elif c == 'divider' and a != 'row': hold(w, 'divider-above', v, x)
            elif a == 'divider': hold(w, 'divider-below', v, y)
            elif a == 'h2-green': hold(w, 'green-under', v, y)
            elif c == 'h2-green' and a != 'row': hold(w, 'green-above', v, y)
            elif c in ('head-red', 'h2-red'): hold(w, 'red-above', v, y)
            elif c == 'title' and a in T + ('title',): hold(w, 'blue-above', v, y)
            elif c in ('h2-blue', 'head-blue') and a in T + ('quote',): hold(w, 'blue-above', v, y)
            elif a in ('title', 'h2-blue', 'head-blue') and c in T: hold(w, 'blue-under', v, x)
            elif c == 'band': hold(w, 'footer-above', v, x)
            
        for v, x in o['para']: hold(w, 'paragraphs', v, x)
        for v, x in o['line']: hold(w, 'red-line', v, x)
        for hs, lv, x in o['beside']:
            if w >= 1024:
                for h in hs: hold(w, 'beside', h, x)
            if lv is not None: hold(w, 'beside-level', lv, x, 3)
        prev = None
        for hi, lo, l, r, cw, nx, x in o['rows']:
            if hi - lo > 1: hold(w, 'row-height', lo, x + ' not all one height')
            elif r - l < cw - 3 and w >= 1440: hold(w, 'row-height', hi, x)
            else: cnt['row-height'] += 1
            if prev: hold(w, 'edges', max(abs(l - prev[0]), abs(r - prev[1])), x)
            prev = (l, r) if nx else None
        for k, v, x in o['li']: hold(w, 'numbered' if k == 'OL' else 'dash', v, x)
        cols = collections.defaultdict(list)
        for v, x, l in o['pdf']: cols[l].append((v, x))
        for l, z in cols.items():  # labels that stand in one column: the longest title sets the 24
            if len(z) > 1 and min(z)[0] >= 0: z = [min(z)]
            for v, x in z: hold(w, 'pdf', v, x)
        for v in o['div']: hold(w, 'divider-colour', v, 'divider')
        hold(w, 'band-lines', o['bl'], 'footer quotation', 0); hold(w, 'long-dash', o['ld'], 'long dash', 0); hold(w, 'alt', o['alt'], 'alt text', 0)
        if not (fam == 'resources' and w <= 830): hold(w, 'justify', len(o['just']), (o['just'] or [''])[0], 0); g.close()
for (k, x), v in bad.items(): print('  FAULT %-14s should be %s, is %s: "%s"' % (k, L[k][0], ', '.join(v), x))
for (k, v), why in used.items(): print('  his own: %s %g (%s)' % (k, v, why[:90]))
none = [k for k in L if L[k][0] != '-' and not cnt[k]]
print('%s (%s): %d of the %d numbers for this kind of page measured, %d places. Nothing of the kind on this page: %s' % (page, fam, sum(1 for k in L if cnt[k]), sum(1 for k in L if L[k][0] != '-'), sum(cnt.values()), ', '.join(none) or 'none'))
print('NUMBERS OK' if not bad else 'NUMBERS FAULT (%d)' % len(bad)); sys.exit(1 if bad else 0)
