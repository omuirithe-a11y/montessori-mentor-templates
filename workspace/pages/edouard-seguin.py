# 7.9 Édouard Séguin - page settings (28 Dec 2026), Education template
# Word: Drive 1bvPenRGuJm3p0SIzqJaJb6uV62Su5aZ6 (19764b25..., his update of 29 Dec 07:45); PDF 1aktB7dhHIpq4Oz0KBUWDUJDEWCOe7fBP (7b0128b9...)
import re, copy
TITLE_LINES = ('Édouard Séguin', 'Pioneer of Special Education')   # his pattern, 25 Dec 21:50
CAPTIONS_FROM_WORD = True
KEEP_DIVIDERS = True   # built while dividers above red names were a rule (removed 28 Dec 21:54): this page keeps them

# (old, new, how many times): typos corrected (owner 27 Oct: correct all typos). Run after the curly marks
FIX = [
 ('a classmate of Jean Marc Itard', 'a classmate of Jean-Marc Itard', 1),
 ('cognitive abilities and integrate into society', 'cognitive abilities and integrate them into society', 1),
 ('Seguin’s work began', 'Séguin’s work began', 1), ('Seguin pioneered the concept', 'Séguin pioneered the concept', 1),
 ('stage which each child was at', 'stage which each child is at', 1), ('acquire vocational skills and acquire a measure', 'acquire vocational skills and a measure', 1),
 ('explicitly give it. title', 'explicitly give it a title', 1), ('her “greatest teacher:”', 'her “greatest teacher”:', 1),
 ('our schools.“', 'our schools.”', 1), ('One is that -in presenting', 'One is that in presenting', 1),
 ('daily life -the spade, wheelbarrow, hammer- to', 'daily life - the spade, wheelbarrow, hammer - to', 1), ('a method which -contrary to what was done in the schools- led', 'a method which - contrary to what was done in the schools - led', 1),
 ('The American Association of Intellectual', 'The American Association on Intellectual', 1), ('biography of Seguin, covering', 'biography of Séguin, covering', 1), ('documents about Seguin, offering', 'documents about Séguin, offering', 1),
 ('on Seguin’s attempt', 'on Séguin’s attempt', 1), ('., ', '. ', 1),
 ('““If the idiot', '“If the idiot', 1), ('Concerning Idiocy,’ p. 13', 'Concerning Idiocy, p. 13', 1),   # 29 Dec, his new file
 # 29 Dec 09:39 "correct those three sources"
 ('Idiocy and Its Treatment by the Physiological Method, p. 203. (1846)', 'Traitement moral, hygiène et éducation des idiots, p. 203. (1846)', 1),
 ('New Facts and Remarks Concerning Idiocy, pp. 74-75. (1866)', 'Idiocy: and its Treatment by the Physiological Method, pp. 74-75. (1866)', 1),
 ('New Facts and Remarks Concerning Idiocy, p. 502. (1846)', 'Traitement moral, hygiène et éducation des idiots, p. 502. (1846)', 1),
 # his answers of 28 Dec 19:06 ("1 to 4 yes"), not yet in his Word file
 ('when in 1862 he received', 'when in 1861 he received', 1), ('For the remaining thirty years of his life he worked', 'For the thirty years he lived in America he worked', 1),
]
def LINK(u):
    if u.startswith('H'): return 'https://commons.wikimedia.org/wiki/File:H%C3%B4pital_Royal_de_Bic%C3%AAtre,_Paris;_panoramic_view_with_gardens_Wellcome_L0003004.jpg'   # Word held the title of the file in place of its address
    if 'themontessorian.com.au/theorists' in u: return 'https://web.archive.org/web/20260209212619/https://themontessorian.com.au/theorists-that-influenced-montessoris-work/'   # 29 Dec 09:49 "link that entry to the Internet Archive copy": the blog's site is suspended
    return u


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    F = lambda h: list(BeautifulSoup(h, 'html.parser').contents)
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ').replace('–', '-')).strip()
    def one(sel, start, root=main, k=1):
        x = [p for p in root.select(sel) if T(p).startswith(start)]; assert len(x) == k, (start, len(x)); return x[0]
    def fill(e, h):
        e.clear()
        for c in F(h): e.append(c)
    def sec(name):
        x = [h.find_parent('section') for h in main.select('h2') if T(h) == name]; assert len(x) == 1, (name, len(x)); return x[0]
    def before(e, *cl):   # a beige line
        g = F('<p class="mm-gl"> </p>')[0]; e.insert_before(g)
    for a in main.select('a[href]'): a['href'] = LINK(a['href'])
    for a in main.select('a.mm-nou'): a['class'] = [c for c in a['class'] if c != 'mm-nou']
    for x in main.select('span.mm-wcol'):
        m = re.search(r'(EE0000|0432FF)', x.get('style', ''), re.I)
        if m: x['class'] = ['mm-hc-' + m[1].upper()]; del x['style']
    for x in main.select('a > span.mm-wcol'): x.unwrap()
    for r in main.select('.mm-row'):   # as he set it on 7.6, 28 Dec 07:55: the rows of 3 or 4
        k = len(r.select('img'))
        if k == 1: r['class'] = r['class'] + ['mm-single']   # centred in Word
        if k in (3, 4): r['class'] = r['class'] + ['mm-gap%d' % k]
    main.smooth()
    for bl in main.select('p,h2,li,figcaption,cite'):   # curly marks everywhere
        if bl.find(['p', 'cite']) is not None: continue
        prev = ' '
        for t in list(bl.find_all(string=True)):
            v = str(t).replace('\u00a0', ' '); o = ''
            for c in v:
                if c in '\'"':
                    op = prev in ' (\u2018\u201c[-' or prev.isspace(); c = {'"': '\u201c\u201d', "'": '\u2018\u2019'}[c][0 if op else 1]
                o += c; prev = c
            if o != str(t): t.replace_with(o)
    def entry(start, root=main, k=1, i=0, title_end=None):
        x = [p for p in root.select('p,h2') if T(p).startswith(start)]; assert len(x) == k, (start, len(x)); p = x[i]
        if p.name == 'h2':
            p.name = 'p'; bl = 'mm-hc-0432FF' in p.get('class', [])
            if bl:
                sp = s.new_tag('span', attrs={'class': 'mm-hc-0432FF'})
                for c in list(p.contents): sp.append(c.extract())
                p.append(sp)
        for z in ('style', 'data-tabx'): p.attrs.pop(z, None)
        us = [a for a in p.select('a') if T(a) == 'PDF']; hs = [a['href'] for a in us]
        for a in us: a.extract()
        for e in p.select('.mm-lab,.mm-t'):
            if not T(e): e.decompose()
        for e in p.select('.mm-hc-0432FF'):
            if not T(e): e.decompose()
        for z in p.find_all('br'): z.decompose()
        ts = [t for t in p.find_all(string=True) if t.strip()]; ts[-1].replace_with(ts[-1].rstrip()); ts[0].replace_with(ts[0].lstrip()) if len(ts) > 1 else None
        for t in list(p.find_all(string=True)):
            if not t.strip() and t.next_sibling is None and t.parent is p: t.extract()
        p['class'] = ['mm-rt'] + (['mm-pdfend'] if hs else [])
        if hs:
            t = [t for t in p.find_all(string=True) if t.strip()][-1]; m = re.match(r'^(.*?)(\S+)$', str(t), re.S); word = NavigableString(m[2])
            node, w = t.parent, word
            while node is not p:
                c = s.new_tag(node.name, attrs={k_: (list(v) if isinstance(v, list) else v) for k_, v in node.attrs.items()}); c.append(w); w = c; node = node.parent
            t.replace_with(m[1]); bj = s.new_tag('span', attrs={'class': 'mm-bj'}); bj.append(w)
            for u in hs: bj.append(s.new_tag('a', attrs={'class': 'pdf', 'href': u, 'rel': 'noopener', 'target': '_blank'})); bj.contents[-1].string = 'PDF'
            bj.append(s.new_tag('span', attrs={'class': 'mm-e'}))   # as on 7.6: keeps the template's column script off the badges
            p.append(bj)
        return p
    sec('Death and Burial').h2['class'] = ['mm-hc-EE0000']   # Word's other red (FF0000)
    # 29 Dec: this quotation is upright in Word and its source a dash list there; it is a quotation as all the others
    p = one('p', '“The right of all to education'); u = p.find_next_sibling('ul'); assert T(u).startswith('Idiocy: and its')
    q = F('<blockquote class="pullquote"><p></p><cite></cite></blockquote>')[0]; q.p.string = T(p); q.cite.string = '- ' + T(u); u.decompose(); p.replace_with(q)
    # ---- the sources of the quotations: one space, the date in brackets
    for c in main.select('cite'):
        for e in c.select('.mm-t'): e.replace_with(' ')
        c.smooth()
        t = [x for x in c.find_all(string=True) if x.strip()][-1]; y = re.sub(r'[\s.]*\(?(1[89]\d\d)\)?\s*$', r'. (\1)', str(t)); t.replace_with(y.replace('?.', '?'))
    c = [x for x in main.select('cite') if 'Origin Of The' in T(x)][0]; fill(c, '- Origin Of The Treatment And Training Of Idiots. (1856)')
    # ---- Death and Burial: the quotation's closing marks
    p = one('p', '“On October 31st'); em = p.em; em.string = 'In Memory of Edouard Seguin, M.D. Being remarks made by his friends at the funeral service held October 31, 1880'; em.insert_after('’.”')
    entry('“On October 31st'); p['class'] = [c for c in p['class'] if c != 'mm-rt'] ; p['class'] = ['mm-pdfend', 'mm-just']
    # ---- books
    for st, y in (('Idiocy: And Its', '1866'), ('New Facts and Remarks', '1870')):   # the dates: his answer of 28 Dec 19:06
        p = [x for x in sec('Edouard Séguin').select('p') if T(x).startswith(st)][0]; u = p.select_one('a.pdf')['href']; ti = T(p.em); ti = re.sub(r'\s*18\d\d$', '', ti)
        fill(p, '<em>%s</em>. (%s)<a href="%s">PDF</a>' % (ti, y, u)); entry(st, sec('Edouard Séguin'))
    p = one('p', 'Origin Of The Treatment'); a = p.a.extract(); fill(p, ''); p.append(a); p.append('. (1856)'); p['class'] = ['mm-rt']
    for st in ('The Life of Edouard', 'Edouard Seguin: His Life'): one('p', st)['class'] = ['mm-rt']
    # Word sets Rita Kramer's words apart as an entry of their own: a divider, as between the red names (28 Dec 10:52)
    before(one('p', 'Montessori’s biographer says'))
    c = [x for x in main.select('cite') if 'Rita Kramer' in T(x)][0]; fill(c, '- <em>Maria Montessori</em>, by Rita Kramer, p.91/92.')
    c = [x for x in main.select('cite') if 'Discovery of the Child' in T(x)][0]; fill(c, '- <em>The Discovery of the Child</em>, p.157.')
    c = [x for x in main.select('cite') if 'Scientific Pedagogy' in T(x)][0]; fill(c, '- <em>The Montessori Method, or Scientific Pedagogy as Applied to Child Education</em>. (1912)')
    # ---- Resources: titles in blue
    p = one('p', '‘How to Tell'); x = p.span; x.string = T(x).rstrip(','); x.insert_after(', ')
    p = one('p', 'The Hôpital Bicêtre'); x = p.span; x.string = T(x).rstrip(','); x.insert_after(', ')
    p = one('p', 'Edouard Seguin - A Pioneer'); x = p.span; x.string = T(x); x.insert_after(', '); p.append('.')
    for st in ('Édouard Séguin - The original', 'Hôpital Royal'):
        x = one('p', st).span; x.string = re.sub(r'\s*-$', '', T(x)); x.insert_after(' - ')
    for st in ('‘How to Tell', 'The Hôpital Bicêtre', 'Edouard Seguin - A Pioneer', 'Influences on Montessori'): one('p', st)['data-above'] = '50'   # no dividers in this section: 50 (28 Dec 11:36)
    p = one('p', 'Édouard Séguin - The original'); assert not T(p).endswith('.'); p.append('.')
    sec('Edouard Séguin').h2.string = 'Édouard Séguin'
    on = False
    for h in main.select('h2'):
        if T(h).startswith('Resources'): on = True
        if on and 'mm-hc-EE0000' in h.get('class', []): h['class'] = h['class'] + ['mm-noline']
    main.smooth()
    for c in main.select('cite'):
        for y in list(c.find_all(string=True)): y.replace_with(re.sub(r'\s+', ' ', str(y)))
    bad = []
    for o, w, k in FIX:
        n = 0
        for t in list(main.find_all(string=True)):
            if t.parent.name != 'script' and o in t: n += t.count(o); t.replace_with(t.replace(o, w))
        if n != k: bad.append((o, n))
    assert not bad, bad


# an entry with its badges, and the rows of 3 or 4, as on 7.6
_E = 'html body main p.mm-pdfend'
_B = 'html:not(#mm-q):not(#mm-r):not(#mm-s):not(#mm-t):not(#mm-u) body main '
CSS = ('%s{text-align:left !important}%s .mm-bj{white-space:nowrap}%s a.pdf{display:inline-block;vertical-align:.12em;font-family:var(--sans,sans-serif);font-size:11px;font-weight:400;letter-spacing:.06em;line-height:1;padding:4px 6px;border:1.5px solid #0563C1;border-radius:2px;color:#0563C1 !important;text-decoration:none !important}'
       '%s .mm-bj > a.pdf{margin-left:24px}%s a.pdf:hover{background:#0563C1;color:#fff !important}' % ((_E,) * 5)
       + _B + 'blockquote.mm-mid,' + _B + 'blockquote.mm-mid p{text-align:center !important;text-indent:0 !important}' + _B + 'table td:first-child{white-space:nowrap}' + _B + 'table td.mm-src-end{position:relative;padding-right:64px !important}' + _B + 'table td.mm-src-end a{position:absolute;right:0;bottom:auto}'
       + '@media (min-width:641px){' + _B + 'section > ul{padding-left:54px !important}' + _B + 'section > ul > li::before{left:-30px !important}}'   # dash lists: 24, dash, 24, word (21 Oct)
       + '@media (max-width:640px){' + _B + '.mm-float figure.ph{width:fit-content !important;flex:0 0 auto !important}}'   # a caption stands under the middle of its image, phones too (26 Dec)
       + 'html body main p.mm-rt{text-align:left !important}' + _B + 'p:is(.mm-src,.mm-hanglab){text-align:left !important}' + _B + 'a.mm-url{overflow-wrap:anywhere}' + _B + 'p.mm-pdfend .mm-e{display:inline-block;width:0}' + _B + 'p.mm-src .mm-lab{display:inline-block !important;min-width:150px !important}')
_R = _B.replace('body main', ':not(#mm-v) body main').replace(' :not', ':not')
_g = lambda k: _R + '.mm-row.' + k + ',' + _R + '.mm-row.' + k + ' .mm-imgs'
# 28 Dec 13:15 (preview_gate.py): at tablet width the row of the stamps ran 15 past the edge until a script had fitted it; now it fits from the start
CSS += ('@media (min-width:831px){' + _g('mm-gap3') + '{column-gap:min(57.6px,4.6875vw) !important}}@media (min-width:1200px){' + _g('mm-gap4') + '{column-gap:min(57.6px,4.6875vw) !important}}'
        '@media (min-width:720px) and (max-width:830px){' + _g('mm-gap3') + '{column-gap:24px !important}}'
        + _B + 'section > h2.mm-noline{border-bottom:0 !important}')
CSS += '@media (min-width:641px) and (max-width:830px){' + _g('mm-single') + '{justify-content:center !important;padding-left:0 !important;padding-right:0 !important}}'
CSS += '@media (min-width:641px){' + _R + 'p.mm-pdfend.mm-just{text-align:justify !important}}'   # a paragraph of text that ends in a badge: justified as every other (18 Oct)
CSS += '@media (min-width:720px) and (max-width:830px){' + _R + '.mm-row.mm-gap3 .pim{height:calc((100vw - 82px - 48px)/4.75) !important;width:auto !important}}'   # tablets: the three shrink to fit the column (11 Nov)
