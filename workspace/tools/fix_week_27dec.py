"""fix_week_27dec.py <in> <out>: his words 27 Dec 08:39 "correct all of those" - the eight items that were left without a request of his. <in>/<page>/index.html -> <out>/<page>/index.html"""
import sys, os, re
A, B = sys.argv[1:3]
R = ['english-resources-1', 'english-resources-2', 'english-resources-3', 'english-resources-4', 'english-resources-6', 'the-outdoor-environment', 'the-prepared-environment-resources', 'the-three-hour-cycle-resources', 'the-montessori-materials-sourcing']
Q = ['the-outdoor-environment', 'anji-play', 'the-prepared-environment-resources']
T = {'english-resources-2': ['The Alphabetic Principle: Linking', 'The Alphabetic Principle: From', 'How To Use Systematic Phonics', 'Supporting Your Child', 'Word Reading and Spelling Asse', 'Phonemic Awareness Phonemes', 'The 44 Sounds (Phonemes) of En'],
     'english-resources-4': ['Dialogic Reading - A one-page', 'Dialogic Reading - How to prom', 'Dialogic Reading - a 33-page', 'An Instructors Guide to Dialog', 'Dialogic Reading: Research and', 'Dialogic Reading - Key Concept', 'Dialogic Reading 3-level Frame', 'Instructor Guide to Dialogic R', 'Preschool Language and Literac'],
     'english-resources-5': ['All About the Pink Series'], 'english-resources-6': ['Biological and Psychology Bene', 'What Learning Cursive Does for'],
     'the-montessori-materials-sourcing': ['Early Childhood materials list', 'Elementary materials list', 'Secondary materials list']}
C = {
 # 27 Dec 09:04 "don't align with the red company name, align with the first line of text instead" (was -20.7, level with the name)
 # 27 Dec 09:03 "make all the logos 50 and don't magnify them"
 'the-montessori-materials-sourcing': '@media (max-width:999px){html body main .mm-pink{display:none !important}}@media (min-width:1000px){html body main .mm-pinkrow,html body main .mm-pinkrow + .mm-dots{display:none !important}html body main .mm-float.mm-pink{margin:11px max(0px,calc((100% - 1015px) / 2)) 0 0 !important;padding:0 !important}html body main .mm-float.mm-pink .pim{height:min(150px,calc((100vw - 760px) * .37)) !important}}@media (min-width:641px){html body main .mm-float.mm-cat200{margin:34px max(0px,calc((100% - 486px) / 2)) 0 24px !important;padding:0 !important}html body main#content .mm-float.mm-cat200:has(img) .pim.pim{height:200px !important;max-height:none !important}}@media (min-width:641px){html body main .mm-float.mm-logo,html body main .mm-float.mm-logo:is(.mm-two,.mm-two *){margin-top:11px !important}}html body main .mm-float.mm-logo .pim{height:50px !important;max-height:50px !important;width:auto !important;cursor:default !important;pointer-events:none !important}html body main .mm-float.mm-logo .pim img{cursor:default !important}',
 'the-history-of-education': '@media (min-width:641px){html body .hero h1{font-size:40px !important;font-weight:400 !important}}',
 'active-learning': '@media (min-width:641px){html:not(#mm-u):not(#mm-v) body main ol>li{padding-left:30px !important}}',
 'the-montessori-materials': '@media (min-width:641px){html:not(#mm-u):not(#mm-v) body main ol>li{padding-left:30px !important}}',
 'comenius': '@media (min-width:641px){html:not(#mm-u):not(#mm-v) body main ul{padding-left:54px !important}html:not(#mm-u):not(#mm-v) body main ul li::before{left:-30px !important}}',
 'the-outdoor-environment': '@media (min-width:641px){html body main#content blockquote{padding-top:3px !important}}',
 'biography': '@media (min-width:641px){html body main#content{margin-top:-2px !important}}'}
EDGES = '''<style id="mm-edges-css"></style><script id="mm-edges">(function(){function go(){var st=document.getElementById('mm-edges-css'),out='',id=0;
if(innerWidth>640){var rows=[].slice.call(document.querySelectorAll('main .mm-row')),g=[],G=[];rows.forEach(function(r){g.push(r);var n=r.nextElementSibling;while(n&&n.matches('.mm-dots'))n=n.nextElementSibling;if(!(n&&n.matches('.mm-row'))){G.push(g);g=[]}});
G.forEach(function(g){if(g.length<2)return;var d=g.map(function(r){var p=[].slice.call(r.querySelectorAll('.pim')),s=0;p.forEach(function(x){s+=x.getBoundingClientRect().width});return {r:r,s:s,n:p.length,b:parseFloat(r.style.gap)||38.4}}),C=g[0].parentElement.getBoundingClientRect().width,W=0;
d.forEach(function(x){W=Math.max(W,x.s+(x.n-1)*x.b)});W=Math.min(W,g[0].getBoundingClientRect().width);d.forEach(function(x){x.r.dataset.edge=++id;out+='html body main .mm-row[data-edge="'+id+'"]{column-gap:'+((W-x.s)/(x.n-1)).toFixed(2)+'px !important}'})})}
if(st.textContent!==out)st.textContent=out}var n=0,t=setInterval(function(){go();if(++n>60)clearInterval(t)},300);addEventListener('load',go);addEventListener('resize',function(){[50,400,1200,3000].forEach(function(m){setTimeout(go,m)})})})();</script>'''
# an image that hangs below the last line of its text is raised until its bottom is level with that line, as far as the text above it allows (his words 27 Dec 08:58 "images can't align like this")
LIFT = '''<script id="mm-lift">(function(){var N=NAMES,V={},ST=document.createElement('style');document.head.appendChild(ST);function put(){ST.textContent='@media (min-width:641px){'+N.map(function(k){return 'html body main .mm-float:has(img[src*="'+k+'"]){margin-top:'+(V[k]||0)+'px !important}'}).join('')+'}'}function go(){N.forEach(function(k){var im=document.querySelector('main img[src*="'+k+'"]');if(!im)return;var f=im.closest('.mm-float'),p=f.querySelector('.pim');if(innerWidth<=640||getComputedStyle(f).cssFloat==='none')return;var cur=V[k]||0;
var q=p.getBoundingClientRect(),cv=document.createElement('canvas').getContext('2d'),w=document.createTreeWalker(document.querySelector('main'),4),n,lb=-1e9,ab=-1e9;while(n=w.nextNode()){var e=n.parentElement;if(!n.data.trim()||e.closest('figure,script,style,.toc,a.pdf'))continue;var r=document.createRange(),s=getComputedStyle(e);r.selectNodeContents(n);cv.font=s.fontWeight+' '+s.fontSize+' '+s.fontFamily;var d=cv.measureText('H').fontBoundingBoxDescent;
[].forEach.call(r.getClientRects(),function(z){if(z.width<2)return;if(f.closest('.res-entry').contains(e)){lb=Math.max(lb,z.bottom-d)}if(z.right>q.left-24&&z.left<q.right&&(f.compareDocumentPosition(n)&2))ab=Math.max(ab,z.bottom-d)})}
var up=Math.min(q.bottom-lb,q.top-ab-25);var m=Math.min(0,cur-up);if(lb>-1e8&&Math.abs(m-cur)>1){V[k]=+m.toFixed(1);put()}})}var n=0,t=setInterval(function(){go();if(++n>45)clearInterval(t)},400);addEventListener('load',go);addEventListener('resize',function(){[60,500,1500].forEach(function(m){setTimeout(go,m)})})})();</script>'''
# 27 Dec 09:35 "align the edges of both rows of photos" (the two columns of school images): in each column every pair as wide as the widest; the images keep their height, the space between the two grows
PAIRS = '''<style id="mm-pairs-css"></style><script id="mm-pairs">(function(){function go(){var st=document.getElementById('mm-pairs-css'),out='';if(innerWidth>640){var R=[].filter.call(document.querySelectorAll('main .mm-twocap + .mm-row'),function(r){return r.querySelectorAll('.pim').length===4}).map(function(r){return [].map.call(r.querySelectorAll('.pim'),function(x){return x.getBoundingClientRect().width})});
[0,2].forEach(function(i){var W=Math.max.apply(null,R.map(function(w){return w[i]+w[i+1]}));R.forEach(function(w,k){out+='html body main .mm-row[data-pairs="'+k+'"] figure.ph.ph:nth-of-type('+(i+2)+'){margin-left:'+(W-w[i]-w[i+1]).toFixed(2)+'px !important}'})});
[].filter.call(document.querySelectorAll('main .mm-twocap + .mm-row'),function(r){return r.querySelectorAll('.pim').length===4}).forEach(function(r,k){r.dataset.pairs=k})}if(st.textContent!==out)st.textContent=out}var n=0,t=setInterval(function(){go();if(++n>60)clearInterval(t)},300);addEventListener('load',go);addEventListener('resize',function(){[50,400,1200,3000].forEach(function(m){setTimeout(go,m)})})})();</script>'''
RAISE = [('<div class="mm-float"><div class="mm-imgs"><figure class="ph" style="--h:180;--hp:180"><div class="pim" style="aspect-ratio:1.28571"><img alt="" class="doc-img" data-full="images/010.jpg"', '<div class="mm-float mm-raise0"><div class="mm-imgs"><figure class="ph" style="--h:180;--hp:180"><div class="pim" style="aspect-ratio:1.28571"><img alt="" class="doc-img" data-full="images/010.jpg"'),
 ('<p>In the majority of the Montessori schools', '<p id="mm-raise-p"><span class="mm-raise"><img alt="" class="doc-img" data-full="images/010.jpg" src="images/010-480.jpg"/></span>In the majority of the Montessori schools'),
 ('children who take great pleasure in dusting and cleaning.</p>', """children who take great pleasure in dusting and cleaning.</p><script>(function(){var p=document.getElementById('mm-raise-p'),f=document.querySelector('.mm-raise0');function go(){if(innerWidth>640){if(f.parentNode)f.parentNode.removeChild(f)}else if(!f.parentNode)p.parentNode.insertBefore(f,p)}go();addEventListener('resize',go,true)})();</script>"""),
 ('</head>', """<style id="mm-raise-css">html body main .mm-raise{display:none}@media (min-width:641px){html body main .mm-raise{display:block;float:right;margin:-12px 0 0 32px}html body main .mm-raise img{display:block;height:120px;width:auto;aspect-ratio:1.28571;border-radius:8px;cursor:zoom-in}}</style></head>"""),
 ('</body>', """<script id="mm-raise-js">(function(){function go(){var p=document.getElementById('mm-raise-p'),f=p&&p.querySelector('.mm-raise');if(!f||innerWidth<641)return;var cv=document.createElement('canvas').getContext('2d'),s=getComputedStyle(p);cv.font=s.fontWeight+' '+s.fontSize+' '+s.fontFamily;var m=cv.measureText('H'),r=document.createRange(),L=[];r.setStartAfter(f);r.setEndAfter(p.lastChild);[].forEach.call(r.getClientRects(),function(q){if(q.width>1)L.push((q.top+q.bottom)/2+(m.fontBoundingBoxAscent-m.fontBoundingBoxDescent)/2)});if(!L.length)return;var a=Math.min.apply(null,L)-m.actualBoundingBoxAscent,b=Math.max.apply(null,L),g=f.getBoundingClientRect(),want=Math.min(a,b-g.height),d=want-g.top;if(Math.abs(d)>0.4)f.style.setProperty('margin-top',((parseFloat(getComputedStyle(f).marginTop)||0)+d).toFixed(1)+'px','important');}
var n=0,t=setInterval(function(){go();if(++n>60)clearInterval(t)},300);addEventListener('load',go);addEventListener('resize',function(){[60,500,1500].forEach(function(x){setTimeout(go,x)})})})();</script></body>""")]
HCSPACE = """<style id="mm-hcspace-css">@media (min-width:1000px){html body main section:has(> .mm-hcrow){position:relative}html body main section > .mm-hcrow{position:absolute !important;margin:0 !important;width:max-content !important}html body main section > .mm-hcrow + .mm-hcmark{display:none !important}}</style><script id="mm-hcspace">(function(){function go(){var h=document.querySelector('main .mm-hcrow');if(!h)return;if(innerWidth<1000){h.style.removeProperty('left');h.style.removeProperty('top');return}
var cv=document.createElement('canvas').getContext('2d');function L(e){var o=[],w=document.createTreeWalker(e,4),n;while(n=w.nextNode()){if(!n.data.trim())continue;var s=getComputedStyle(n.parentElement),r=document.createRange();cv.font=s.fontWeight+' '+s.fontSize+' '+s.fontFamily;var m=cv.measureText('H');r.selectNodeContents(n);[].forEach.call(r.getClientRects(),function(q){if(q.width<2)return;var b=(q.top+q.bottom)/2+(m.fontBoundingBoxAscent-m.fontBoundingBoxDescent)/2;o.push({c:b-m.actualBoundingBoxAscent,b:b,r:q.right})})}return o}
var S=h.parentElement,all=h.previousElementSibling,kon=all.previousElementSibling,bou=kon.previousElementSibling,hd=document.getElementById('handwriting-cursive'),B=Math.max.apply(null,L(bou).map(function(x){return x.b})),H=Math.min.apply(null,L(hd).map(function(x){return x.c})),R=Math.max.apply(null,L(kon).concat(L(all)).map(function(x){return x.r})),q=S.getBoundingClientRect(),g=h.getBoundingClientRect(),C=all.getBoundingClientRect().right;
h.style.setProperty('left',(R+(C-R-g.width)/2-q.left).toFixed(1)+'px','important');h.style.setProperty('top',(B+(H-B-g.height)/2-q.top).toFixed(1)+'px','important')}var n=0,t=setInterval(function(){go();if(++n>60)clearInterval(t)},300);addEventListener('load',go);addEventListener('resize',function(){[60,500,1500].forEach(function(m){setTimeout(go,m)})})})();</script>"""
# faults found by the independent agents, 27 Dec: (1) images in rows 150 high (7 Nov) wherever the row then fits, and from 641 to 830 the whole row shrinks to fit instead of swiping (agreed 11 Nov) at 150 or less; (2) a PDF badge 24 from the words before it
ROWS150 = """<style id="mm-r150-css"></style><script id="mm-r150">(function(){function go(){var st=document.getElementById('mm-r150-css'),out='',W=innerWidth;if(W>640){[].forEach.call(document.querySelectorAll('main .mm-row'),function(r,i){var P=[].filter.call(r.querySelectorAll('.pim'),function(x){return x.getBoundingClientRect().width>2});if(P.length<2||r.matches('.mm-pinkrow'))return;
var A=P.map(function(x){var a=getComputedStyle(x).aspectRatio.split('/').map(parseFloat);return a[0]/(a[1]||1)}),S=0;if(A.some(function(a){return !(a>0)}))return;A.forEach(function(a){S+=a});if(W<=830){r.classList.add('mm-fits');['padding-left','padding-right'].forEach(function(k){if(r.style.getPropertyValue(k)&&r.style.getPropertyValue(k)!=='0px')r.style.setProperty(k,'0px','important')})}var C=r.getBoundingClientRect().width,n=P.length,tab=W<=830,g=tab?16:38.4,h=Math.min(150,(C-g*(n-1))/S),now=P[0].getBoundingClientRect().height;
if(tab||(h>now+1)||r.dataset.r150){r.dataset.r150=i;var q='html:not(#mm-1):not(#mm-2):not(#mm-3) body main#content .mm-row[data-r150="'+i+'"]';out+=q+' .pim{height:'+h.toFixed(2)+'px !important;width:auto !important;max-width:none !important;--mh:'+h.toFixed(2)+' !important}'+q+' figure{height:auto !important;flex:none !important;margin-left:0;margin-right:0}';
if(tab)out+=q+','+q+' .mm-imgs{overflow:visible !important;justify-content:center !important;padding-left:0 !important;padding-right:0 !important;scroll-snap-type:none !important}'+q+','+q+' .mm-imgs{gap:16px !important}'+q+' + .mm-dots{display:none !important}'+q+' figure.ph.ph.ph:nth-of-type(n){margin:0 !important}'+q+' figcaption{width:0 !important;min-width:100% !important}'}})}if(st.textContent!==out)st.textContent=out;if(out&&go.o!==out){go.o=out;['__mmTopRun','__mmOrgRun','__mmLetterGaps','__mmAfterLayout'].forEach(function(k){try{window[k]&&window[k]()}catch(e){}})}
if(W>640)[].forEach.call(document.querySelectorAll('main p a.pdf,main .res-item a.pdf,main h3 a.pdf'),function(a){var w=document.createTreeWalker(a.closest('p,.res-item,h3'),4),x,l=null;while((x=w.nextNode())){if(a.contains(x))break;if(x.data.trim()&&!x.parentElement.closest('a.pdf'))l=x;else if(x.parentElement.closest('a.pdf'))l=null}if(!l)return;var k=l.data.replace(/\\s+$/,'').length,u=document.createRange();u.setStart(l,k-1);u.setEnd(l,k);var q=u.getClientRects()[0],b=a.getBoundingClientRect();if(!q||q.bottom<b.top||q.top>b.bottom)return;var d=b.left-q.right;if(d>24.6&&d<31){a.style.setProperty('margin-left',((parseFloat(getComputedStyle(a).marginLeft)||0)-(d-24)).toFixed(2)+'px','important')}})}
var n=0,t=setInterval(function(){go();if(++n>36)clearInterval(t)},330);addEventListener('load',go);addEventListener('resize',function(){[60,500,1500,3000].forEach(function(m){setTimeout(go,m)})})})();</script>"""
def css(p):
    c = C.get(p, '')
    if p in R: c += 'html body main section > h2.mm-hc-00B050,html body main h2.mm-hc-00B050{font-size:18px !important}'
    if p in Q: c += '@media (min-width:641px){html body main#content blockquote,html body main#content blockquote :is(p,cite,span.mm-attr){line-height:32px !important}}@media (max-width:640px){html body main#content blockquote,html body main#content blockquote :is(p,cite,span.mm-attr){line-height:31px !important}}'
    return c
def run(p, s):
    s = re.sub(r'<style id="mm-27dec">.*?</style>', '', s, flags=re.S)
    for t in T.get(p, []):
        hit = []
        for m in re.finditer(r'<div class="res-item[^>]*>', s):
            x = re.sub(r'\s+', ' ', re.sub(r'<[^>]+>', '', s[m.end():m.end() + 900])).replace('’', "'").strip()
            if x.startswith(t): hit.append(m)
        if p == 'english-resources-2' and t.startswith('The 44'): hit = hit[-1:]
        assert len(hit) == 1, (p, t, len(hit)); m = hit[0]
        s = s[:m.start()] + re.sub(r' data-gap="\d+"', '', m.group(0))[:-1] + ' data-gap="40">' + s[m.end():]
    if p == 'biography': assert s.count('pt+60.5-gap') == 1; s = s.replace('pt+60.5-gap', 'pt+39-gap')   # 40 under the hero (was 62)
    if p == 'the-history-of-education':   # dividers 30/30 (were 35/36): this page's script counts from the tails above and adds 6 below
        s, n = re.subn(r'(<p class="mm-gl[^"]*" data-space=")30(">[^<]*</p>(?:<section class="mm-entry"[^>]*>)?<(?:p|div) class="[^"]*" data-space=")30(")', r'\g<1>25\g<2>24\g<3>', s); print('dividers', n)
        a = 'd=30-(top(e)-g'; assert s.count(a) == 1; s = s.replace(a, 'd=24-(top(e)-g')   # two entries with a cover: the same 6
        # 27 Dec 08:53 "move this image up, even if it breaks the line of the text above it, because this gap has to be clsoed": the cover starts beside the entry above
        m = re.search(r'<section class="mm-entry">(<div class="mm-pdfsp mm-edimg mm-edfirst">(?:(?!</section>).)*?</div></div>)(<p class="mm-res" data-space="29"><span[^>]*>Philosophical Foundations)', s, re.S)
        s = s[:m.start()] + m.group(2) + s[m.end():]; b = '<p class="mm-res" data-space="29"><span class="mm-wcol" style="color:#0432FF">An Introduction to Early'; assert s.count(b) == 1
        s = s.replace(b, '<section class="mm-entry">' + m.group(1) + b)
        s = s.replace('</body>', '<script id="mm-cover">(function(){var c=document.querySelector(\'main img[src*="005-480"]\').closest(".mm-edimg"),h=c.parentElement,q=[].filter.call(h.querySelectorAll("p"),function(p){return p.textContent.indexOf("Philosophical Foundations")===0})[0];function go(){if(innerWidth<=640){if(c.nextElementSibling!==q)h.insertBefore(c,q)}else if(h.firstElementChild!==c)h.insertBefore(c,h.firstElementChild)}go();addEventListener("resize",go)})();</script></body>', 1)   # phones: the cover stays above its own book
    if p == 'the-outdoor-environment':
        # 27 Dec 08:45 "delete this photo" (two children at a raised bed, 040)
        s, n = re.subn(r'<figure class="ph"[^>]*>(?:(?!</figure>).)*images/040-480\.jpg(?:(?!</figure>).)*</figure>', '', s, flags=re.S); assert n == 1 and '040' + '.jpg' not in s
        a = '<p>The second school I taught at in Beijing'; assert s.count(a) == 1; s = s.replace(a, a.replace('<p>', '<p data-gap="40">'))
        # 27 Dec 08:44 "in rows of photos like these examples, align the edges": rows that stand directly under each other take the width of the widest, by their gaps
        s = s.replace('</body>', EDGES + '</body>', 1)
    if p == 'the-three-hour-cycle': s = s.replace('</body>', EDGES + '</body>', 1)   # agents 27 Dec 11:40: its own rule for the edges measures before the rows get their height
    if p == 'the-montessori-materials-sourcing':   # 27 Dec 09:01 "Title: change to  Montessori Materials - Sourcing"
        s, n = re.subn(r'(<h1[^>]*>(?:<span[^>]*>)?)The Montessori Materials Sourcing', r'\g<1>Montessori Materials - Sourcing', s); assert n == 1
        # 27 Dec 09:05 "move those two images so they fill that space to the right" (Pink Montessori's two, beside the price list; under 1000 wide there is no such space and they stay below)
        m = re.search(r'<div class="mm-row"><div class="mm-imgs">((?:(?!</div></div>).)*018-480.*?019-480.*?</figure>)</div></div>', s, re.S); fl = '<div class="mm-float mm-two mm-pink mm-fitlines"><div class="mm-imgs">' + m.group(1).replace('--wh:150', '--wh:PINK') + '</div></div>'
        s = s[:m.start()] + m.group(0).replace('class="mm-row"', 'class="mm-row mm-pinkrow"', 1) + s[m.end():]
        b = '<div class="res-entry"><h3 class="material-name res-src"><a href="'; i = s.index('Absorbent Minds Montessori</a></h3>'); j = s.rindex(b, 0, i) + len('<div class="res-entry">'); k = s.index('</h3>', i) + 5; s = s[:k] + fl.replace('PINK', '150') + s[k:]
        a = 'data-gap="none" id="catalogues-of-montessori-materials"'; assert s.count(a) == 1; i = s.index('</h2>', s.index(a)) + 5
        s = s[:i] + '<script>(function(){var h=document.getElementById("catalogues-of-montessori-materials");function g(){h.setAttribute("data-gap",innerWidth>=1000?"60":"none")}g();addEventListener("resize",g,true)})();</script>' + s[i:]
        # 27 Dec 09:06 "centre that image on the space and make it 200" (the old catalogue beside the list of catalogues)
        s, n = re.subn(r'<div class="mm-float">(<div class="mm-imgs"><figure[^>]*><div class="pim"[^>]*><img[^>]*021-480)', r'<div class="mm-float mm-cat200 mm-fitlines">\g<1>', s); assert n == 1
        assert s.count('Chicagoland area') == 1; s = s.replace('Chicagoland area', 'Chicago area')   # 27 Dec 09:02
        s = re.sub(r'<title>The Montessori Materials Sourcing', '<title>Montessori Materials - Sourcing', s)
    if p == 'english-resources-6':   # 27 Dec 10:37 "move those two images so they're centred on that empty space" (right of the entries from Gwendolyn Bounds to All Day Primary; under 1000 wide there is no room beside the text and they stay below)
        assert s.count('<div class="mm-hcrow">') == 1; s = s.replace('</body>', HCSPACE + '</body>', 1)
    if p == 'english-resources-5':   # 27 Dec 09:25 "make all those images 80" (all 19 images beside text)
        # 27 Dec 09:26 "fix the spacing under that bold heading. it's much too big": as between the lines of text
        o = '<strong>30th Anniversary e-Book</strong></p><p class="res-desc" data-gap="41">'; assert s.count(o) == 1; s = s.replace(o, o.replace('41', '25'))
        s = s.replace('</head>', '<style id="mm-img80">@media (min-width:641px){html body main#content .mm-float.mm-float .pim.pim,html body main .mm-float.mm-float .pim.pim.pim{height:80px !important;width:auto !important;max-height:none !important}}</style></head>', 1)
    if p == 'english-resources-2':
        # 27 Dec 09:15 "centre the image on the space." (the languages poster: midway between the text on its left and the column's edge, and between the lines above and below; from 900 wide)
        o = "b=dn.querySelector('h3');var im=f.querySelector('.pim');"; assert s.count(o) == 1
        s = s.replace(o, """W=innerWidth>=900,b=(W&&dn.querySelector('p.res-desc'))||dn.querySelector('h3');var im=f.querySelector('.pim');
f.style.removeProperty('margin-right');if(W){var R=0,c=e.getBoundingClientRect().right;[e,e.nextElementSibling].forEach(function(x){[].forEach.call(x.querySelectorAll('h3,.res-item,p'),function(y){lines(y).forEach(function(q){R=Math.max(R,q.right)})})});
var fr=(c-R-im.getBoundingClientRect().width)/2;if(R&&fr>20)f.style.setProperty('margin-right',fr.toFixed(1)+'px','important')}""")
        # 27 Dec 09:18 "make Phonological Awareness red make Phonemic Awareness green make Phonics orange" (the table's three headings)
        o = '<th>Phonological Awareness</th><th>Phonemic Awareness</th><th>Phonics</th>'; assert s.count(o) == 1; s = s.replace(o, o.replace('<th>Phonological', '<th class="mm-th1">Phonological').replace('<th>Phonemic', '<th class="mm-th2">Phonemic').replace('<th>Phonics', '<th class="mm-th3">Phonics'))
        s = s.replace('</head>', '<style id="mm-th3col">' + ''.join('html body main .mm-table th.mm-th%d{color:%s !important}' % x for x in ((1, '#EE0000'), (2, '#00B050'), (3, '#E46C0A'))) + '</style></head>', 1)
        # 27 Dec 09:19 "repeat those colours when those terms as used as category headings below"
        for o, k in (('<h2 data-gap="65.7">Phonological Awareness</h2>', 'mm-h1c'), ('<h2>Phonemic Awareness</h2>', 'mm-h2c'), ('<h2>Phonics</h2>', 'mm-h3c')): assert s.count(o) == 1; s = s.replace(o, o.replace('<h2', '<h2 class="%s"' % k + ('' if 'data-gap' in o else ' data-gap="40"')))
        s = s.replace('<style id="mm-th3col">', '<style id="mm-th3col">html body main .section h2.mm-h1c{color:#EE0000 !important}html body main .section h2.mm-h2c{color:#00B050 !important}html body main .section h2.mm-h3c{color:#E46C0A !important}', 1)
        # 27 Dec 09:20 "the line spacing seems wrong in this whole section": lists and following paragraphs stood 39 apart, the lines of text 25; now all 25
        i = s.index('Phonological Awareness</h2>'); j = s.index('id="resources"', i); b = s[i:j]
        b = re.sub(r'(</p>\s*)<p(?=[ >])(?![^>]*data-gap)(?!>\s*<strong>)', r'\g<1><p data-gap="25"', b); s = s[:i] + b + s[j:]
        # 27 Dec 09:17 "change the APLC so it's not in red"
        o = '<span class="mm-hc-EE0000">APLC</span> also'; assert s.count(o) == 1; s = s.replace(o, 'APLC also')
    if p == 'the-montessori-materials-resources':   # 27 Dec 09:01 "and change The Montessori Materials Resources to Montessori Materials - Resources"
        s, n = re.subn(r'(<h1[^>]*>(?:<span[^>]*>)?)The Montessori Materials Resources', r'\g<1>Montessori Materials - Resources', s); assert n == 1; s = re.sub(r'<title>The Montessori Materials Resources', '<title>Montessori Materials - Resources', s)
        s, n = re.subn(r'<div class="mm-float">(<div class="mm-imgs"><figure[^>]*><div class="pim"[^>]*><img[^>]*003-480)', r'<div class="mm-float mm-fitlines">\g<1>', s); assert n == 1   # mm-fitlines: the template's script leaves it alone
        a = '<p class="res-desc">By Katrina Myers'; assert s.count(a) == 1; s = s.replace(a, '<p class="res-desc mm-beside003">By Katrina Myers')   # room beside the raised image on tablets
        s = s.replace('</head>', '<style>@media (min-width:641px) and (max-width:1100px){html body main .mm-beside003{padding-right:112px !important}}</style></head>', 1)
        s = s.replace('</body>', LIFT.replace('NAMES', '["003-480"]') + '</body>', 1)
    if p == 'comenius':   # 27 Dec 10:03 "Photo Credits heading in green"
        o = '<h2 class="mm-hc-EE0000">Photo Credits</h2>'; assert s.count(o) == 1; s = s.replace(o, o.replace('EE0000', '00B050'))
    if p == 'the-montessori-materials':   # 27 Dec 10:06 "make it red on this page" (the Table of contents heading)
        # 27 Dec 10:12 "make these one paragraph: ..."
        o = 'the correct place on the shelf.</p><p>And all the while,'; assert s.count(o) == 1; s = s.replace(o, 'the correct place on the shelf. And all the while,')
        # 27 Dec 10:08 "move this photo up so it reduces the space under the quote" (image 010: its bottom level with the last line beside it)
        for o, n in RAISE: assert s.count(o) == 1, o; s = s.replace(o, n)
        s = s.replace('</head>', '<style id="mm-toc-red">html:not(#mm-w):not(#mm-x) body .toc-wrap p.toc-label{color:#EE0000 !important}</style></head>', 1)
    # faults found by the independent agents, 27 Dec 10:45 (checker B)
    if p == 'the-history-of-education':
        s = s.replace('</head>', '<style id="mm-agentB">html body main p.mm-name{font-size:18px !important;padding-bottom:5px !important}@media (min-width:641px){html:not(#mm-1):not(#mm-2) body .mc-band p{font-size:18px !important}}</style></head>', 1)
        assert s.count('data-src-step="61"') >= 2; k = s.index('>Joy A. Palmer'); j = s.rindex('data-src-step="61"', 0, k); s = s[:j] + 'data-src-step="59"' + s[j + 18:]; k = s.index('id="recommended-reading"'); j = s.index('data-src-step="61"', k); s = s[:j] + 'data-src-step="59"' + s[j + 18:]
        assert s.count('data-gap="30" href=') == 3; s = s.replace('data-gap="30" href=', 'data-gap="20.4" href=')
        assert s.count('data-src-step="48"') >= 1; i = s.index('According to <a h'); j = s.rindex('data-src-step="48"', 0, i); assert i - j < 400; s = s[:j] + 'data-src-step="42"' + s[j + 18:]
    if p == 'constructivism':
        i = s.index('Particular importance for the later'); j = s.rindex('<p', 0, i); s = s[:j] + '<p data-p30=""' + s[j + 2:]
        o = "if(res(x)&&res(y)&&x.closest"; assert s.count(o) == 1; s = s.replace(o, "if(y.hasAttribute('data-p30'))return 30;" + o)
    if p == 'the-intellectual-roots-of-the-montessori-method':
        s = s.replace('</head>', '<style id="mm-agentB">@media (min-width:1025px){html body main#content .mm-float:has(img[src*="001-480"]){margin-bottom:-14px !important;padding-bottom:0 !important}}@media (min-width:641px){html:not(#mm-q):not(#mm-r):not(#mm-s) body main .mm-float:has(img[src*="009-480"]) .pim{height:150px !important}}</style></head>', 1)
    if p == 'comenius':
        s = s.replace('</body>', '<script id="mm-li22">(function(){function go(){[].forEach.call(document.querySelectorAll("main ul>li"),function(l){if(parseFloat(getComputedStyle(l).marginTop)<0)l.style.setProperty("margin-top","0px","important")})}var n=0,t=setInterval(function(){go();if(++n>60)clearInterval(t)},300);addEventListener("load",go);addEventListener("resize",function(){[60,500,1500].forEach(function(x){setTimeout(go,x)})})})();</script></body>', 1)
    s = s.replace('</body>', ROWS150 + '</body>', 1)
    if p == 'biography': s = s.replace('</head>', '<style>@media (min-width:641px) and (max-width:1023px){html:not(#mm-1):not(#mm-2) body main .mm-float .pim{height:150px !important}}</style></head>', 1)
    if p == 'the-outdoor-environment':
        s = s.replace('</head>', '<style>@media (min-width:641px){html:not(#mm-1) body main :is(.mm-row,.mm-dots) + .res-entry > h3.material-name:first-child{margin-top:29px !important}}</style></head>', 1)
        o = re.search(r'<span class="res-title">Evidence That Early Childhood Environmental Education Delivers Many Benefits for Young Learners</span> (<a class="pdf".*?</a>)', s); assert o
        s = s.replace(o.group(0), '<span class="res-title">Evidence That Early Childhood Environmental Education Delivers Many Benefits for Young </span><span class="mm-tkeep"><span class="res-title">Learners</span><span class="mm-tsp"> </span>' + o.group(1) + '</span>')
    # checker A, 27 Dec 10:54
    s = s.replace('b=Math.max(b,base+cv.measureText(s[i]).actualBoundingBoxDescent)', "b=Math.max(b,base+cv.measureText('g').actualBoundingBoxDescent)")   # the last line to the footer the same whether or not its last letters have tails
    s = s.replace("e.setAttribute('data-gap','25');e.style.removeProperty('margin-top')", "e.setAttribute('data-gap','22');e.style.removeProperty('margin-top')")
    if p == 'english-resources-2':
        o = '<p class="res-desc"><a href="https://www.csu.edu.au/research/multilingual-speech/speech-acquisition/speech-acq-studies"'; assert s.count(o) == 1; s = s.replace(o, o.replace('class="res-desc"', 'class="res-desc" data-gap="40"'))
        s = s.replace('</head>', '<style>@media (min-width:641px){html:not(#mm-1) body main #mm-spoon{margin-top:11.3px !important}html:not(#mm-1) body main #mm-world{margin-bottom:-45px !important;padding-bottom:0 !important}}</style></head>', 1)
    if p == 'english-resources-4':   # his 22 Dec 19:39 "increase the space before each of those lines": 40, the number above every blue title
        assert s.count('mm-tlist" data-gap="35"') == 9; s = s.replace('mm-tlist" data-gap="35"', 'mm-tlist" data-gap="40"')
    if p == 'english-resources-5':
        assert s.count('as I understand them.<br/>This section <em>') == 1; s = s.replace('as I understand them.<br/>This section <em>', 'as I understand them.</p><p class="res-desc" data-gap="30">This section <em>')
        i = s.rindex('<p', 0, s.index('whatdidwedoallday.blogspot.com/2010/09')); s = s[:i] + s[i:].replace('data-gap="33"', 'data-gap="40"', 1); s = s.replace('data-gap="33"', 'data-gap="30"')
        s = s.replace('</head>', '<style>@media (min-width:641px){html:not(#mm-1) body main :is(.mm-rule2,.mm-rule3) + .res-entry{margin-top:-3px !important}}</style></head>', 1)
    # checker C, 27 Dec 10:58
    s = s.replace('o.push([base-m.actualBoundingBoxAscent,base+m.actualBoundingBoxDescent]);}', 'o.push([base-m.actualBoundingBoxAscent,base]);}')   # dividers are measured from the line of text, as his 40 is; the tails of letters made two scripts disagree by 6
    # second round of agents, 27 Dec 11:40
    if p == 'biography':   # 27 Dec 14:23 "yes": the quotation that is on the live page and not in his Word file
        a = 'Montessori felt differently,</p>'; assert s.count(a) == 1
        s = s.replace(a, 'Montessori felt differently, “I had a strange feeling which made me announce emphatically that here was the opening of an undertaking of which the whole world would one day speak.”</p>')
    # third round, 27 Dec 12:15
    if p in ('biography', 'the-three-hour-cycle'):
        s = s.replace('</head>', '<style>@media (min-width:641px){html:not(#mm-1):not(#mm-2) body main#content p.mm-pdfline{text-align:justify !important}}</style></head>', 1)
    if p == 'the-montessori-materials':
        a = "if(y.matches('h1,h2,h3,h4')&&(txtCol(y)==='rgb(238, 0, 0)'"; assert s.count(a) == 1; s = s.replace(a, "if(x.matches('ol.mm-stage')&&y.matches('ol.mm-stage'))return 22;" + a)
    if p == 'the-outdoor-environment':
        a = '<p class="res-desc"><span class="mm-blue">National</span> <span class="mm-blue">Outdoor</span>'; assert s.count(a) == 1; s = s.replace(a, a.replace('"res-desc"', '"res-desc" data-gap="40"'))
        a = '<div class="res-item"><span class="res-title">Evidence That Early Childhood'; assert s.count(a) == 1; s = s.replace(a, a.replace('"res-item"', '"res-item mm-pdf-inline"'))
    if p == 'the-prepared-environment-resources':
        s = s.replace('</head>', '<style>@media (min-width:641px) and (max-width:1023px){html body main .mm-float:has(figure + figure){position:relative;top:6px}html body main .mm-float .mm-imgs:has(figure + figure){gap:55px !important}}</style></head>', 1)
    if p == 'the-montessori-materials':
        o = "set(li,'margin-top','8px')"; assert s.count(o) == 1; s = s.replace(o, "set(li,'margin-top','0px')")
        s = s.replace('</head>', '<style>html:not(#mm-q):not(#mm-r) body main ol.mm-stage ul.mm-inner > li{margin:0 !important}</style></head>', 1)
        s = s.replace('</head>', '<style>@media (min-width:641px) and (max-width:1023px){html:not(#mm-1):not(#mm-2) body main .mm-float .pim.pim{height:120px !important}}</style></head>', 1)
    if p == 'english-resources-6':
        a = "h.setAttribute('data-gap','25')"; assert s.count(a) == 1; s = s.replace(a, a.replace('25', '22'))
    if p == 'english-resources-4':
        a = '<span class="res-title">Dialogic Reading: Research and Teaching Principles'; assert s.count(a) == 1; s = s.replace(a, a.replace('res-title"', 'res-title" data-nudge="1"'))
        s = s.replace('</head>', '<style>@media (min-width:641px){html body main .res-item:has([data-nudge]) a.pdf{position:relative;left:3.7px}}@media (min-width:641px) and (max-width:1023px){html:not(#mm-1):not(#mm-2) body main .mm-float:has(img[src*="004-480"]) .pim{height:120px !important;width:auto !important}}</style></head>', 1)
    if p == 'the-outdoor-environment':
        s = s.replace('</head>', '<style>@media (min-width:641px){html body main .mm-float:has(img[src*="104-480"]){position:relative;top:4px}}</style></head>', 1)
    if p == 'the-montessori-materials-resources':
        a = "h.setAttribute(\'data-gap\',\'25\')".replace('\\',''); assert s.count(a) == 1, s.count(a); s = s.replace(a, a.replace('25', '22'))
    if p == 'the-montessori-materials-sourcing':
        s = s.replace('</head>', '<style>html body main h2.mm-hc-00B050 ~ .res-entry.mm-g30{margin-top:-3px !important}</style></head>', 1)
        a = "parseFloat(h.getAttribute('data-img-gap')))"; assert s.count(a) == 1; s = s.replace(a, "h.id==='catalogues-of-montessori-materials'?60:" + a)
        s = s.replace('</head>', '<style>@media (min-width:641px){html body main .mm-float:has(img[src*="020-480"]){position:relative;top:4px}}</style></head>', 1)
        for h in ('inventories-of-materials', 'catalogues-of-montessori-materials', 'manufacturers-suppliers-of-materials'):
            i = s.index('id="%s"' % h) if 'id="%s"' % h in s else -1; assert i > 0, h; j = s.index('<div class="res-entry"', i); s = s[:j] + '<div class="res-entry mm-g30"' + s[j+len('<div class="res-entry"'):]
        assert s.count('grid-template-columns:237px auto') == 1; s = s.replace('grid-template-columns:237px auto', 'grid-template-columns:214px auto').replace('html body main .mm-pdfs > a.pdf + a.pdf{margin-left:24px !important}', 'html body main .mm-pdfs > a.pdf + a.pdf{margin-left:20.4px !important}')
    if p == 'active-learning':   # 27 Dec 09:44 "remove the divider above references"
        s, n = re.subn(r'<p class="mm-gl"></p>(</section><section class="section" id="references">)', r'\1', s); assert n == 1
    s = __import__('under30').set30(s)   # 27 Dec 09:44 "make it 30 everywhere"
    s = __import__('lines22').set22(s)   # 27 Dec 10:02 "use 22 everywhere. and 30 between paragraphs"
    if p == 'english-resources-2':   # third round, 27 Dec 12:15: paragraphs of 80 letters or more
        for a in ('Phonics always involves print', 'Phonemic awareness (sounds) must be developed', 'Phonemic awareness is the <em>specific', 'Phonics is teaching what those sounds'):
            o = '<p data-gap="22">' + a; assert s.count(o) == 1, a; s = s.replace(o, '<p data-gap="30">' + a)
    if p == 'biography':   # the signature: in the middle on tablets too
        s = s.replace('</head>', '<style>@media (min-width:641px) and (max-width:830px){html:not(#mm-1):not(#mm-2):not(#mm-3) body main#content .mm-row:has(img[src*="034-"]),html:not(#mm-1):not(#mm-2):not(#mm-3) body main#content .mm-row:has(img[src*="034-"]) .mm-imgs{justify-content:center !important;overflow:visible !important}}</style></head>', 1)
    if p == 'english-resources-3':   # the numbered list: 22 between its lines, 30 above and below
        i = s.index('A few other thoughts:</p><ol>'); j = s.index('</ol>', i); s = s[:i] + s[i:j].replace('</li><li>', '</li><li data-gap="22">').replace('<ol><li>', '<ol><li data-gap="30">') + s[j:]
        s = s.replace('</head>', '<style>@media (min-width:641px){html body main .mm-float:has(img[src*="001-480"]){position:relative;top:4px}}</style></head>', 1)
        a = '<p>That’s what I do anyway'; assert s.count(a) == 1; s = s.replace(a, a.replace('<p>', '<p data-gap="30">'))
    if p == 'the-three-hour-cycle-resources':   # 27 Dec 09:38 "remove Uninterrupted from the title"
        assert s.count('The Uninterrupted Three-Hour Cycle Resources') == 2; s = s.replace('The Uninterrupted Three-Hour Cycle Resources', 'The Three-Hour Cycle Resources')
    if p == 'the-prepared-environment-resources':
        # 27 Dec 09:35 "Hidden Architecture - heading to be in red"
        o = '<div class="res-item"><span class="res-title">Hidden Architecture</span>'; assert s.count(o) == 1; s = s.replace(o, '<div class="res-item" data-gap="50"><span class="res-title mm-hidarch">Hidden Architecture</span>').replace('</head>', '<style>html body main .res-title.mm-hidarch{color:#EE0000 !important}</style></head>', 1)
        s = s.replace('</body>', PAIRS + '</body>', 1)
    # 27 Dec 09:33 "in both templates, set the number as 40 above and 40 below" (table of contents; "always 40"): as in the templates
    k = 'res' if 'id="mm-top-gaps-js"' in s else 'essay'
    if 'class="toc-label"' in s:
        import tempfile, subprocess; d = tempfile.mkdtemp(); open(d + '/a', 'w', encoding='utf-8', newline='').write(s)
        subprocess.check_call([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'toc40.py'), k, d + '/a', d + '/b']); s = open(d + '/b', encoding='utf-8', newline='').read()
    c = css(p); return s.replace('</head>', '<style id="mm-27dec">' + c + '</style></head>', 1) if c else s
if __name__ == '__main__':
    for p in sorted(os.listdir(A)):
        s = open(f'{A}/{p}/index.html', encoding='utf-8', newline='').read()
        if not (True or css(p) or p in T or p == 'the-montessori-materials-resources' or 'class="toc-label"' in s): continue
        s = run(p, s); import menu_current, froebel; s = froebel.fix(menu_current.set_menu(s, p, menu_current.base(open(A + '/the-montessori-materials/index.html', encoding='utf-8').read())), p)   # 27 Dec 13:10 the current menu; Fröbel
        s = s.replace('the-practical-life-curriculum-2', 'the-practical-life-curriculum')   # his words, 27 Dec 16:01
        os.makedirs(f'{B}/{p}', exist_ok=True); open(f'{B}/{p}/index.html', 'w', encoding='utf-8', newline='').write(s); print(p)
