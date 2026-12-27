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
 'the-history-of-education': '@media (min-width:641px){html body .hero h1{font-size:40px !important;font-weight:400 !important}}',
 'active-learning': '@media (min-width:641px){html body main ol>li{padding-left:30px !important}}',
 'the-montessori-materials': '@media (min-width:641px){html body main ol>li{padding-left:30px !important}}',
 'comenius': '@media (min-width:641px){html body main ul{padding-left:54px !important}html body main ul li::before{left:-30px !important}}',
 'the-outdoor-environment': '@media (min-width:641px){html body main#content blockquote{padding-top:3px !important}}',
 'biography': '@media (min-width:641px){html body main#content{margin-top:-2px !important}}@media (min-width:831px){html body main#content .section .mm-float .pim{height:120px !important;width:auto !important}}'}
EDGES = '''<style id="mm-edges-css"></style><script id="mm-edges">(function(){function go(){var st=document.getElementById('mm-edges-css'),out='',id=0;
if(innerWidth>640){var rows=[].slice.call(document.querySelectorAll('main .mm-row')),g=[],G=[];rows.forEach(function(r){g.push(r);var n=r.nextElementSibling;while(n&&n.matches('.mm-dots'))n=n.nextElementSibling;if(!(n&&n.matches('.mm-row'))){G.push(g);g=[]}});
G.forEach(function(g){if(g.length<2)return;var d=g.map(function(r){var p=[].slice.call(r.querySelectorAll('.pim')),s=0;p.forEach(function(x){s+=x.getBoundingClientRect().width});return {r:r,s:s,n:p.length,b:parseFloat(r.style.gap)||38.4}}),C=g[0].parentElement.getBoundingClientRect().width,W=0;
d.forEach(function(x){W=Math.max(W,x.s+(x.n-1)*x.b)});W=Math.min(W,C);d.forEach(function(x){x.r.dataset.edge=++id;out+='html body main .mm-row[data-edge="'+id+'"]{column-gap:'+((W-x.s)/(x.n-1)).toFixed(2)+'px !important}'})})}
if(st.textContent!==out)st.textContent=out}var n=0,t=setInterval(function(){go();if(++n>40)clearInterval(t)},300);addEventListener('load',go);addEventListener('resize',function(){[50,400,1200,3000].forEach(function(m){setTimeout(go,m)})})})();</script>'''
def css(p):
    c = C.get(p, '')
    if p in R: c += 'html body main section > h2.mm-hc-00B050,html body main h2.mm-hc-00B050{font-size:18px !important}'
    if p in Q: c += '@media (min-width:641px){html body main#content blockquote,html body main#content blockquote :is(p,cite,span.mm-attr){line-height:32px !important}}@media (max-width:640px){html body main#content blockquote,html body main#content blockquote :is(p,cite,span.mm-attr){line-height:31px !important}}'
    return c
def run(p, s):
    s = re.sub(r'<style id="mm-27dec">.*?</style>', '', s, flags=re.S); s = re.sub(r'<style id="mm-week-26dec">@media \(min-width:831px\)\{[^{}]*\{[^{}]*\}\}', '<style id="mm-week-26dec">', s)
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
    c = css(p); return s.replace('</head>', '<style id="mm-27dec">' + c + '</style></head>', 1) if c else s
if __name__ == '__main__':
    for p in sorted(os.listdir(A)):
        s = open(f'{A}/{p}/index.html', encoding='utf-8', newline='').read()
        if not (css(p) or p in T): continue
        s = run(p, s); os.makedirs(f'{B}/{p}', exist_ok=True); open(f'{B}/{p}/index.html', 'w', encoding='utf-8', newline='').write(s); print(p)
