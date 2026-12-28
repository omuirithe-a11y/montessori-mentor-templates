# 7.11 Rudolf Steiner - page settings (28 Dec 2026), Education template. Records: records/rudolf-steiner-EDITS.md
# Word: Drive 1F0zybyuv5B5O8E2BLaZBJSeNaftg6HE8 (3fffc5cb...); PDF 1SFQuHNefcgYr5yUKDeSBRS0507CzHVR6 (75535327...)
import re, copy
TITLE_LINES = ('Rudolf Steiner', 'Waldorf Education and Anthroposophy')   # his pattern, 25 Dec 21:50
CAPTIONS_FROM_WORD = True
KEEP_DIVIDERS = True   # built while dividers above red names were a rule (removed 28 Dec 21:54): this page keeps them
NO_DIVIDER_ABOVE = ['Millennial Child', 'Rudolf Steiner', 'Blog Posts', 'Nana Göbel']   # his words, 28 Dec 21:55, 22:06, 22:07
KEEP_SPELLING = ['the power of judgment', 'Why does the Civilization of To-day', 'Effects on Civilization of the new', 'Steiner emphasizes the need for adequate']   # quoted words and titles

# (old, new, how many times): typos corrected (owner 27 Oct: correct all typos). Run after the curly marks
FIX = [
 ('non-sectarian educational movements Founded by', 'non-sectarian educational movement. Founded by', 1), ('1900’s', '1900s', 1), ('Born on 25 February 1861 in the village', 'Born on 25 February 1861 (the plaque on the house gives the 27th, the day Steiner himself said he was baptised) in the village', 1),   # his words, 28 Dec 21:26
 ('what would become homeopathic remedies', 'what would become anthroposophic medicine', 1),   # his yes, 28 Dec 21:28
 ('of the Waldorf-Astoria Cigarette Factory.', 'of the Waldorf-Astoria Cigarette Factory. Emil Molt is on the far left, holding his hat in his hand.', 1),   # his yes, 21:29: the half of the caption that Word's text box hides
 ('Remaining with the same child for seven years allows', 'Remaining with the same children for up to eight years allows', 1),   # his yes, 21:31
 ('A 2020 meta-analysis concluded that both systems foster creativity but differ in outcomes: Montessori students excel in math, while Waldorf pupils thrive in social skills.', 'No large study has yet compared the two systems directly, but each has been measured against traditional schooling: a review of 32 studies in 2023 found modest but meaningful benefits for Montessori pupils, both academic and social, and a review of 30 studies in 2026 found that Waldorf pupils also did better overall, though by a small margin.', 1),   # his yes, 21:32
 ('Steiner worked as the editor of Goethe’s scientific writings for the Weimar Edition (the complete works of Goethe) and during this time he developed his understanding of Goethean science and wrote “Goethe the Scientist” (1883), where', 'Steiner edited Goethe’s scientific writings and wrote the introductions later published in English as “Goethe the Scientist”, where', 1),   # his words, 21:35
 ('fields of Architecture (', 'fields of architecture (', 1),
 ('Molt was a student of Steiner since first hearing him speak in 1904, invited', 'Molt, a student of Steiner since first hearing him speak in 1904, invited', 1),
 ('half-days on Wednesday and Saturdays', 'half-days on Wednesdays and Saturdays', 1), ('Thinking and Judgment', 'Thinking and Judgement', 1), ('reenactments', 're-enactments', 1),
 ('the Brown Stairs), Waldorf toys', 'the Brown Stairs); Waldorf toys', 1), ('designed by Stenier', 'designed by Steiner', 1), ('of Steines’s', 'of Steiner’s', 1),
 ('Have a list of over ', 'Have a list of ', 1), ('and, to and behold,', 'and, lo and behold,', 1), ('and what in to be their', 'and what is to be their', 1), ('(books, essay, plays', '(books, essays, plays', 1),
 ('based on “soul economy”, they', 'based on “soul economy”), they', 1), ('foundation for this process”, writes.', 'foundation for this process.”', 1), ('crocheting in Waldorf', 'crocheting in Waldorf.', 1),
 ('Lecture 1, 1919, pp. 23.', 'Lecture 1, 1919, p. 23.', 1), (', Pg. 33,', ', p. 33,', 2), (', P. 26.', ', p. 26.', 1), ('pg.117.', 'p. 117.', 1), ('environment-everything', 'environment - everything', 1), ('new contexts.“', 'new contexts.”', 1),
 ('whole child”-head', 'whole child” - head', 1), ('Art and Architecture’. 2023', 'Art and Architecture’. (2023)', 1), ('p. 23. 1996', 'p. 23. (1996)', 1), ('p. 26. 1907', 'p. 26. (1907)', 1), ('p. 117. 1919', 'p. 117. (1919)', 1),
 ('„the arsonist‟', '“the arsonist”', 1),
]
RG = 'https://www.researchgate.net/profile/John-Paull/publication/325110848_From_Waldorf_Tobacco_to_Waldorf_Education_Emil_Molt_meets_Rudolf_Steiner/links/5af948f44585157136f3a37d/From-Waldorf-Tobacco-to-Waldorf-Education-Emil-Molt-meets-Rudolf-Steiner.pdf'
NEW = {   # links that are dead or can't work for a reader (28 Dec): the same thing at an address that works
 'Education%20As%20Seen%20by%20Rudolf%20Steiner': 'https://wwwfm.rudolfsteinerelib.org/Basics/Education.php',
 'Education As Seen by Rudolf Steiner': 'https://wwwfm.rudolfsteinerelib.org/Basics/Education.php',
 'https://rsarchive.org/Books/GA028/TSoML/GA028_index.html': 'https://rsarchive.org/Books/GA028/English/APC1928/',
 'file:///Users/mac/Downloads/From_Waldorf_Tobacco_to_Waldorf_Educatio.pdf': RG,
 'https://waldorfartistry.com/waldorf-teaching/waldorf-curriculum-and-learning-approach/': 'https://web.archive.org/web/20260722080535/http://waldorfartistry.com/waldorf-teaching/waldorf-curriculum-and-learning-approach/',
 'http://www.danielhindes.com/book/emil_molt.php': 'https://openlibrary.org/works/OL21712120W',
}
def LINK(u):
    if u in NEW: return NEW[u]
    if u.startswith('https://pdf.sciencedirectassets.com/') and '20260823T' in u: return 'https://www.sciencedirect.com/science/article/pii/S2590291124000524/pdf'
    if u.startswith('https://pdf.sciencedirectassets.com/'): return 'https://www.sciencedirect.com/science/article/pii/S2590291124000524'   # a signed address that lasted five minutes
    m = re.match(r'https?://(?:dn|ia)\d+\.[a-z.]*archive\.org/\d+/items/(.+)$', u)
    if m: return 'https://archive.org/download/' + m[1]   # the lasting address, not that of one machine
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
    # his dashes: " -x- " with a space on both sides
    for t in list(main.find_all(string=True)):
        if t.parent.name == 'script': continue
        v = re.sub(r' -(?=[\w“‘])', ' - ', str(t).replace('—', ' - ')); v = re.sub(r'(?<=[\w”’?])- (?=[\w‘“])', ' - ', v)
        pv = t.previous_element
        if v.startswith('- ') and isinstance(pv, NavigableString) and str(pv)[-1:] in '”’': v = ' ' + v
        if v != str(t): t.replace_with(v)
    def join(p):   # links in pieces, joined
        k = True
        while k:
            k = False
            for a in p.select('a'):
                n = a.next_sibling
                if n is not None and getattr(n, 'name', None) == 'a' and n.get('href') == a.get('href'):
                    for c in list(n.contents): a.append(c.extract())
                    n.decompose(); k = True; break

    FG = main.select('figure'); assert len(FG) == 89, len(FG)   # the images in their order on the page, from 1
    def fig(n): return FG[n - 1]
    def cap(n, h):
        f = fig(n)
        if f.figcaption is not None: f.figcaption.decompose()
        if h: f.append(F('<figcaption>%s</figcaption>' % h)[0])
    def pair(a, b, h):   # one caption over two images, as in Word: the template's pair in one figure
        f, g = fig(a), fig(b); cap(a, None); cap(b, None); d = s.new_tag('div', attrs={'class': 'mm-two'}); p1, p2 = f.select_one('.pim'), g.select_one('.pim')
        d.append(p1.extract()); d.append(p2.extract()); f.insert(0, d); g.decompose(); f['class'] = f['class'] + ['mm-pair']; f.append(F('<figcaption>%s</figcaption>' % h)[0])
    def rowcap(a, h):   # one caption under a whole row, as in Word (the way of Biography's row, 21 Dec)
        r = fig(a).find_parent('div', class_='mm-row')
        for c in r.select('figcaption'): c.decompose()
        r['class'] = r['class'] + ['mm-hascap']; r.insert_after(F('<div class="mm-rowcaption" data-above="10">%s</div>' % h)[0])
    # ---- captions of the text boxes, as in Word
    cap(4, 'Aged 4, with his sister Leopoldine'); cap(18, 'The first purpose-built Waldorf School, <a href="https://germanhistorydocs.org/en/weimar-germany-1918-1933/students-of-the-waldorf-school-in-stuttgart-1927" rel="noopener" target="_blank">Stuttgart</a>, 1923.<br/>The spire of Zur Uhlandshöhe can be seen in the background.')
    cap(31, 'Handwork Class in the first Waldorf School, Stuttgart, c. 1920'); cap(70, 'Villingen-Schwenningen, Germany')
    pair(15, 16, 'Restaurant Zur Uhlandshöhe in Stuttgart,<br/>which became the first Waldorf School.'); pair(59, 60, 'Barcelona, Spain'); pair(67, 68, 'Berlin, Germany.')
    for n, h in ((62, 'Nant-y-Cwm, Clynderwen, Wales.'), (71, 'Nosara, Costa Rica'), (75, 'Überlingen, Germany'), (81, 'Nairobi, Kenya.'), (85, 'Willunga, Australia')): rowcap(n, h)
    fig(52).decompose()   # the same image twice, one on top of the other in Word
    m9 = copy.copy(fig(9)); fig(56).insert_before(m9); z = m9.find_parent('div', class_='mm-row'); z['class'] = ['mm-row', 'mm-gap4']   # the model stands in both rows in Word
    # ---- the essay
    for k in (17, 41): r = fig(k).find_parent('div', class_='mm-row'); r['class'] = ['mm-row']   # too wide for the larger gap: inside the text margins
    ra = sec('The Role of the Adult'); ra.blockquote.insert_before(ra.select_one('.mm-float').extract())   # beside the quotation, as in Word
    x = [p for p in sec('Criticisms').select('p') if T(p).startswith('Montessori and Waldorf')][0]; n = s.new_tag('section', attrs={'class': 'section', 'id': 'montessori-and-waldorf'}); c = sec('Criticisms')
    n.append(F('<h2 class="mm-hc-EE0000">Montessori and Waldorf</h2>')[0]); after = [z for z in x.find_next_siblings()]; x.span.decompose(); x.br.decompose(); n.append(x.extract())
    for z in after: n.append(z.extract())
    c.insert_after(n)
    q = [p for p in n.select('p.mm-hanglab')]; assert len(q) == 2
    fill(q[0], '<span class="mm-lab">Rudolf Steiner: </span><em>“Anthroposophy does not want to instruct; it wants to awaken.”</em>'); fill(q[1], '<span class="mm-lab">Maria Montessori: </span><em>“To aid life, leaving it free, however, to unfold itself, that is the basic task.”</em>')
    q[0]['class'] = q[1]['class'] = ['mm-hanglab', 'mm-twosay']
    b = [b for b in sec('Death of Rudolf Steiner').select('blockquote')]; assert len(b) == 1
    fill(b[0], '<p>“Die Welt wird Geist Der Geist wird Welt / Er wird zum Ich / Das Ich wird Er.”</p><p>“The world becomes spirit. The spirit becomes world. It becomes I. The I becomes it.”</p>')
    b = one('p', '“Dr. Steiner was not only').find_parent('blockquote')
    for st in ('Besides the regular', 'The building supervision'): p = one('p', st); p.em.unwrap(); b.append(p.extract())
    for x in main.select('cite'):   # the year of the book in brackets
        x.smooth(); h = x.decode_contents(); h = re.sub(r'<span class="mm-t">\s*</span>\s*(\d{4})', r' (\1)', h); fill(x, h.replace('<em>- </em>', '- '))
    for x in main.select('blockquote .mm-t'): x.decompose()
    # ---- Resources: title lines and what belongs to them, one section under each green or red heading
    on = False
    for x in list(main.find_all('section')):
        h = x.h2
        if h is None: continue
        if 'mm-hc-00B050' in h.get('class', []): on = T(h).startswith('Resources') and T(h) != 'Resources - Notes'; continue
        if on and 'mm-hc-0432FF' in h.get('class', []) and not T(h).startswith('Steiner-Waldorf schools'):
            pv = x.find_previous_sibling('section'); h.name = 'p'; h['class'] = ['mm-rt']; h.attrs.pop('id', None)
            if h.a is None: fill(h, '<span class="mm-hc-0432FF">%s</span>' % h.decode_contents())
            for z in list(x.contents): pv.append(z.extract())
            x.decompose()
    p = one('p', 'The Story of My Life'); us = [a['href'] for a in p.select('a')]; assert len(us) == 2; t = T(p); d = t[t.index('The unfinished'):]
    fill(p, '<a href="%s" rel="noopener" target="_blank"><span class="mm-hc-0432FF">The Story of My Life</span></a><a href="%s">PDF</a>' % tuple(us)); p['class'] = ['mm-rt']; p.insert_after(F('<p>%s</p>' % d)[0])
    for st in ('Practical Advice to Teachers', 'Discussions with Teachers'):
        p = [p for p in sec('Rudolf Steiner').select('p') if T(p).startswith(st)][0]; us = [a['href'] for a in p.select('a')]; assert len(us) == 2; fill(p, '<span class="mm-hc-0432FF">%s</span>' % st + ''.join('<a href="%s">PDF</a>' % u for u in us)); p['class'] = ['mm-rt']
    p = one('p', 'Froebel, Steiner and Montessori:'); a = p.select('a')[-1]; u = a['href']; a.decompose()
    for x in p.select('.mm-t'): x.decompose()
    t = T(p); fill(p, '<span class="mm-hc-0432FF">%s</span><a class="mm-audio" href="%s" rel="noopener" target="_blank">YouTube</a>' % (t, u))
    p = one('p', 'River kindergarten'); u = p.a['href']; p.attrs.pop('style', None); fill(p, '<span class="mm-hc-0432FF">River kindergarten - A haven for childhood</span>, by <a href="%s" rel="noopener" target="_blank">Sophia Hunt</a>' % u)
    p = one('p', 'Perseverance for'); p.attrs.pop('style', None)
    x = one('p', 'Montessori or Waldorf: Which').a; n = x.next_sibling; assert str(n).startswith('?'); n.replace_with(str(n)[1:]); x.append('?')
    x = one('p', 'World of Waldorf School').a; x.string = 'Waldorf Today'; x.insert_after(',')
    x = one('p', '‘A project of Steiner'); a = x.a; a.string = 'A project of Steiner Online Library'; a.insert_after('’')
    x = one('p', 'ECSWE').a; x.string = 'ECSWE'; x.insert_after(' ')
    fig(48).find_parent('div', class_='mm-float')['class'] = ['mm-float', 'mm-clearline']
    for p in main.select('p'):
        for x in p.select('span.mm-hc-0432FF'):   # the link outside, the colour inside
            if len(x.contents) == 1 and x.a is not None: a = x.a.extract(); inner = a.decode_contents(); x.replace_with(a); fill(a, '<span class="mm-hc-0432FF">%s</span>' % inner)
            elif not T(x): x.replace_with(' ')
        join(p); p.smooth()
    R = main.select('section'); g = [i for i, x in enumerate(R) if x.h2 is not None and T(x.h2) == 'Resources - Introductions to Steiner/Waldorf']; assert len(g) == 1
    on = R[g[0]:]; E = ['Pathways to', 'The Five Basic', 'Books by Other', 'Education As Seen', 'The First Waldorf Kindergarten', 'For more on', 'Perseverance', '100 Years of',
         'The Story of My Life', 'Before the opening', 'The Foundations of Human Experience', 'Practical Advice', 'Discussions with', 'Steiner’s Lectures to', 'Top Ten', 'The History of Waldorf Education Worldwide', 'What is Waldorf Education?', '‘The Original Waldorf',
         'From Waldorf Tobacco', 'Beginnings ...', 'Rudolf Steiner, A neo', 'A Research-Grounded', 'Waldorf 100', 'Making everything', 'Waldorf Education: A Family', 'Rudolf Steiner: His Phil', 'For the Children', 'Emil Molt: Resp', 'What was it like',
         '‘Waldorf Curriculum and', 'Continuing research', 'Rudolf Steiner’s “Lecture', 'An Introduction to Eur', 'The Importance of Hand', 'Handwork and its', 'Crafting Minds', 'One Year Teaching', 'For an opposing', 'A Day in the Life', 'Playing In', 'Early Childhood Curr',
         'Waldorf Education for the Future', 'Guide to the Early', 'Program and schedule', 'Rudolf Steiner visits', 'Discover Waldorf', 'Anthroposophy and Waldorf Education: The', 'A comparison of', 'Montessori vs. Waldorf: The', 'Comparing Preschool', 'Steiner and Montessori, comp',
         'Waldorf and Montessori: A', 'Montessori, Waldorf, and', 'Comparing Waldorf', 'Froebel, Steiner', 'Three Approaches', 'My experiences', 'Montessori vs. Waldorf - A', 'Montessori or Waldorf', 'Comparative Analysis', 'Understanding Rudolf', 'Who Was Rudolf', 'The Architectural Paths',
         'Exterior photos', 'Emil Molt. Emil', 'The Goetheanum - A Ren', 'Dornach: In the', 'Human Beings as', 'A panorama of', 'History of Waldorf School', 'How to Design', 'World of Waldorf School', 'River kindergarten', 'Room for Thinking', 'The First Goetheanum - A']
    PS = [p for x in on for p in x.find_all('p', recursive=False)]
    def first(p):   # straight under a heading or its line?
        z = p.find_previous_sibling(); return z is None or z.name == 'h2' or 'mm-gl' in z.get('class', [])
    for st in E + ['Ilkley: In']:
        x = [p for p in PS if T(p).startswith(st)]; assert len(x) == (2 if st.startswith('Ilkley') else 1), (st, len(x))
        for p in x:
            for z in ('style', 'data-tabx'): p.attrs.pop(z, None)
            aud = [a.extract() for a in p.select('a.mm-audio')]
            if st not in ('Before the opening', 'For more on', 'Exterior photos'): i = [k for k in p.select('a') if T(k) == 'PDF']; entry(T(p)[:40], p.parent, k=1) if i or p.name == 'h2' else p.__setitem__('class', ['mm-rt'])
            for a in aud: p.append(a)
            if not first(p): p['data-above'] = '50'
    # his words, 28 Dec 21:52: "move the first two lines so they're below the Paull section"
    n = one('p', 'Rudolf Steiner, A neo'); g = n.find_previous_sibling(); assert 'mm-gl' in g['class']
    p1, p2 = one('p', 'What is Waldorf Education?'), one('p', '‘The Original Waldorf'); g.insert_after(p1.extract()); p1.insert_after(p2.extract()); p1.attrs.pop('data-above', None); p2['data-above'] = '50'; n['data-above'] = '50'
    p = one('p', 'The Wikipedia page'); before(p)   # his words, 28 Dec 21:50: "missing divider above The Wikipedia page"
    p = one('p', 'Program and schedule'); fl = fig(55).find_parent('div', class_='mm-float'); p.find_next_sibling('p').insert_before(fl.extract())
    h = sec('Steiner-Waldorf schools around the world').h2; h['class'] = h['class'] + ['mm-midhead']
    for z in sec('Steiner-Waldorf schools around the world').select('.mm-row'): z['class'] = [c for c in z['class'] if not c.startswith('mm-gap')] + ['mm-world']   # rows under each other: the same left and right edges (27 Dec 08:44)
    for k, c in ((62, 'mm-ha'), (71, 'mm-hb'), (75, 'mm-hc'), (85, 'mm-hd')): r = fig(k).find_parent('div', class_='mm-row'); r['class'] = r['class'] + ['mm-half', c]   # his words, 28 Dec 21:55-21:56: "reduce the gap between the welsh school by half", Costa Rica, Germany, Australia the same
    r = fig(8).find_parent('div', class_='mm-row'); r['class'] = r['class'] + ['mm-besant']   # his words, 28 Dec 22:03: "increase the gap between the photos in the annie besant row by 50%"
    r = fig(46).find_parent('div', class_='mm-row'); r['class'] = r['class'] + ['mm-kinder']   # his words, 28 Dec 22:06: "double the gap between those two photos"
    # phones: the two images of a pair stand by themselves in the swipe row, each with the caption; a row's caption stands below its dots
    js_ = s.new_tag('script'); js_.string = "(function(){if(window.innerWidth>640)return;document.querySelectorAll('main figure.mm-pair').forEach(function(f){var q=f.querySelectorAll('.pim'),g=f.cloneNode(false),c=f.querySelector('figcaption').cloneNode(true),d=q[0].parentNode;f.insertBefore(q[0],d);g.appendChild(q[1]);g.appendChild(c);d.remove();f.after(g)});document.querySelectorAll('main .mm-rowcaption').forEach(function(e){e.setAttribute('data-above','30')})})()"
    main.append(js_)
    # ---- Photo Credits
    pc = sec('Photo Credits')
    p = one('p', 'Birth House', pc); a = p.a; u = a['href']; fill(p, 'Birth House by Croq - Own work, CC BY-SA 3.0, <a href="%s" rel="noopener" target="_blank">%s</a>' % (u, u)); p.attrs.pop('class', None)
    for x in pc.select('a'):
        if T(x).startswith('https://'): x['class'] = ['mm-url']; x.find_parent('p')['class'] = ['mm-src']
    p = one('p', 'Directory of Steiner', pc); p.attrs.pop('class', None); entry('Directory of Steiner', pc)['class'] = ['mm-pdfend']
    on = False
    for h in main.select('h2'):
        if T(h).startswith('Resources - '): on = True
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
    d = sec('Death of Rudolf Steiner'); d.h2.string = 'Death and Burial'; d['id'] = 'death-and-burial'   # his words, 28 Dec 21:49
    d.blockquote['class'] = d.blockquote['class'] + ['mm-mid']   # "this doesn't seem centred", 21:49: the epitaph
    c = one('figcaption', 'August 1919'); fill(c, T(c).replace(' Emil Molt', '<br/>Emil Molt'))   # his words, 28 Dec 21:45: "Start a new line from the words Emil Molt"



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

CSS += _B + 'h2.mm-midhead{text-align:center !important}' + _B + '.mm-twosay .mm-lab{display:inline-block !important;min-width:170px !important}'

_C = _R + '.mm-rowcaption'
CSS += _C + '{text-align:center !important;font-size:16px !important;line-height:1.3 !important;color:var(--ink)}' + _B + '.mm-float.mm-clearline{margin-bottom:0 !important}'
CSS += '@media (min-width:831px){' + _R + '.mm-row.mm-world,' + _R + '.mm-row.mm-world .mm-imgs{column-gap:12px !important}' + _R + '.mm-row.mm-world{justify-content:space-between !important;padding-left:0 !important;padding-right:0 !important}' + _R + '.mm-row.mm-world .pim{height:min(150px,calc((100vw - 80px) * .1316)) !important}}'
CSS += '@media (min-width:641px){' + _B + 'p.mm-twosay{padding-left:170px !important;text-indent:-170px !important}' + _B + 'p.mm-twosay .mm-lab{text-indent:0 !important}}'
CSS += '@media (min-width:831px){' + _R + '.mm-row.mm-world.mm-half{justify-content:center !important}' + ''.join(_R + '.mm-row.mm-world.%s,' % c + _R + '.mm-row.mm-world.%s .mm-imgs{column-gap:calc(min(1140px,100vw - 80px) * %s) !important}' % (c, k) for c, k in (('mm-ha', .03406), ('mm-hb', .03511), ('mm-hc', .03487), ('mm-hd', .03591))) + '}'   # half of what stood between them
_r = lambda v: _R + '.mm-row.mm-gap4.mm-besant,' + _R + '.mm-row.mm-gap4.mm-besant .mm-imgs{column-gap:%s !important}' % v
CSS += '@media (min-width:831px) and (max-width:1199px){' + _r('calc((100vw - 80px) * .0505)') + '}@media (min-width:1200px){' + _r('min(86.4px,7.03vw)') + '}'
_k = lambda v: _R + '.mm-row.mm-kinder,' + _R + '.mm-row.mm-kinder .mm-imgs{column-gap:%s !important}' % v
CSS += '@media (min-width:641px) and (max-width:830px){' + _k('32px') + '}@media (min-width:831px){' + _k('min(76.8px,calc((100vw - 80px) * .06737))') + '}'
