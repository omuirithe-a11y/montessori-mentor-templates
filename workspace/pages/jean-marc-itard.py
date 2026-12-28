# 7.8 Jean-Marc Itard - page settings (28 Dec 2026), Education template
# Word: Drive 155HuMTU-QFcixBfw0hLRKE1J63XcWUR3 (5e52bfbd...); PDF 1LpUNJg8IZEYMRwoMX0AgVz6vernnkloa (208732f0...)
import re, copy
TITLE_LINES = ('Jean-Marc Itard -', 'The Father of Special Education')   # his pattern, 25 Dec 21:50
CAPTIONS_FROM_WORD = True
FOUR_RULES_OFF = ['dividers']   # the dividers of this page are set below, with his changes of 28 Dec 14:19-14:22
MASK_WHITE = ['image11.png']   # the three portraits and arrows stand on white (his rule, 13, 19 Oct)
KEEP_SPELLING = ['Master of Science Program', 'to generalize her ideas']   # a published title page; inside a quotation

# (old, new, how many times): typos corrected (owner 27 Oct: correct all typos). Run after the curly marks
FIX = [
 ('the child -who became known as Victor of Aveyron- under', 'the child - who became known as Victor of Aveyron - under', 1),
 ('Nevertheless. although', 'Nevertheless, although', 1), ('and tactile stimulation and emphasized', 'and tactile stimulation, and emphasized', 1),
 ('lost sight of her and from July 1811, Victor lived with Madam Guérin', 'lost sight of her, and from July 1811 Victor lived with Madame Guérin', 1),
 ('for the Deaf, where remained until', 'for the Deaf, where he remained until', 1), ('in1828', 'in 1828', 1),
 ('famous Victor -Victor Hugo- between the ages of 10 and 13 lived', 'famous Victor - Victor Hugo - between the ages of 7 and 11, lived', 1), ('is that from 1812 to 1815 another', 'is that from 1809 to 1813 another', 1),   # his "yes", 28 Dec 14:08

 ('Itard’s his work marked', 'Itard’s work marked', 1), ('modern otology -the branch', 'modern otology - the branch', 1), ('diseases of the ear- and', 'diseases of the ear - and', 1),
 ('of pneumothorax and made', 'of pneumothorax, and made', 1), ('Tourettes syndrome', 'Tourette’s syndrome', 1),
 ('English translations e.g., ', 'English translations, e.g. ', 1), ('History Of Methods', 'History of Methods', 1), ('child-cantered', 'child-centred', 1), ('Boy of Averyon', 'Boy of Aveyron', 1),
 (' have a detailed review of this book', ' has a detailed review of this book', 1), ('prince”—he', 'prince” - he', 1), ('gain—or regain—all', 'gain - or regain - all', 1), ('‘dumb’—an', '‘dumb’ - an', 1),
 ('hard-of-hearing National Technical', 'hard-of-hearing, National Technical', 1), ('Institute Of Technology', 'Institute of Technology', 1),
 ('In the section ', 'The section ', 1), (', has a very useful summary', ' has a very useful summary', 1), ('all medically-trained', 'all medically trained', 1),
 ('special needs -physical, mental, and psychological- led', 'special needs - physical, mental, and psychological - led', 1), ('mate- rials', 'materials', 1),
 ('Poetry Centre have a', 'Poetry Center has a', 1), ('Itard’s account of in his book', 'Itard’s account in his book', 1), ('M. Humphrey).', 'M. Humphrey.)', 1),
 ('19th Century painting, Unknown author', '19th-century painting, unknown author', 1), ('Remi-Coudrain', 'Rémi Coudrain', 1), ('in the Place d’Èglise', 'on the Place du Fort', 1), ('Saint Sernin (now', 'Saint-Sernin (now', 1),
 ('included opposite the Adrienne Rich poem above', 'beside the entry on Adrienne Rich’s poem above', 1),   # the poem itself is not on the page
]
def LINK(u):
    if 'intelltheory.com' in u: return 'https://jplucker.org/itard.shtml'   # the old address opens a betting site (seen 28 Dec): the same page at its author's own site
    if 'themontessoriplace.org.uk' in u: return 'https://imontessori.bg/en/prirodata-vav-vazpitanieto/'   # the PDF is gone (404): the same lecture, whole
    if 'monografias.com' in u: return u.split('#')[0]
    if 'tourisme-aveyron.com' in u: return u.split('#')[0]
    if u.startswith('http://eprints.gla'): return u.replace('http:', 'https:')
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
    B, A = sec('Resources - Books'), sec('Resources - Articles, etc.')
    # ---- quotations of several paragraphs: one quotation each, as in Word
    for st, n in (('“Criticism of Itard', 1), ('“Nearly two centuries', 2)):
        q = one('blockquote', st)
        for _ in range(n):
            p = q.find_next_sibling(); assert p.name == 'p' and p.em is not None and T(p.em) == T(p), T(p)[:50]
            h = p.em.decode_contents(); p.decompose(); q.append(F('<p>' + h + '</p>')[0])
    q = one('blockquote', '“When he found'); p = q.p; h = T(p); i = h.index(' - Maria Montessori: A Biography')
    fill(p, h[:i].replace('deaf- mutes', 'deaf-mutes')); q.append(F('<cite>- <em>Maria Montessori: A Biography</em>, by Rita Kramer, p. 88. (1976)</cite>')[0])
    # ---- books: title lines
    p = one('p', 'Maria Montessori, The Montessori Method'); fill(p, '<span class="mm-hc-EE0000">Maria Montessori</span>, <em>The Montessori Method</em>, edited by Gerald Lee Gutek. (2004)')
    p = one('p', 'Harlan Lane'); fill(p, '<span class="mm-hc-EE0000">Harlan Lane</span>, <em>The Wild Boy of Aveyron</em>. (1976)')
    p = one('p', 'Gay, Y.'); fill(p, '<span class="mm-hc-EE0000">Gay, Y.</span>, <em>Jean Itard: The Education of a Child Under Savage Conditions</em>.')
    p = one('p', 'Frith, U.'); fill(p, '<span class="mm-hc-EE0000">Frith, U.</span>, <em>Autism: Explaining the Enigma</em>. (2003)')
    p = one('p', 'An Historical Account'); us = [a['href'] for a in p.select('a')]; assert len(us) == 3
    fill(p, '<em>An Historical Account of the Discovery and Education of a Savage Man</em>. (1801/1806)' + ''.join('<a href="%s">PDF</a>' % u.replace('&', '&amp;') for u in us))
    p = one('p', '‘Nature in Education'); u = p.a['href']; fill(p, '<a href="%s" rel="noopener" target="_blank">‘Nature in Education - A lecture given on 27 March 1913’</a> by Maria Montessori' % u)   # a page now, no longer a PDF
    p = one('p', 'Jean Mark Gaspard'); p.span.string = 'Jean Mark Gaspard Itard 1775-1838'; p.span.insert_after(', ')
    p = one('p', '‘Jean-Marc G. Itard, d’après'); p.em.unwrap()
    p = one('p', '‘Jean Marc Gaspard Itard, Pioneer'); x = p.span; x.string = T(x).rstrip('.'); x.insert_after('. ')
    p = one('p', '‘Jean Itard and his influence'); x = p.span; x.string = T(x); x.insert_after(' ')
    p = one('p', 'An episode of the BBC'); u = p.a['href']; fill(p, 'An episode of the BBC Radio 4 podcast ‘<a href="%s" rel="noopener" target="_blank">Mind Changers</a>’, <em>Case Study: The Wild Boy of Aveyron</em>.' % u)
    p = one('p', 'The case of Victor of Aveyron was')
    p = one('p', 'Editor of ‘The Montessori'); fill(p, 'Editor of <span class="mm-hc-0432FF">‘The Montessori Method - The Origins of an Educational Innovation, Including an Abridged and Annotated Edition of Maria Montessori’s The Montessori Method’</span>, has this to say in his introduction:')
    p = one('p', 'Abstract'); p.u.insert_after(' ')
    for e in p.select('.mm-t'): e.decompose()
    ENTRIES = ['An Historical Account', 'Report on the Progress', 'George Humphrey', 'Harlan Lane', 'Édouard Séguin,', 'Maria Montessori, The', 'Gay, Y.', 'Frith, U.', 'Roger Shattuck,',
               'Feral Child:', 'When Wolves Cry', '‘Nature in Education', 'The Forbidden Experiment -', 'The Child of Nature', 'Looking Into the']
    for st in ENTRIES: entry(st)
    for st in ('Report on the Progress', 'George Humphrey', 'Édouard Séguin,', 'Roger Shattuck,'):   # brackets round the dates of books (28 Dec 11:39)
        p = one('p', st); x = [z for z in p.find_all(string=True) if z.strip()][-1]; y, c = re.subn(r'^\W*((?:18|19|20)\d\d)\W*$', r'. (\1)', str(x)); assert c == 1, (st, repr(x)); x.replace_with(y)
    h = sec('Jean Itard: The first Child and Youth Care Counsellor'); hh = h.h2; pv = h.find_previous_sibling('section'); hh.name = 'p'; hh['class'] = ['mm-rt']; fill(hh, '<span class="mm-hc-0432FF">%s</span>' % T(hh))
    for c in list(h.contents): pv.append(c.extract())
    h.decompose()
    # the statue beside the entry on the poem, as in Word; the poem's title centred, in the same section
    m = sec('Meditations For A Savage Child'); mh = m.h2; mh.name = 'p'; mh['class'] = ['mm-centred']; fill(mh, '<span class="mm-hc-0432FF">Meditations for a Savage Child</span>')
    f = m.select_one('.mm-row'); f['class'] = ['mm-float']; [f.attrs.pop(z, None) for z in ('data-above', 'data-level')]
    ri = one('p', 'The final poem in'); ri.insert_before(f.extract()); pv = ri.find_parent('section')
    for c in list(m.contents): pv.append(c.extract())
    m.decompose()
    # ---- 50 between entries without a divider; a beige line between the red names (28 Dec 10:52, 11:36, 12:17)
    # his words, 28 Dec 14:24: "add dividers between each of the different elements in Resources - Articles, etc." (replaces 14:19-14:22)
    lines = ['George Humphrey', 'Harlan Lane', 'Édouard Séguin,', 'Maria Montessori, The', 'Gay, Y.', 'Frith, U.', 'Roger Shattuck,',
             '‘Jean-Marc Gaspard Itard’', 'Jean Mark Gaspard', 'Feral Child:', 'When Wolves Cry', 'The case of Victor', 'An episode of', '‘Jean-Marc G. Itard', '‘Jean Marc Gaspard Itard, Pi', '‘Jean Itard and his influence',
             'Rita Kramer', '‘Nature in Education', 'The Forbidden Experiment -', 'The Child of Nature', 'Looking Into the', 'Jean Itard: The first']   # and Adrienne Rich, Word's own line
    for st in lines: before(one('p', st))
    for nm in ('A History of Developmental Disabilities', 'Gerald Lee Gutek'): sec(nm).find_previous_sibling('section').append(F('<p class="mm-gl"> </p>')[0])
    one('p', 'Report on the Progress')['data-above'] = '50'
    for st in ('In which she discusses',): one('p', st)
    # his words, 28 Dec 14:18: "Death and Burial - photo = in line with the bottom of the text": 120 high on computers, so that it does not reach the paragraph above
    f = sec('Death and Burial').select_one('.mm-float'); f['class'] = f['class'] + ['mm-tomb', 'mm-endline']   # the template's own class for this (25 Dec, Comenius)
    r = sec('Photo Credits')
    r.h2['class'] = ['mm-hc-00B050']   # his words, 28 Dec 14:20: "Photo Credits - green"
    sec('Resources - Books')['class'] = sec('Resources - Books')['class'] + ['mm-clear']   # its line stood against the image of the tomb
    for a in r.select('a'):
        if T(a).startswith('http'): a['class'] = ['mm-url']; a.find_parent('p')['class'] = ['mm-src']
    on = False
    for h in main.select('h2'):
        if T(h).startswith('Resources'): on = True
        if on and 'mm-hc-EE0000' in h.get('class', []) and T(h) != 'Photo Credits': h['class'] = h['class'] + ['mm-noline']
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
CSS += '@media (min-width:641px) and (max-width:830px){' + _R + '.mm-row.mm-gap5 .pim{height:calc((100vw - 176px)/4.54) !important;width:auto !important}}@media (min-width:831px) and (max-width:959px){' + _R + '.mm-row.mm-gap5 .pim{height:min(150px,calc((81.25vw - 80px)/4.54)) !important;width:auto !important}}'   # tablets: the five fill the column with the wider gap
# his words, 28 Dec 11:57, on Cover, 13, 17 ... in Photo Credits: "i meant between the numbers and the text" (not between the lines): the links 24 from the longest label
# 28 Dec 13:15 (preview_gate.py): at tablet width the row of the stamps ran 15 past the edge until a script had fitted it; now it fits from the start
CSS += ('@media (min-width:831px){' + _g('mm-gap3') + '{column-gap:min(57.6px,4.6875vw) !important}}@media (min-width:1200px){' + _g('mm-gap4') + '{column-gap:min(57.6px,4.6875vw) !important}}'
        '@media (min-width:720px) and (max-width:830px){' + _g('mm-gap3') + '{column-gap:24px !important}}'
        + _B + 'section > h2.mm-noline{border-bottom:0 !important}')
CSS += '@media (min-width:1000px){' + _B + 'section.mm-clear{padding-top:26px !important}}'   # its line stands clear of the image of the tomb
CSS += '@media (min-width:641px) and (max-width:830px){' + _g('mm-single') + '{justify-content:center !important;padding-left:0 !important;padding-right:0 !important}}'
CSS += _B + '.mm-bj wbr{display:none}'   # (1801/1806) stays in one piece (the reviewer, 28 Dec)
CSS += '@media (min-width:831px){' + _R + '.mm-float.mm-tomb .pim{height:120px !important;width:auto !important}}'
