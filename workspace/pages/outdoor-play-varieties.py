# 4.2 Outdoor Play - Varieties - page settings (2 Jan 2027), Essay template with the Resources lists (his "yes", 14:12)
# Word: Drive 1aYK2XzGeIHNE5SaQI1mf8orqhuBI1CZ3 (cb3d9758); PDF 1n0YvCTasfYE9Upao86wMm6-EmkGYMh3- (241045fb), both of 1 Jan
import re
GREYS_TO_INK = True
NO_TOC = True   # Word has no contents list
TITLE_LINES = ('Different Paths to Nature', 'A Comparison of Outdoor Play Options')   # his "yes", 2 Jan 2027 14:14
LABEL_COL = '228px'
KEEP_SPELLING = ['knowledge mobilization']   # quoted words
# typos corrected (27 Oct: correct all typos; listed for him)
TEXT_EDITS = [
 ('each operate with a unique philosophy and methodology and offer a', 'each operates with a unique philosophy and methodology and offers a'),
 ('nylon', 'nylon'),
 ('ropes, tires, pallets', 'ropes, tyres, pallets'),
 ('in the 1980’s and was', 'in the 1980s and was'),
 ('approach to nature education and expanded', 'approach to nature education, and expanded'),
 ('Bridgewater College', 'Bridgwater College'),
]
TEXT_EDITS = [x for x in TEXT_EDITS if x[0] != x[1]]
LEADER = 'https://londonadventureplaygrounds.org.uk/about-adventure-playgrounds/pioneers-of-adventure-play/'   # the same page: the address in Word had lost its first letters


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    B = lambda h: BeautifulSoup(h, 'html.parser').find()
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ')).strip()
    def one(sel, start):
        x = [e for e in main.select(sel) if T(e).startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    assert len(main.find_all('img')) == 38, len(main.find_all('img'))
    L = [a['href'] for a in main.find_all('a', href=True)]; assert len(L) == 40, len(L)
    for x in list(main.find_all(string=True)):   # curly marks throughout
        y = re.sub(r"(^|[\s(])'(?=\w)", '\\1\u2018', str(x)).replace("'", '\u2019').replace(' \u2013 ', ' - ')
        if y != x: x.replace_with(NavigableString(y))
    A = lambda h, t, c='': '<a%s href="%s" rel="noopener" target="_blank">%s</a>' % (c, h.replace('&amp;', '&').replace('&', '&amp;'), t)
    PDF = lambda h: A(h, 'PDF', ' class="pdf"')
    def href(e, k=0): return e.find_all('a', href=True)[k]['href']
    # --- the essay
    p, q = one('p', 'The following brief summary'), one('p', 'Young Children')   # one sentence over two lines, as in Word; its two PDFs
    p['class'] = ['mm-pdfline', 'mm-first']; h1, h2 = href(q), href(q, 1)
    p.append(B('<br/>')); p.append(B('<span class="mm-hc-0432FF"><em>Young Children\u2019s Relationship with Nature - Its Importance to Children\u2019s</em></span>')); p.append(' ')
    p.append(B('<span class="mm-bj" style="white-space:nowrap"><span class="mm-hc-0432FF"><em>Development.</em></span>%s%s</span>' % (PDF(h1), PDF(h2)))); q.decompose()
    for k, sec in enumerate([x for x in main.find_all('section') if x.find('h2') and T(x.find('h2')) == 'Key Characteristics']):   # the lists of names and descriptions: one line apart, the third set wider, as in Word
        sec['id'] = ('natural-playground', 'junk-playground', 'forest-school')[k] + '-key-characteristics'
        ls = sec.find_all('p', class_='mm-hanglab'); assert len(ls) == 4, len(ls)
        d = B('<div class="mm-labs%s"></div>' % (' mm-wide' if k == 2 else '')); ls[0].insert_before(d)
        for x in ls:
            lab = x.find('span', class_='mm-lab'); n = T(lab); x['class'] = ['mm-hanglab']; lab.clear(); lab.append(B('<em>%s</em>' % n))
            for t in x.select('span.mm-t'): (t.parent if t.parent.name == 'em' else t).decompose()
            d.append(x.extract())
    for x in main.find_all('h2', class_='mm-hc-FF0000'): x['class'] = ['mm-hc-EE0000']   # the site has one red
    x = main.find(string=lambda t: 'skrammellegepladser' in t); x.replace_with(NavigableString('skrammellegeplads '))
    b = one('blockquote', '\u201cI am of course employed'); a = b.find('a'); a.extract()
    for x in reversed([x for x in b.find('p').find_all(string=True)]):
        if x.strip(): x.replace_with(NavigableString(x.rstrip())); break
        x.extract()
    b.find('p').append(B('<span class="mm-src1">\u2003%s.</span>' % A(LEADER, 'John Bertelsen, Emdrup\u2019s play leader')))
    b = one('blockquote', '\u201cParish school in Houston'); a = b.find('a'); u = a['href']
    for x in b.select('span.mm-wordrun'): x.decompose()
    a.decompose(); pp = b.find('p')
    for x in reversed([x for x in pp.find_all(string=True)]):
        if x.strip(): x.replace_with(NavigableString(x.rstrip())); break
        x.extract()
    pp.append(B('<span class="mm-src1">\u2003[Article continues %s]</span>' % A(u, 'here')))
    p = one('p', 'From this'); p.replace_with(B('<p class="mm-ends"><span>From this\u2026</span> <span>\u2026 to this.</span></p>'))
    # --- Resources and Research: the Resources layout
    im = {re.search(r'(\d+)-480', i['src'])[1] if re.search(r'(\d+)-480', i.get('src', '')) else i.get('data-name', ''): i for i in main.find_all('img')}
    figs = [f.extract() for f in one('section', 'Outside Play').find_all('figure')]; assert len(figs) == 2
    for f in figs:
        if f.has_attr('style'): del f['style']
    secs = [x for x in main.find_all('section')]; g = next(i for i, x in enumerate(secs) if x.find('h2') and T(x.find('h2')) == 'Resources'); r = next(i for i, x in enumerate(secs) if x.find('h2') and T(x.find('h2')) == 'Research')
    def inner(e): return ''.join(str(c) for c in e.contents).strip()
    def get(start): return one('p', start)
    H = lambda t, x='': '<h3 class="material-name res-src">%s%s</h3>' % (t, x)
    D = lambda h, x='': '<p class="res-desc"%s>%s</p>' % (x, h)
    def I(t, u=None, grp='', gap='', ink=''): return '<div class="res-item"%s%s><span class="res-title">%s%s</span>%s</div>' % (' data-pdf-group="%s"' % grp if grp else '', ' data-gap="%s"' % gap if gap else '', t, '<span class="mm-ink">%s</span>' % ink if ink else '', ' ' + PDF(u) if u else '')
    E = lambda *x: '<div class="res-entry">%s</div>' % ''.join(x)
    def blue(h): return re.sub(r'<span class="mm-hc-0432FF">(.*?)\s*</span>\s*', r'<span class="mm-blue">\1</span> ', h)
    def red(h): return h.replace('mm-hc-EE0000', 'mm-hc-EE0000')
    R = []
    R.append(E(H('Muddy Faces'), D(inner(get('\u2018Outdoor Play, Natural Play')))))
    pb = blue(inner(get('A collection of papers'))).strip(); ital = inner(get('Thinking outside the classroom')).replace(',  <', ', <').replace(',  ', ', ')
    R.append(E(H('The Encyclopaedia on Early Childhood Development (EECD)', PDF(href(get('The Encyclopaedia on Early')))), D(pb), D(ital)))
    ub = get('Outside Play UBC Lab'); ul = href(ub); ub.find('a').decompose(); five = [get(t) for t in ('Movement and Outdoor Activity', 'Benefits Of Outdoor Play', 'Freedom - Tips', 'Play Time', 'Play Space')]
    R.append(E(H('Outside Play'), D('%s <span class="mm-keep">%s</span>' % (blue(inner(ub)).strip(), A(ul, 'Play Resources'))),
               '<div class="mm-sidepair" data-gap="40"><div class="mm-sp-l">%s</div><div class="mm-imgs mm-sp-r">%s</div></div>' % (''.join(I(re.sub(r'\s*PDF$', '', T(x)), href(x), 'a') for x in five), ''.join(str(f) for f in figs))))
    R.append(E(H('Learning through Landscapes'), I('Parents as Partners in Play', href(get('Parents as Partners')), 'a'), D(inner(get('This resource is designed')))))
    R.append(E(H('Get Outside and Play'), D(inner(get('An organi')))))
    R.append(E(H('Department of Human Services'), I('Outdoor Play Guide for Victorian Children\u2019s Services,', href(get('Outdoor Play Guide for')), ink=' in Melbourne, Victoria, Australia')))
    R.append(E(H('Let the Children Play'), D(blue(inner(get('Play Outside!'))))))
    R.append(E(H('Happy Hooligans'), D(inner(get('Outdoor Play Ideas')))))
    c = get('Have a comprehensive'); w, gl = href(c, 1), href(c, 2); ci = inner(c); k = ci.index('Risk Assessment Workbook'); ci = ci[:k].strip()
    R.append(E(H('Outdoor Play Canada'), D(ci), I('', w, 'b', '', 'Risk Assessment Workbook'), I('', gl, 'b', '', 'Outdoor Play Glossary')))
    R.append(E(H('The Froebel Trust'), I('Outdoor Play And Exploration - A Froebelian Approach.', href(get('Outdoor Play And Exploration')), 'b')))
    Q = []
    Q.append(E(H('Children and Nature Network'), D(blue(inner(get('Nature Engagement during'))))))
    hp = get('How Play Streets supports'); hu = href(hp); ht = inner(hp); k = ht.find('\u2018This review'); k = k if k >= 0 else None
    rv = ht[k:] if k else inner(get('\u2018This review is an evaluation'))
    Q.append(E(I('How Play Streets supports the development of physical literacy in children.', hu), D(rv)))
    Q.append(E(I('The Natural Environment as a Playground for Children: The Impact of Outdoor Play Activities in Pre-Primary School Children', href(get('The Natural Environment as a Playground'))), D(inner(get('By Ingunn')))))
    one('h2,h3,p', 'Using Behaviour Mapping')
    Q.append(E(I('Using Behaviour Mapping to Investigate Healthy Outdoor Environments for Children And Families.'), D(inner(get('Robin C. Moore and Nilda')))))   # "PDF" in Word has no link and no free copy was found
    for x in secs[g:]: x.decompose()
    main.append(B('<section class="section" id="resources"><h2 class="mm-hc-00B050">Resources</h2>%s</section>' % ''.join(R)))
    main.append(B('<section class="section" id="research"><h2 class="mm-hc-00B050">Research</h2>%s</section>' % ''.join(Q)))
    t = open('/home/claude/mm/tools/education/title.js', encoding='utf-8').read(); main.append(B('<script id="mm-title-fit"></script>')); main.find('script', id='mm-title-fit').string = t   # the title stays on its two lines, as on the Education pages
    main.smooth(); n = [a['href'] for a in main.find_all('a', href=True)]
    lost = [u for u in L if u not in n and 'dventureplaygrounds' not in u]; assert not lost and len(n) == 40, (lost, len(n)); assert len(main.find_all('img')) == 38


CSS = ('html body main p.mm-pdfline.mm-first{text-align:left !important}html body main p.mm-first a.pdf{margin-left:24px !important}'
       'html body main .mm-labs p{margin:0 !important;padding-top:0 !important;padding-bottom:0 !important}html body main .mm-labs.mm-wide p + p{margin-top:8px !important}'   # 22 between the lines; 30 in the third list, which Word sets wider
       '@media (min-width:641px){html:not(#mm-q) body main #natural-playground-key-characteristics p.mm-hanglab{padding-left:153px !important;text-indent:-153px !important}html:not(#mm-q) body main #natural-playground-key-characteristics .mm-lab{min-width:153px !important}}'
       'html body main .mm-src1,html body main .mm-src1 *{font-style:normal !important}html body main p.mm-ends{display:flex;justify-content:space-between}'
       '@media (min-width:1000px){html body main .mm-sidepair{display:grid;grid-template-columns:auto 1fr;align-items:center}html body main .mm-sp-r{justify-content:center}}'
       'html body main .mm-sp-l .res-item + .res-item{margin-top:18px !important}html body main .mm-sp-r{display:flex !important;flex-wrap:wrap;gap:24px 38.4px;margin:0}html body main .mm-sp-r figure{margin:0 !important;flex:none !important}html body main .mm-sp-r .pim{height:150px !important;width:auto !important}'
       '@media (min-width:641px) and (max-width:675px){html:not(#mm-q):not(#mm-r) body main .mm-float:has(img[src*="025-480"]){float:none !important;margin:0 0 30px !important}html body main .mm-float:has(img[src*="025-480"]) .mm-imgs{justify-content:flex-start}}'   # his rule of 6 Nov: an image stands on its own where the text beside it would be narrower than 200
       '@media (max-width:999px){html body main .mm-sidepair{display:flex;flex-direction:column}html body main .mm-sp-r{order:-1;justify-content:center;margin:0 0 29px !important}}')   # narrower: the two images stand above the five titles, 40 above and below them
