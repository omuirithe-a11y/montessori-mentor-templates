# 7.10 John Dewey - page settings (28 Dec 2026), Education template
# Word: Drive 1jwspN4M6C1kQGmR2JM4OTJYB-rjHdcju (6d4bd3a2, 29 Dec 09:14; before: d967f070); PDF 1vpX2e_jVDJ-iKRlIaAlXqlVRIvKd1E4E (cec230b0, 29 Dec; before: 22a7f498)
import re, copy
TITLE_LINES = ('John Dewey', 'Education as Life Itself')   # his pattern, 25 Dec 21:50
CAPTIONS_FROM_WORD = True
KEEP_DIVIDERS = True   # built while dividers above red names were a rule (removed 28 Dec 21:54): this page keeps them
KEEP_SPELLING = ['popularizing of the gospel', 'research center not only', 'Self-Realization as the Moral Ideal']   # a published title

# (old, new, how many times): typos corrected (owner 27 Oct: correct all typos). Run after the curly marks
FIX = [
 # his Word file of 29 Dec: marks left from copying, and typos
 ('“For a moment the two had seemed', 'For a moment the two had seemed', 1), ('Montessori’s quarrels.’”', 'Montessori’s quarrels.’', 1), ('the Deweys argued with it.”', 'the Deweys argued with it.', 1),
 ('three major influences::', 'three major influences:', 1), ('much more complimentary In 1915', 'much more complimentary. In 1915', 1),
 ('Their primary responsibility was to guide', 'The teacher’s primary responsibility was to guide', 1), ('Although far from the traditional authoritarian figure, Dewey also rejected', 'This was far from the traditional authoritarian figure, but Dewey also rejected', 1),   # "use that", 28 Dec 19:50
 ('Photo on Dewey in China In:', 'Photo of Dewey in China, in:', 1),
 ('At the Glenmore School of Philosophy in 1892', 'At the Glenmore School of Philosophy in 1893', 1),   # his yes, 28 Dec 19:49; the archive that holds it says 1893
 ('students practice the habits', 'students practise the habits', 1), ('but also his father’s', 'and also his father’s', 1), ('The Magazine for the National Endowment', 'The Magazine of the National Endowment', 2),
 ('Dewey had spoken”-', 'Dewey had spoken” -', 1), ('apf1- 02137', 'apf1-02137', 1),
 ('drove his his philosophical', 'drove his philosophical', 1), ('dynamic processes. a lesson', 'dynamic processes, a lesson', 1), ('“miseducative:” they', '“miseducative”: they', 1),
 ('reflective thought as,', 'reflective thought as:', 1), (', he lamented,', ', he lamented:', 1), ('scenes from the past on the tables.”', 'scenes from the past on the tables.', 1), ('1920’s', '1920s', 1),
 ('ideas of Froebel and Itard', 'ideas of Fröbel and Itard', 1), ('19th century ideas', '19th-century ideas', 1), ('inextricable intertwined', 'inextricably intertwined', 1),
 ('care about democracy, he was a', 'care about democracy; he was a', 1), ('and social reform and lectured', 'and social reform, and lectured', 1), ('lived experience and said that learning', 'lived experience, and he said that learning', 1),
 ('a searchable a day-by-day', 'a searchable day-by-day', 1), ('London:Garland', 'London: Garland', 1), ('146 - 153', '146-153', 1), ('multiples episodes', 'multiple episodes', 1),
 ('individual creation—no in imitating', 'individual creation - not in imitating', 1), ('and therefore interesting,”', 'and therefore interesting.”', 1), ('back to America.“', 'back to America.”', 1),
 (' By Matthew J. Brown', ' by Matthew J. Brown', 1), ('1876-195.', '1876-1957', 1),
]
def LINK(u):
    if u.startswith('file:'): return 'https://archive.org/download/montessorisystem00kilprich/montessorisystem00kilprich.pdf'   # Word linked a file on his own computer: the same book
    m = re.match(r'https?://(?:dn|ia)\d+\.[a-z.]*archive\.org/\d+/items/(.+)$', u)
    if m: return 'https://archive.org/download/' + m[1]   # the lasting address, not that of one machine
    if u.endswith('/documents/chrono.pdf'): return 'https://www.johndeweysociety.org/dewey-studies/files/2017/01/Chronology-of-John-Dewey.pdf'   # gone from the Center's site (404): the same document
    if u.startswith('https://infed.org/dir/'): return 'https://infed.org/mobi/john-dewey-on-education-experience-and-community/'   # 404: the same article
    if 'drive.google.com' in u: return u.replace('/edit', '/view')
    if u.startswith('https://web.archive.org/'): return u.replace('http:/www', 'http://www')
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
    # 29 Dec: the converter makes two columns beside each pair of images; the text goes back into the page as it was, the pair becomes one float (his new layout of the photos)
    def pairs():
        st = main.select('.mm-set.mm-col'); assert len(st) == 2, len(st); out = []
        for q, k in zip(st, 'ab'):
            g = q.select('figure'); assert len(g) == 2; d = F('<div class="mm-float mm-pair mm-in-%s"><div class="mm-imgs"></div></div>' % k)[0]
            for x in g: x['class'] = ['ph']; x['style'] = '--h:180;--hp:180'; d.div.append(x.extract())
            tx = [c.extract() for c in q.select_one('.mm-text').find_all(recursive=False)]; sc = q.parent; assert sc.name == 'section'
            if tx[0].name == 'h2':
                n = s.new_tag('section', attrs={'class': 'section', 'id': tx[0]['id']}); del tx[0]['id']; sc.insert_after(n); q.decompose()
                for c in tx: n.append(c)
                [c for c in tx if T(c).startswith('Works by John Dewey in eBook')][0].insert_before(d)
            else:
                u = s.new_tag('ul')
                for c in tx[:7]: li = s.new_tag('li'); [li.append(z.extract()) for z in list(c.contents)]; u.append(li)
                assert T(tx[7]).startswith('They also recommend'); d['class'] = d['class'] + ['mm-vmid']; q.replace_with(d); d.insert_after(u); u.insert_after(tx[7])
    pairs()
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
    # his dashes: " -x- " with a space on both sides
    for t in list(main.find_all(string=True)):
        if t.parent.name == 'script': continue
        v = re.sub(r' -(?=[\w“‘])', ' - ', str(t)); v = re.sub(r'(?<=[\w”’?])- (?=[\w‘“])', ' - ', v)
        pv = t.previous_element
        if v.startswith('- ') and isinstance(pv, NavigableString) and str(pv)[-1:] in '”’': v = ' ' + v
        if v != str(t): t.replace_with(v)
    # ---- captions of the text boxes, as in Word
    rows = main.select('.mm-row'); a = rows[0].select('figure'); assert len(a) == 4
    for f, c in zip(a[1:], ('A studio portrait of Dewey, c. 1890', 'With the staff of <em>The Inlander</em>, a University of Michigan student literary magazine.', 'At the Glenmore School of Philosophy in 1892, with Dewey standing on the back left.')):
        assert f.figcaption is None; f.append(F('<figcaption>%s</figcaption>' % c)[0])
    f = sec('Legacy and Influence').select_one('.mm-float figure'); assert f.figcaption is None; f.append(F('<figcaption>June 4, 1928</figcaption>')[0])
    # ---- the school's timeline: the four years alike
    for y in ('1905', '1918', '1920', '1938'):
        p = [p for p in sec('The Laboratory School: Theory in Action').select('p') if T(p).startswith(y + ' ')]; assert len(p) == 1; p = p[0]
        for e in p.select('.mm-t,.mm-lab'): e.decompose() if e['class'] == ['mm-t'] else e.unwrap()
        for a in p.select('a'):
            if a.em: a.em.unwrap()
        for e in p.select('em'): e.unwrap()
        p.smooth(); t = [t for t in p.find_all(string=True) if t.strip()][0]; t.replace_with(re.sub(r'^\s*' + y + r'\s*', '', str(t))); h = p.decode_contents().strip()
        p['class'] = ['mm-hanglab']; fill(p, '<span class="mm-lab"><em>%s</em> </span><em>%s</em>' % (y, h))
    p = one('p', 'The practical testing'); e = p.select('em')[-1]; assert T(e) == 'The School and Society:’'; e.string = 'The School and Society'; e.insert_after('’:')
    c = [x for x in main.select('cite') if 'Public and Its' in T(x)][0]; fill(c, '- <em>The Public and Its Problems</em>. (1927)')
    c = [x for x in main.select('cite') if 'Neatby' in T(x)][0]; fill(c, '- Hilda M. Neatby, ‘<em>So Little for the Mind</em>’. (1953), pp. 22-23.')
    c = [x for x in main.select('cite') if 'Common Faith' in T(x)][0]; fill(c, '- <em>A Common Faith</em>. (1934)')
    # ---- images: each beside the section it stands beside in Word
    R, P2, S2, K, O = (sec(n) for n in ('Reading List and Online Resources', 'Primary Works', 'Secondary Sources: Biographies and Commentaries', 'Key Scholarly Articles', 'Online Resources'))
    # 29 Dec 09:35 (his new layout of the photos): two pairs side by side, the others beside the entries they stand beside in Word; mm-in-N = the room to the right of them, as in his PDF
    f = P2.select('.mm-float'); assert len(f) == 1; f[0]['class'] = ['mm-float', 'mm-in-c']
    f = [x.find_parent(class_='mm-float') for x in main.select('.pim') if x.get('style') in ('aspect-ratio:1.12923', 'aspect-ratio:0.75000') and T(x.find_parent('section').h2).startswith('Dewey (1859')]; assert len(f) == 2
    for x, st, k in zip(f, ('John Dewey (1859-1952)', 'John Dewey as a Learner'), 'de'): one('p', st).insert_before(x.extract()); x['class'] = ['mm-float', 'mm-in-' + k]
    # ---- titles
    def title(p, i, y, by='', after=''):   # a blue title in italics, the date in brackets, its links kept
        a = [x for x in p.select('a') if T(x) == i]; us = [x['href'] for x in p.select('a') if T(x) == 'PDF']; h = '<span class="mm-hc-0432FF"><em>%s</em></span>' % i
        if a: h = '<a href="%s" rel="noopener" target="_blank">%s</a>' % (a[0]['href'].replace('&', '&amp;'), h)
        fill(p, by + h + '. (%s)' % y + ''.join('<a href="%s">PDF</a>' % u.replace('&', '&amp;') for u in us)); entry(T(p)[:30].replace('PDF', ''), p.parent)
    x = [x for x in P2.select('p') if T(x).startswith('Schools of Tomorrow')][0]; fill(x, 'Schools of To-morrow')   # its own title; printed 1915, his Word file has 1913
    for i, y in (('The School and Society', '1900'), ('The Child and the Curriculum', '1902'), ('How We Think', '1910, revised edition 1933'), ('Democracy and Education: An Introduction to the Philosophy of Education', '1916'),
                 ('Experience and Education', '1938'), ('Logic: The Theory of Inquiry', '1938'), ('Letters from China and Japan', '1920'), ('Schools of To-morrow', '1915')):
        p = [x for x in P2.select('p') if T(x).startswith(i)][0]; au = [x['href'] for x in p.select('a') if T(x) == 'Audiobook']; title(p, i, y)
        for u in au: p.select_one('.mm-bj .mm-e').insert_before(F('<a class="mm-audio" href="%s" rel="noopener" target="_blank">Audiobook</a>' % u)[0])
    for by, i, y in (('J. Martin, ', 'The Education of John Dewey: A Biography', '2002'), ('G. L. Gutek, ', 'The Montessori Method: The Origins of an Educational Innovation', '2004'),
                     ('L. A. Cremin, ', 'The Transformation of the School: Progressivism in American Education, 1876-195.', '1961'), ('D. J. Simpson (Ed.), ', 'John Dewey and the Art of Teaching: Toward Reflective Practice', '2013'),
                     ('S. M. Fishman &amp; L. McCarthy, ', 'John Dewey and the Challenge of Classroom Practice', '1998'),
                     ('Michael Knoll, ', 'Beyond Rhetoric: New Perspectives on John Dewey’s Pedagogy', '2022')):
        p = [x for x in S2.select('p') if T(x).startswith(by[:8])][0]; assert i in T(p), T(p); title(p, i, y, by)
    p = one('p', 'J. Dewey, “The Need'); u = p.a['href']; fill(p, 'J. Dewey, “<a href="%s" rel="noopener" target="_blank"><em>The Need for a Philosophy of Education</em></a>” in Later Works, Vol. 9. (1933)' % u); p['class'] = ['mm-rt']
    entry('John Dewey’s Experience and Nature')
    # ---- Online Resources: every entry a title line; the blue headings among them are titles too
    for st in ('David Hildebrand on', 'Dewey (1859 - 1952)', 'John Dewey: Portrait of a Progressive Thinker', 'Q: Did Dewey ever'):
        h = [x for x in main.select('h2') if T(x).startswith(st)]; assert len(h) == 1, st; h = h[0]; s2 = h.parent; pv = s2.find_previous_sibling('section')
        h.name = 'p'; h['class'] = ['mm-rt']; h.attrs.pop('id', None)
        if h.a is None: fill(h, '<span class="mm-hc-0432FF">%s</span>' % T(h))
        for c in list(s2.contents): pv.append(c.extract())
        s2.decompose()
    def join(p):   # links in pieces, joined
        k = True
        while k:
            k = False
            for a in p.select('a'):
                n = a.next_sibling
                if n is not None and getattr(n, 'name', None) == 'a' and n.get('href') == a.get('href'):
                    for c in list(n.contents): a.append(c.extract())
                    n.decompose(); k = True; break
    for p in main.select('p'):
        for x in p.select('span.mm-hc-0432FF'):   # the link outside, the colour inside
            if len(x.contents) == 1 and x.a is not None: a = x.a.extract(); inner = a.decode_contents(); x.replace_with(a); fill(a, '<span class="mm-hc-0432FF">%s</span>' % inner)
            elif not T(x): x.replace_with(' ')
        join(p)
        for a in p.select('a'):
            sp = a.select('span.mm-hc-0432FF')
            if len(sp) > 1 or (sp == [] and T(p).startswith(('David Hildebrand', 'Peter Gibbon', 'Dewey Biography', 'Dewey (1859', 'Q: Did'))):
                for x in sp: x.unwrap()
                fill(a, '<span class="mm-hc-0432FF">%s</span>' % a.decode_contents())
        p.smooth()
    p = one('p', 'Peter Gibbon, “'); p.a.span.smooth()
    p = one('p', 'John Dewey: Portrait of a Progressive Thinker, by'); a = p.a.extract(); fill(p, ', by Peter Gibbon for ‘Humanities, The Magazine for the National Endowment for the Humanities.’'); p.insert(0, a)
    p = one('p', 'By Peter Gibbon for'); u = p.a['href']; fill(p, 'By Peter Gibbon for ‘<a href="%s" rel="noopener" target="_blank">Humanities - The Magazine for the National Endowment for the Humanities</a>’, which includes the following quote:' % u)
    one('p', '‘The Partially Examined').append('.')
    x = one('p', 'New York Times Obituary').a; x.span.string = 'New York Times Obituary'; x.insert_after(', ' ) if not str(x.next_sibling).startswith(',') else None
    for st in ('John Dewey as a Learner', 'John Dewey’s Experience In China', 'John Dewey in China'): entry(st)
    x = one('p', 'Three Months at'); entry('Three Months at')
    for x in main.select('p strong'):
        if T(x) == ',': x.unwrap()
    OE = ['David Hildebrand', 'Peter Gibbon, “', 'Dewey Biography', 'John Dewey (1859-1952)', 'Dewey (1859 - 1952)', 'The Dewey Experiment', 'John Dewey’s Theories', 'John Dewey: Portrait of a Progressive Thinker, by', '‘The Partially', 'Dewey’s educational philosophy,',
          'The Teacher as Prophet', 'Dewey knew how', 'John Dewey on education', 'John Dewey as a Learner', 'John Dewey’s Experience In', 'John Dewey in China', 'Maria Montessori, John Dewey', 'Progressivism in Education', 'New York Times', 'Q: Did Dewey', 'Three Months at']
    for st in OE: p = one('p', st); p['data-above'] = '50'; p.attrs.pop('style', None)
    p = [p for p in main.select('p.mm-rt') if T(p) == 'John Dewey: Portrait of a Progressive Thinker']; assert len(p) == 1; p[0]['data-above'] = '50'
    for q in ('Links to Dewey’s', 'Works by John Dewey in eBook', 'Works by or about'): one('p', q)['data-above'] = '50'
    for p in main.select('p'):
        if T(p).startswith('Works by John Dewey at'): p['data-above'] = '50'
    for st in ('The Child and the', 'How We Think.', 'Democracy and Education: An', 'Experience and Education. (', 'Logic: The', 'Letters from China', 'Schools of To-morrow. (', 'Michael Knoll', 'G. L. Gutek', 'L. A. Cremin', 'D. J. Simpson', 'S. M. Fishman', 'John Dewey’s Experience and Nature'): one('p', st)['data-above'] = '50'
    for st in ('John Dewey (1859-1952)', 'The Dewey Experiment'): one('p', st)['class'] = ['mm-rt']
    for nm in ('The John Dewey Society', 'Langston Hughes'): sec(nm).find_previous_sibling('section').append(F('<p class="mm-gl"> </p>')[0])   # a beige line between the red names (28 Dec 10:52)
    sec('Legacy and Influence').h2['data-above'] = '50'
    # ---- Photo Credits
    for nm in ('Schoolroom 1', 'Schoolroom 2', 'TIME Magazine cover'): sec(nm).select('p')[0]['data-above'] = '22'
    # 29 Dec 09:47: the portrait drawing goes down to the empty space at the end of the page, centred in it, 200 high; the last credits are one section, so that their text runs round it
    d = sec('Schoolroom 1').select_one('.mm-float').extract(); d['class'] = ['mm-float', 'mm-in-f']; z = sec('TIME Magazine cover'); z.h2.insert_after(d)
    for x in [x for x in z.find_next_siblings('section')]:
        for c in list(x.contents): z.append(c.extract())
        x.decompose()
    js_ = s.new_tag('script'); js_.string = "(function(){if(window.innerWidth>640)return;var f=document.querySelector('.mm-in-f');if(f)f.parentElement.appendChild(f)})()"; z.insert_after(js_)   # phones: after the last credit
    for e in main.select('#photo-credits ~ section span.mm-wcol'): e.unwrap()
    a = [a for a in main.select('a') if T(a).startswith('https://')]
    for x in a: x['class'] = ['mm-url']; x.find_parent('p')['class'] = ['mm-src']
    p = one('p', 'Author: LIU Xing'); e = p.em.extract(); fill(p, 'Author: LIU Xing. Online Publication Date: 06 Dec 2019: '); p.append(e); p.attrs.pop('class', None)
    p = one('p', 'John Dewey on “Experience and Education'); st = p.select_one('strong'); st.decompose(); sp = p.span; sp.string = 'John Dewey on “Experience and Education”'; sp.insert_after(' '); p['data-above'] = '40'
    p = one('p', 'Langston Hughes at'); p.span.insert_after(' ') if not str(p.span.next_sibling).startswith(' ') else None; p['data-above'] = '40'
    on = False
    for h in main.select('h2'):
        if T(h).startswith('Reading List'): on = True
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
CSS += _B + 'a.mm-audio{margin-left:24px}'
CSS += _B + 'h2.mm-hc-EE0000 a{color:#EE0000 !important}'   # a red heading that is a link is red in Word
# 29 Dec: the photos of the reference section stand in from the right edge as in his PDF (the share of the column to the right of each)
CSS += '@media (min-width:831px){' + ''.join(_B + '.mm-float.mm-in-%s{margin-right:%s%% !important}' % (k, v) for k, v in (('a', '11.3'), ('b', '9.5'), ('c', '14'), ('d', '10'), ('e', '15'))) + '}' + _B + '.mm-float.mm-pair .mm-imgs{display:flex !important;flex-wrap:nowrap !important;column-gap:min(56px,4.9vw) !important}'
CSS += '@media (max-width:830px){' + _B + '.mm-float.mm-pair .mm-imgs{column-gap:20px !important}' + _B + '.mm-float.mm-pair + ul > li{text-align:left !important}' + _B + '.mm-float.mm-pair ~ p{text-align:left !important}}'   # tablets: at the right edge, so that the text beside them is not squeezed
CSS += _B + '.mm-float.mm-in-a .pim{height:min(200px,calc((100vw - 72px) / 1.49)) !important;width:auto !important}'   # 29 Dec 09:45 "make them 200 high" (typewriter photo and book cover); narrow phones: as high as the pair fits
CSS += _B + '.mm-float:is(.mm-in-e,.mm-in-f) .pim{height:200px !important;width:auto !important}'   # 29 Dec 09:46 and 09:47: both drawings 200 high
CSS += '@media (min-width:831px){' + _B + '.mm-float.mm-in-f{margin-right:max(0px,calc(50% - 465px)) !important;translate:0 -64px}}'   # centred, both ways, in the empty space beside the last credits (measured: the longest line there is 792 wide)
CSS += _B + '.mm-float.mm-in-f ~ p{text-align:left !important}'   # the credits beside the drawing: no stretched lines
