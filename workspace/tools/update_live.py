"""27 Dec 2026, owner 13:10: "add the changes that have been made to the different templates to each of the live pages so they are all up to date. and the menus on each page should be current and open all live pages." usage: update_live.py LIVE_DIR OUT_DIR [page ...] (LIVE_DIR/<page>.html -> OUT_DIR/<page>/index.html)"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import menu_current, lines22, under30, froebel
HERE = os.path.dirname(os.path.abspath(__file__))
TPL = set('books-by-montessori books-of-interest picture-books resources websites'.split())     # built from the present Resources template
RES = set('culture-resources curriculum-scope-and-sequence-resources essential-elements-resources mathematics-resources practical-life-resources sensorial-resources the-role-of-the-adult-resources observations-for-teachers staff school-handbook beginning-of-the-year-for-teachers classroom-management'.split())
OLD, NEW = 'the-practical-life-curriculum-2', 'the-practical-life-curriculum'   # his words, 27 Dec 16:01: there is no -1, so the page is called the-practical-life-curriculum, and every link to it
CARD = {'home', 'play'}
OWN = {'the-english-curriculum', 'the-prepared-environment'}
TOP = ('@media (min-width:641px) and (max-width:830px){html:not(#mm-n1):not(#mm-n2) body main#content .mm-fitrow{overflow:visible !important;padding-left:0 !important;padding-right:0 !important;gap:16px !important;justify-content:center !important}html body main .mm-fitrow + .mm-dots,html body main .mm-nodots + .mm-dots{display:none !important}}' 'html body .hero h1{font-weight:400 !important}html body .mc-band p,html body .mc-band p.mc-by{font-weight:400 !important}@media (min-width:641px){html body .toc-wrap{max-width:1220px;padding-left:var(--gutter,40px) !important;padding-right:var(--gutter,40px) !important}}html:not(#mm-n1) body main#content .mm-albums-c .mm-cbody > p,html:not(#mm-n1) body main#content .mm-albums-c .mm-cbody li{margin-top:0 !important;margin-bottom:0 !important}html:not(#mm-n1):not(#mm-n2) body main#content .mm-albums-c .mm-cbody > .micro-label + p{margin-top:0 !important}html:not(#mm-n1):not(#mm-n2) body main#content .mm-albums-c .mm-cbody > .micro-label{margin-bottom:0 !important}html:not(#mm-n1) body main#content .mm-albums-c .mm-cbody > .micro-label:not(:first-child){margin-top:18px !important;margin-bottom:0 !important}@media (max-width:640px){html body .toc .toc-grid{row-gap:0 !important}}'
       + '@media (min-width:641px){html body .site-foot .site-foot-in{padding-top:17.625px !important;padding-bottom:17.625px !important}}html body .site-name{font-weight:400 !important}html body main a.pdf{white-space:nowrap !important;flex:none !important}html body main .res-item > .res-title{min-width:0 !important;flex:0 1 auto !important}')
BAND = '<p>“I obtained most surprising results through their application, but I must confess that,</p><p><span class="mm-l2">while my efforts showed themselves in the intellectual progress of my pupils, a peculiar form of exhaustion prostrated me.</span><br class="mm-br"> It was as if I gave to them some vital force from within me.”</p><p class="mc-by">- Maria Montessori.</p>'
KEEP = {'why-this-website': {'Lynne Lawrence, Megan Tyne': 22, 'Many Montessori organisations like': 40, 'I can’t help but feel': 40, "I can't help but feel": 40, 'Environments must have the full age range': 22, 'Includes one AMI trained teacher': 22},
        'culture-resources': {'‘This article examines': 22, 'A Child-Directed Music Curriculum': 40, 'Bringing Art to the Elementary Classroom': 40},
        'curriculum-scope-and-sequence-resources': dict.fromkeys(['Many Rivers', 'Magnolia', 'Houston Peace', 'Anchorage', 'OMS', 'Amherst', 'Alexander Graham Bell', 'International School of Billund'], 50),
        'the-culture-curriculum': {'◦': 22, 'Put one flower into': 22},
        'play-varieties-and-characteristics': {'This is the meaning of the wor': 20, 'Antonyms: Labour': 22},
        'the-mathematics-curriculum': {'Exercise 1 - Ask for a rod': 40, 'Exercise 2 - Identify a rod': 40, 'Exercise 2  - Find a Card': 40, 'Exercise 4 - Sensorial Impress': 40, 'Exercise 5 - Subtraction': 40, 'Memorisation of the sequence o': 22, 'A notched red card': 22, 'Sensorial impression of the qu': 22, 'For example Bring me': 22, 'Choose any rod and ask': 22},
        'classroom-management': {'Right:': 30, 'Responsibility:': 22}, 'parent-resources': {'Independence': 22},
        'mathematics-resources': {'For those who prefer to digest': 40}}
EXTRA = {'culture-resources': '@media (min-width:641px) and (max-width:830px){html body main #mm-fit10 .pim{width:150px !important}html body main #mm-fit10{margin:9px 0 12px 24px !important}}',
         'observations-for-teachers': '@media (min-width:641px) and (max-width:830px){html body main .res-item[data-pdf-group]{display:block !important}html body main .res-item[data-pdf-group] > .res-title{display:inline !important}html body main .res-item[data-pdf-group] > .meta{display:contents !important}html body main .res-item[data-pdf-group] a.pdf{display:inline-block !important;margin:0 0 0 24px !important;position:static !important;transform:none !important}}',
         'a-montessori-journey': '',
         'play-varieties-and-characteristics': '@media (min-width:641px){html body main p:not(.mm-ctr):not(.mm-cap){text-align:justify}html:not(#mm-n1):not(#mm-n2) body main#content li{text-align:justify !important}}@media (max-width:640px){html body main p[data-tabs*="Engage in games"]{margin-left:31px !important}}',
         'the-culture-curriculum': '@media (max-width:640px){html body main .mm-twocap span{display:block !important}}',
         'the-practical-life-curriculum-2': 'html body main .mm-pdfin.mm-pdfflow{row-gap:24px !important}html body main .mm-pdfin:has(img[src*="098-480"]),html body main .mm-pdfin:has(img[src*="103-480"]){column-gap:24px !important}',
         'the-montessori-curriculum': '@media (max-width:640px){html body main .mm-cols2 > div + div:has(> ol[start="2"]:first-child){margin-top:-15px !important}}',
         'the-mathematics-curriculum': 'html body main .mm-pdf-r figure.mm-cf > .mm-cap{white-space:normal !important;line-height:20px !important}',
         'the-prepared-environment': '@media (max-width:640px){html body main figure:has(img[src*="020-480"]){margin-top:24px !important}}',
         'the-story-of-san-lorenzo': 'html body main .mm-float figure.ph figcaption{display:block !important;text-align:center !important;width:0 !important;min-width:100% !important;position:static !important;transform:none !important}html body main .mm-cap-two span{display:block !important;text-align:center !important}@media (max-width:830px){html body main .mm-float figure.ph{width:max-content !important;margin-left:auto !important;margin-right:auto !important}}',
         'a-montessori-journey': 'html body main hr.formula-divider{border:0 !important;height:2px !important;background:#D9C9AB !important}',
         'mathematics-resources': '@media (min-width:641px) and (max-width:830px){html body main #mathematics-albums > .mm-fspacer{display:none !important}html body main p.mm-book[data-tabs]{padding-left:228px !important;text-indent:-228px !important}html body main p.mm-book[data-tabs] *{text-indent:0 !important}html:not(#mm-n1):not(#mm-n2) body main#content p[data-tabs*="[0, 228]"]:not(.mm-book){padding-left:228px !important;text-indent:0 !important;text-align:left !important}html:not(#mm-n1):not(#mm-n2) body main#content p[data-tabs*="[0, 228]"]:not(.mm-book) > a:first-child{margin-left:-228px !important}html body main .res-item[data-tabs*="Shape and Space"]{display:flex !important;padding-left:0 !important;flex-wrap:nowrap !important;gap:76px !important;white-space:nowrap}html body main .res-item[data-tabs*="Shape and Space"] *{margin:0 !important;padding:0 !important;min-width:0 !important;width:auto !important;flex:none !important}html body main .res-item[data-tabs*="Shape and Space"] .mm-tabmark{display:none !important}html body main .res-item[data-tabs*="Shape and Space"] > .meta{display:contents !important}html body main .res-item[data-tabs*="Shape and Space"] > .res-title{margin-right:60px !important}}@media (min-width:641px) and (max-width:900px){html body main .mm-tiles{flex-wrap:nowrap !important;gap:16px !important}html body main .mm-tiles img{width:calc((100% - 64px)/5) !important;height:auto !important;aspect-ratio:1}}@media (max-width:830px){html body main .mm-book{text-align:left !important}}'}
def css(k):
    H = 'html:not(#mm-n1):not(#mm-n2):not(#mm-n3):not(#mm-n4):not(#mm-n5) body '
    f = lambda sel, d: ','.join(H + x for x in sel.split('|')) + '{' + d + '}'
    TXT = 'main#content p:not(.mm-gl):not(.mm-cap):not(.mm-twocap)|main#content li|main#content .micro-label|main#content .sub-label|main#content .res-item|main#content .res-title|main#content h3|main#content h2|main#content h4|main#content table td|main#content table th|main#content .ref-label|main#content .ref-desc|main#content .mm-bda|main#content .mm-bda *|main#content .mm-lblrow|main#content #visual-list > div|main#content #visual-list > div *'
    def size(a, b, q, bandl, lab):
        return (f(TXT, 'font-size:%spx !important;line-height:%spx !important' % (a, b)) + f('main#content blockquote|main#content blockquote p|main#content blockquote cite|main#content blockquote span.mm-attr', 'font-size:%spx !important;line-height:%spx !important' % (a, q))
            + f('main#content figcaption|main#content .mm-cap', 'font-size:16px !important') + f('.mc-band p|.mc-band p.mc-by', 'font-size:%spx !important' % a) + f('.site-foot-in|.site-foot-in a|.site-foot-in span', 'font-size:15px !important')
            + f('.toc-wrap .toc-label', 'font-size:%spx !important' % lab) + f('.toc-wrap li|.toc-wrap a', 'font-size:%spx !important' % a))
    return ('<style id="mm-now-css">/* 27 Dec 2026, owner 13:10: the sizes and lines of the templates (18, 22 between lines, 20 in quotations, captions 16, footer 15; 400 unless marked bold) */'
            + '@media (min-width:641px){' + size(18, 34, 32, 40, 20 if k == 'R' else 18) + '}@media (max-width:640px){' + size(17, 33, 31, 36, 19 if k == 'R' else 18) + '}'
            + f('main#content p *:not(a.pdf):not(sup):not(sub):not(.mm-cap)|main#content li *:not(a.pdf):not(sup):not(sub):not(.mm-cap)|main#content .sub-label *|main#content .micro-label *', 'font-size:inherit !important')
            + '@media (min-width:641px){' + f('.hero h1', 'font-size:40px !important') + '}' + TOP
            + f('main#content *:not(strong):not(b):not(td):not(th):not(.ref-label):not(strong *):not(b *):not(.micro-label):not(.micro-label *):not(.lbl-bold):not(.lbl-bold *)|.toc-wrap *|.mc-band *|.hero *', 'font-weight:400 !important') + '</style>')
NAMES = {'marginTop': 'margin-top', 'marginBottom': 'margin-bottom', 'paddingTop': 'padding-top', 'paddingBottom': 'padding-bottom'}
def through(s):
    s = s.replace("setProperty('font-size','20px','important')", "setProperty('font-size',innerWidth>640?'18px':'17px','important')")
    # the older pages' scripts write style.marginTop=... directly, which nothing can stop; the same through setProperty, which mm-now-numbers can refuse
    def one(m):
        e = m.group(2); d = 0
        for c in e:
            d += (c in '([{') - (c in ')]}')
            if d < 0 or (c == ',' and d == 0): return m.group(0)
        return ".style.setProperty('%s',String(%s))%s" % (NAMES[m.group(1)], e.strip(), m.group(3))
    out = []; pos = 0
    for m in re.finditer(r'<script\b[^>]*>(.*?)</script>', s, re.S):
        out.append(s[pos:m.start(1)]); out.append(re.sub(r"\.style\.(marginTop|marginBottom|paddingTop|paddingBottom)\s*=(?!=)\s*([^;\n}]+?)\s*(;|\}|\n)", one, m.group(1))); pos = m.end(1)
    return ''.join(out) + s[pos:]
def update(s, n, BASE):
    s = froebel.fix(menu_current.set_menu(s, n, BASE), n)
    s = s.replace('https://montessoriworld.org/info/Margaret-Homfray.html', 'https://www.montessoriworld.org/about-montessoriworld')   # dead link found 25 Dec (The English Curriculum)
    m = re.search(r'(<(aside|div) class="mc-band">)(.*?)(</\2>)', s, re.S)   # the footer quotation in his three lines (20 Oct), on every page
    ess = open(HERE + '/../../Essay Code Template.html', encoding='utf-8').read()
    if m: s = s[:m.start(3)] + BAND + s[m.end(3):]
    else: s = s.replace('<footer class="site-foot"', '<aside class="mc-band">' + BAND + '</aside><footer class="site-foot"', 1)
    if 'id="mm-band"' not in s: s = s.replace('</head>', re.search(r'<style id="mm-band">.*?</style>', ess, re.S).group(0) + '</head>', 1)
    if ".mc-band .mm-l2'" not in s:
        i = ess.index(".mc-band .mm-l2'"); s = s.replace('</body>', ess[ess.rindex('<script', 0, i):ess.index('</script>', i) + 9] + '</body>', 1)
    if not re.search(r'html body \.mc-band\s*\{background', s) and not re.search(r'(?<![\w.-])\.mc-band\s*\{background', s):   # pages that had no quotation in the footer: its blue band too
        s = s.replace('<style id="mm-band">', '<style>html body .mc-band{background:#1E4D7B !important;padding:40px 40px 30px !important;text-align:center;margin-top:40px !important}html body .mc-band p{max-width:860px;margin:0 auto !important;font-size:18px !important;line-height:40px !important;font-style:italic !important;color:#fff !important;text-align:center !important;text-indent:0 !important;text-wrap:balance}html body .mc-band p.mc-by{margin-top:0 !important;font-style:normal !important;color:#DCE6F0 !important;letter-spacing:.04em}@media (max-width:640px){html body .mc-band{padding:40px 24px 30px !important}html body .mc-band p,html body .mc-band p.mc-by{font-size:17px !important;line-height:38px !important}}.mc-band ~ footer{margin-top:0 !important;border-top:0 !important}</style><style id="mm-band">', 1); print('band css', n)
    if n in CARD: return s.replace('</head>', '<style>' + TOP + '</style></head>', 1)
    s = s.replace('</head>', '<style>' + EXTRA.get(n, '') + '</style></head>', 1) if n in EXTRA else s
    if n == 'a-montessori-journey':   # his word of 27 Dec 15:33: a space between the years and the place
        s, k = re.subn(r'(<div class="sub-label lbl-blue"><span>[^<]*?)\s*</span><span>', r'\1</span> <span>', s); print('years', k)
    if n == 'the-sensorial-curriculum':
        # 27 Dec, 18:38: the old scripts laid the whole page out again whenever some of its 209 images arrived; every image has a fixed box, so nothing needs it
        s = s.replace('<head>', "<head><script>addEventListener('load',function(e){if(e.target&&e.target.tagName==='IMG')e.stopImmediatePropagation();},true);</script>", 1); assert "tagName==='IMG')e.stopImmediate" in s
        k = "function run0(){[].forEach.call(document.querySelectorAll('main [data-gap]')"; assert s.count(k) == 1; s = s.replace(k, k.replace('{', '{return;', 1))   # the older spacing script: mm-now-numbers sets every one of these spaces, so its long search did nothing but hold the page up
        s, k = re.subn(r'<br/>(<strong>Other possible subsets)', r'<br/><span style="display:block;height:18px"></span>\1', s); print('subsets', k)
    if n == 'the-english-curriculum':   # phones: the columns stand under each other, so 40 above the title of the next one
        s = s.replace('</main>', '</main><script>(function(){function f(){[].forEach.call(document.querySelectorAll("main .mm-cols3 > div + div > p:first-child,main .mm-cols2 > div + div > p:first-child"),function(p){if(innerWidth<641)p.setAttribute("data-gap","40");else if(p.__g===undefined){p.__g=p.getAttribute("data-gap");}else if(p.__g===null)p.removeAttribute("data-gap");});}f();addEventListener("resize",f);})();</script>', 1)
    if n == 'the-culture-curriculum':   # a typing error in the first album: 4 The Flower ran 4.1, 3.2, 3.3 ... 3.6
        i = s.index('Flower puzzle') - 60; j = s.index('The flower cabinet', i); b, k = re.subn(r'(<p[^>]*>)3\.([2-6])', r'\g<1>4.\2', s[i:j]); assert k == 5, k; s = s[:i] + b + s[j:]
    if n == 'culture-resources':   # on tablets the image beside The Montessori Approach to Music keeps one size, level with the first line
        i = s.index("function fit(){var f=document.getElementById('mm-fit10')"); j = s.index('window.innerWidth<=640', i); assert j - i < 300; s = s[:j] + 'window.innerWidth<=830' + s[j+22:]
    if n == 'sensorial-resources': s = s.replace('</a><span>Unabridged</span>', '</a> <span style="margin-left:24px">Unabridged</span>', 1)
    if n == 'books-of-interest':   # a book's title and author, then the text about it: lines of one entry (22), however long the title is
        s, k = re.subn(r'(<p class="res-desc)("[^>]*>(?:<a [^>]*>)?<em>(?:(?!</p>).)*?</p>\s*<p class="res-desc)(")', r'\1 mm-tlist\2 mm-tlist\3', s, flags=re.S); print('books', k)
    if n in TPL:   # as on this week's Resources pages: green headings 18, the title 400
        s = s.replace('</head>', '<style id="mm-now-css">html body main section > h2.mm-hc-00B050,html body main h2.mm-hc-00B050{font-size:18px !important}@media (max-width:640px){html body main section > h2.mm-hc-00B050,html body main h2.mm-hc-00B050{font-size:17px !important}}html body .hero h1{font-weight:400 !important}</style></head>', 1)
        import subprocess, tempfile
        a, b = tempfile.mktemp(), tempfile.mktemp(); open(a, 'w', encoding='utf-8', newline='').write(under30.set30(s)); subprocess.run([sys.executable, HERE + '/toc40.py', 'res', a, b], check=True)
        s = lines22.set22(open(b, encoding='utf-8', newline='').read())
        s = s.replace('g>30&&g<46', 'g>30&&g<40').replace('isNaN(g)||g<46', 'isNaN(g)||g<40')   # a 40 he asked for on the page stays (4 Nov 07:06 the authors, 25 Dec 07:40)
        if n == 'books-by-montessori':
            for a, b2 in (('<h2 class="mm-hc-EE0000" data-gap="40">The Montessori Foundation', '<h2 class="mm-hc-EE0000" data-gap="50">The Montessori Foundation'), ('<p>By Silvana', '<p data-gap="40">By Silvana'), ('<p>By Mario M. Montessori, S', '<p data-gap="40">By Mario M. Montessori, S'), ('<p>One of the first things I', '<p data-gap="22">One of the first things I')): assert s.count(a) == 1; s = s.replace(a, b2)
            s, k = re.subn(r'(\((?:1909|1936)\)</span>(?:(?!</div>).)*</div>(?:<div class="mm-float">(?:(?!<p).)*)?\s*<p class="res-desc)(")', r'\1 mm-tlist\2 data-gap="22"', s, flags=re.S); print('titles', k)
            assert s.count('<h2>The Montessori Bibliography Online') == 1; s = s.replace('<h2>The Montessori Bibliography Online', '<h2 data-gap="44.6">The Montessori Bibliography Online')
        if n == 'picture-books':
            pass
        return s
    if n in OWN:   # built from the Essay template with his requests of 12 Nov in its own spacing script: the template's changes themselves, as on this week's essays
        import subprocess, tempfile
        a, b = tempfile.mktemp(), tempfile.mktemp(); open(a, 'w', encoding='utf-8', newline='').write(under30.set30(s)); subprocess.run([sys.executable, HERE + '/toc40.py', 'essay', a, b], check=True)
        s = lines22.set22(open(b, encoding='utf-8', newline='').read())
        return re.sub(r'(<img\b[^>]*?\salt=")[^"]+(")', r'\1\2', s).replace('</head>', '<style>' + TOP + '</style></head>', 1)
    if n == 'the-montessori-curriculum':   # The Blue Series starts under the image of the Pink Series, not over it
        i = s.index('>The Blue Series<', s.index('<main')); j = max(s.rindex('<p ', 0, i), s.rfind('<p>', 0, i), s.rfind('<div ', 0, i)); e = s.index('>', j)
        tag = s[j:e]; s = s[:j] + (tag.replace('class="', 'class="mm-clr ', 1) if 'class="' in tag else tag + ' class="mm-clr"') + s[e:]; s = s.replace('</head>', '<style>@media (min-width:641px){html body main p.mm-clr{clear:left !important}}</style></head>', 1)
    k = 'R' if n in RES else 'E'
    j = open(HERE + '/now_numbers.js', encoding='utf-8').read().replace('@KIND@', k).replace('@KEEP@', __import__('json').dumps(KEEP.get(n, {}), ensure_ascii=False)).replace('@DOWN@', '1' if n == 'the-montessori-curriculum' else '0').replace('@PDFL@', '12' if n in ('why-this-website', 'essential-elements', 'the-practical-life-curriculum-2') else '40' if n == 'the-mathematics-curriculum' else '0').replace('@LONG@', str({'staff': 150}.get(n, 80)))
    if n == 'the-sensorial-curriculum':   # this page's own script centres the images beside their text; two scripts placing them never came to rest
        k = "querySelectorAll('.mm-set,.mm-g2c')"; assert j.count(k) == 1; j = j.replace(k, "querySelectorAll('.mm-g2c')")
    s = through(s)
    s = re.sub(r'(<img\b[^>]*?\salt=")[^"]+(")', r'\1\2', s)   # his rule of 28 and 30 Oct: no image descriptions
    i = s.rindex('</head>'); s = s[:i] + css(k) + s[i:]
    i = s.index('</main>') + 7; return s[:i] + j + s[i:]
if __name__ == '__main__':
    L, O = sys.argv[1:3]; BASE = menu_current.base(open('/home/claude/in27/the-montessori-materials/index.html', encoding='utf-8').read())
    for n in sys.argv[3:] or sorted(x[:-5] for x in os.listdir(L) if x.endswith('.html')):
        if os.path.isdir('/home/claude/out27/' + n): continue
        s = update(open(f'{L}/{n}.html', encoding='utf-8', newline='').read(), n, BASE); s = s.replace(OLD, NEW); n = n.replace(OLD, NEW); os.makedirs(f'{O}/{n}', exist_ok=True); open(f'{O}/{n}/index.html', 'w', encoding='utf-8', newline='').write(s)
    print('done')
