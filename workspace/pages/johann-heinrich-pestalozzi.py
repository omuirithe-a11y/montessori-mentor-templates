# 7.6 Johann Heinrich Pestalozzi - page settings (27 Dec 2026), Education template
# Word: Drive 1J7JWo7eDquMKp-FSd3o_JtYA4WdeuryW (133e3696...); PDF 1aSRWgGAKXu7drtWGfqUOjmblNA2h2XPE (ff378bda...)
import re
TITLE_LINES = ('Johann Heinrich Pestalozzi -', 'The Father of Pedagogy')   # his pattern, 25 Dec 21:50
CAPTIONS_FROM_WORD = True
CAPTION = {'image2.jpg': 'Carolinum Z\u00fcrich'}   # Word's caption; the PDF draws it a little lower than the others
MASK_WHITE = ['image30.jpg']   # the oval portrait stands on white: the white takes the page colour (his rule, 13, 19 Oct)
KEEP_SPELLING = ['Educationalization of the World']   # a published title

# (old, new, how many times): typos corrected (owner 27 Oct: correct all typos)
FIX = [
 ('historical predecessor the University', 'historical predecessor of the University', 1), ('of becoming Reformed pastor', 'of becoming a Reformed pastor', 1),
 ('\u201cPatriots\u201d whose goal', '\u201cPatriots\u201d, whose goal', 1), ('facing common people led him to switch', 'facing common people, which led him to switch', 1),
 ('When they were ill l nursed', 'When they were ill I nursed', 1), ('Frederic Froebel', 'Friedrich Fr\u00f6bel', 1),
 ('needs of each child. and should', 'needs of each child, and should', 1), ('Child-Cantered', 'Child-Centred', 1), ('guidance and support.\u2019', 'guidance and support.', 1),
 ('perception -through guided exploration- and', 'perception - through guided exploration - and', 1), ('P.110.', 'Pg. 110.', 1),
 ('activities, through s direct', 'activities, through direct', 1), ('to understanding the world', 'to understand the world', 1),
 ('(a stone, plant, a tool)', '(a stone, a plant, a tool)', 1), ('Principles of The Object', 'Principles of the Object', 1), ('Application in the classroom', 'Application in the Classroom', 1),
 ('and learned best when they were provided', 'and learn best when they are provided', 1), ('household in on his', 'household on his', 1), ('something can give.\u2019', 'something can give.\u201d', 1),
 ('teachers who practice', 'teachers who practise', 1), ('rather than as authoritarian figure', 'rather than as an authoritarian figure', 1),
 ('nature -the very things he was mocked for as a child- allowed', 'nature - the very things he was mocked for as a child - allowed', 1), ('learning is still felt', 'learning are still felt', 1),
 ('the document a range', 'the document presents a range', 1),
 ('Pestalozzi. \u2018Him we loved', 'Pestalozzi. Him we loved', 1), ('Letters on early Education', 'Letters on Early Education', 1),
 ('De la Chalatois\u2019', 'De la Chalotais\u2019', 1), ('\u2018fables\u2019 , nearly', '\u2018fables\u2019, nearly', 1), ('a brief introduction,', 'a brief introduction.', 1),
 ('Gabriel Compayre', 'Gabriel Compayr\u00e9', 1), # the six facts, his "yes" of 28 Dec 07:50 (the fourth is in POST_MAIN)
 ('in 1765 (aged 20)', 'in 1765 (aged 19)', 1), ('orphaned after the Napoleonic Wars', 'orphaned after the French invasion that year', 1),
 ('through the story of a fictional family, providing', 'through fourteen letters, providing', 1), ('between the ages of 5 and 7', 'between the ages of six and eight', 1), ('- Swansong. (1826)', '- Swan Song. (1826)', 1),
 # found by the reviewer, 27 Dec
 ('behind his transformative ideas', 'behind his trans\u00adforma\u00adtive ideas', 1),   # may break there: beside the wide street sign at 641 the line had wide holes
 ('locations associated in the town', 'locations associated with him in the town', 1), ('charitable organisation who created', 'charitable organisation that created', 1),
 ('One of the leading authorities on Pestalozzi, his website', 'He is one of the leading authorities on Pestalozzi; his website', 1), ('as needed, and to encourage dialogue', 'as needed, and encourage dialogue', 1),
 ('safe and valued, he believed', 'safe and valued; he believed', 1),
]
AR = 'https://archive.org/download/%s/%s.pdf'
LINKS = {   # Word's address -> the working or lasting one
 'https://infed.org/dir/welcome/johann-heinrich-pestalozzi-pedagogy-education-and-social-justice/': 'https://markksmith.net/books/',   # infed.org was taken offline in 2026 (page not found): its editor's page leads to the saved articles, as on 7.5
 'https://drive.google.com/drive/search?q=parent:10DA80oSsSqcrNNHMqIAvPyBX_E1wJczU': 'https://drive.google.com/drive/folders/10DA80oSsSqcrNNHMqIAvPyBX_E1wJczU',   # Word's address asks for a sign-in; this one opens the same folder for everyone
 'https://www.bruehlmeier.info/articles-in-english/pestalozzis-biography-for-children/?cookie-state-change=1787405855068': 'https://www.bruehlmeier.info/articles-in-english/pestalozzis-biography-for-children/',
 'https://dn790000.ca.archive.org/0/items/howgertrudeteach00pestuoft/howgertrudeteach00pestuoft.pdf': AR % (('howgertrudeteach00pestuoft',) * 2),
 'https://dn710602.ca.archive.org/0/items/lettersonearlye03pestgoog/lettersonearlye03pestgoog.pdf': AR % (('lettersonearlye03pestgoog',) * 2),
 'https://dn790008.ca.archive.org/0/items/pestalozzipestal00barnrich/pestalozzipestal00barnrich.pdf': AR % (('pestalozzipestal00barnrich',) * 2),
 'https://web.archive.org/web/20150101223942/http:/studentzone.roehampton.ac.uk/library/digital-collection/froebel-archive/lessons-on-objects/index.html': 'https://ursecure.roehampton.ac.uk/digital-collection/froebel-archive/lessons-on-objects/index.html',   # the same page at its present address
}


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    F = lambda h: list(BeautifulSoup(h, 'html.parser').contents)
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ')).strip()
    def one(sel, start, root=main):
        x = [p for p in root.select(sel) if T(p).startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    def fill(e, h):
        e.clear()
        for c in F(h): e.append(c)
    esc = lambda t: t.replace('&', '&amp;')
    UP = lambda t: '<span class="mm-wordrun" style="font-style:normal !important">%s</span>' % t
    A = lambda h, t: '<a href="%s" rel="noopener" target="_blank">%s</a>' % (esc(h), t)
    B = lambda h: '<a class="pdf" href="%s" rel="noopener" target="_blank">PDF</a>' % esc(h)
    BL = lambda t: '<span class="mm-hc-0432FF">%s</span>' % t
    for a in main.select('a[href]'):
        if a['href'] in LINKS: a['href'] = LINKS[a['href']]
    for r in main.select('.mm-row'):   # owner 28 Dec 07:55: the rows of 3 or 4
        k = len(r.select('img'))
        if k in (3, 4): r['class'] = r['class'] + ['mm-gap%d' % k]
    # ---- the essay
    e = one('p', 'He introduced the concept'); em = e.find_all('em'); h = e.decode_contents()
    h2 = h.replace('\u2018<em>Anschauung</em>,\u2019 (a', '\u2018<em>Anschauung</em>\u2019 (a').replace('<em>anschauung</em>', '<em>Anschauung</em>').replace('\u2018<em>intuition\u2019</em>', '\u2018<em>intuition</em>\u2019').replace('<em>sense</em> <em>perception</em>', '<em>sense perception</em>')
    h2 = re.sub(r'tasting\s*-\s*<em>Das Leben bildet ?/ ?It is life itself that educates- ?</em>', 'tasting - <em>Das Leben bildet / It is life itself that educates</em> - ', h2)
    assert 'tasting - <em>' in h2 and 'anschauung</em>' not in h2 and '</em>,\u2019 (a' not in h2; fill(e, h2)
    # the plaque: its lines are one text beside the image, as in Word
    p = one('p', 'Rescuer of the poor'); fl = one('p', 'The memorial plaque').find_previous_sibling('div'); assert 'mm-float' in fl['class']
    lines = [p] + [x for x in p.find_next_siblings('p')]; assert len(lines) == 9, len(lines)
    fill(p, '<br/>'.join(esc(T(x)) for x in lines)); p['class'] = ['mm-verse']
    for x in lines[1:]: x.decompose()
    p.insert_before(fl.extract()); fl['class'] = fl['class'] + ['mm-plaque', 'mm-vmid']
    # his own description: a quotation with its source, as the others
    p = one('p', '\u201cWhen I see him'); ul = p.find_next_sibling('ul')
    q = F('<blockquote class="pullquote"><p>\u201cWhen I see him with my eyes I feel he is a poor devil; and when I hear people talk of him I believe he is trying to empty the sea with a spoon.\u201d ' + UP('More than once he quotes Lavater, his old friend, now dead, who knew only too well his carelessness but also his abilities:') + ' \u201cI would not trust him to look after my henhouse,\u201d he had said; \u201cbut if I were king I would make him my first counsellor.\u201d</p><cite>- Silber, K., <em>\u2018Pestalozzi - The Man and His Work\u2019</em>. (1960)</cite></blockquote>')[0]
    assert re.sub(r'\W', '', T(p) + T(ul)) == re.sub(r'\W', '', T(q)), T(p); p.replace_with(q); ul.decompose()
    # the four headings with years: one form, the years 24 after the name (as a badge after a title)
    n_ = 0
    for h_ in main.select('h2.mm-hc-EE0000'):
        m = re.match(r'^(The .*?)\s+(\d{4})\s*-\s*(\d{4})$', T(h_))
        if m: n_ += 1; fill(h_, m[1] + ' <span class="mm-yr">%s - %s</span>' % (m[2], m[3]))
    assert n_ == 4, n_
    # ---- titles with their PDF badges and descriptions: each title an entry, 40 between entries, its description under it
    def title(start, html, badges=(), after='', root=main):   # html: the title; badges beside its last word; after: words after the badges
        p = [x for x in root.select('p,h2') if T(x).startswith(start)]; assert len(p) == 1, (start, len(p)); p = p[0]
        old = [a['href'] for a in p.select('a')]
        if p.name == 'h2': p.name = 'p'
        for k in ('style', 'data-tabx'): p.attrs.pop(k, None)
        p['class'] = ['mm-rt'] + (['mm-pdfend'] if badges else [])
        use = [old[i] for i in badges]
        if badges:
            m = re.match(r'^(.*?)([^\s<>]+)((?:</span>|</a>)*)$', html, re.S); assert m, html
            tail = m[3]; col = 'mm-hc-0432FF' in m[1] and tail == '</span>'
            head = m[1] + tail if col else m[1]
            word = BL(m[2]) if col else m[2] + tail
            html = head + '<span class="mm-bj">' + word + ''.join(B(u) for u in use) + ('<span class="mm-e"></span>' if len(use) > 1 or after else '') + '</span>' + after
        fill(p, html); return p, old
    d = main.select_one('#descriptions-of-pestalozzi')
    title('Glimpses of Pestalozzi', BL('Glimpses of Pestalozzi - Bringing to life the humanity and vision of Johann Heinrich Pestalozzi'), (0,), root=d)
    title('Description in a letter', BL('Description in a letter by Dr. Charles Mayo, who helped spread his ideas in England'), (0,))
    r = one('h2', 'Resources - Online').find_parent('section').find_next_sibling('section'); assert T(r.h2) == 'Arthur Br\u00fchlmeier'
    u = one('p', 'Johann Heinrich Pestalozzi - Photos', r).select('a')[1]['href']
    title('Johann Heinrich Pestalozzi - Photos', BL('Johann Heinrich Pestalozzi - Photos from Dr. Arthur Br\u00fchlmeier'), (0,), ' and in ' + A(u, 'Google Drive'), r)
    title('Pestalozzi\u2019s fundamental ideas', BL('Pestalozzi\u2019s fundamental ideas, by Dr. Arthur Br\u00fchlmeier'), (0,), root=r)
    r['id'] = 'arthur-bruhlmeier'
    # Pestalozzi International: its list of documents
    o = one('h2', 'Johann Heinrich Pestalozzi: An outline').find_parent('section'); pi = one('h2', 'Pestalozzi International').find_parent('section')
    h_ = o.h2; h_.name = 'p'; h_['class'] = ['mm-rt']
    for x in list(o.contents): pi.append(x.extract())
    o.decompose()
    for st in ('The life of Johann', "Background to education in Pestalozzi's time.", 'Pestalozzi and Education', 'Games in the spirit of Pestalozzi', 'Pestalozzi\u2019s fables (1797)', 'Pestalozzi\u2019s Influence', 'Organisations working in the name of Pestalozzi today', 'English language texts and websites about Pestalozzi'):
        full = 'The life of Johann Heinrich Pestalozzi' if st.startswith('The life') else st.rstrip('.')
        title(st, BL(full), (0,), root=pi)
    p = one('p', '\u2018Pestalozzi wrote 239', pi); a = p.find('a'); assert a.next_sibling == '\u2019'; a.next_sibling.replace_with('.\u2019'); p['class'] = ['mm-ragged']   # its long address: justified, the line above it had wide holes
    # no beige line directly above a red heading (his rule, 12 Nov)
    g = main.select('p.mm-gl'); assert len(g) == 2
    dividers = [x.extract() for x in g]
    c = one('p', 'Based at Yverdon'); u = c.select('a')[0]['href']; c['class'] = ['mm-pdfend']
    fill(c, 'Based at Yverdon-les-Bains (in French only), they\u2019ve created a walking tour of the locations associated in the town, ' + BL('\u2018In The Footsteps of ') + '<span class="mm-bj">' + BL('Pestalozzi\u2019.') + B(u) + '</span>')
    h_ = one('h2', 'James Andrews'); h_.br.decompose()
    title('Johann Heinrich Pestalozzi, part', BL('Johann Heinrich Pestalozzi') + ', part of the UNESCO series, \u2018Thinkers on Education.\u2019', (0,))
    title('The Story of Pestalozzi', BL('The Story of Pestalozzi') + ', another brief introduction.', (0,))
    title('Joseph Neef (1770', BL('Joseph Neef (1770-1854): a forgotten pioneer of applying phonetics and regularised phonic materials to the initial teaching of literacy in English'))
    p = one('p', '\u2018Joseph Neef was'); x = p.find_all(string=True)[-1]; assert str(x).endswith('approach\u2019.'); x.replace_with(str(x)[:-2] + '.\u2019')
    title('Pestalozzi, Precursor', BL('Pestalozzi, Precursor of Modern Popular Pedagogy and the Active School'), (0,))
    title('Bridging Industry', BL('Bridging Industry, Intellect, and Humanity: Pestalozzi\'s Enduring Legacy in the History of Education'), (0,))
    # ---- books
    b = one('h2', 'Resources - Books').find_parent('section'); bp = b.find_next_sibling('section'); assert T(bp.h2) == 'Pestalozzi'; bp['id'] = 'books-by-pestalozzi'
    title('How Gertrude', BL('How Gertrude Teaches Her Children') + ' 1801', (0, 1), root=bp)
    title('Reports on the', BL('Reports on the Establishment of an Institution for the Education of Children of the Poor.') + ' 1775-1778', root=bp)
    title('Letters on Early', BL('Letters on Early Education.') + ' 1826', (0, 1, 2), root=bp)
    ab = bp.find_next_sibling('section'); assert T(ab.h2) == 'Arthur Br\u00fchlmeier'; ab['id'] = 'books-by-arthur-bruhlmeier'
    n_ = [x for x in ab.select('p') if T(x).startswith('Pestalozzi and the Educ')]; assert len(n_) == 1; n_[0].decompose()   # by Daniel Troehler, not Bruehlmeier (his "yes", 28 Dec 07:50)
    ab.insert_after(F('<section class="section" id="books-by-daniel-trohler"><h2 class="mm-hc-EE0000">Daniel Tr\u00f6hler</h2><p class="mm-rt">' + BL('Pestalozzi and the Educationalization of the World.') + ' 2013</p></section>')[0])
    u = one('p', 'Head, Heart', ab).a['href']; title('Head, Heart', BL('Head, Heart and Hand. Education in the spirit of Pestalozzi.') + ' ' + A(u, '2010'), root=ab)
    title('Pestalozzi and Pestalozzianism', BL('Pestalozzi and Pestalozzianism: Life, Educational Principles, and Methods.') + ' 1859', (0,))
    u = one('p', '\u2018Lessons on Objects').a['href']; title('\u2018Lessons on Objects', BL('Lessons on Objects, As given to children between the ages of 5 and 7, in a Pestalozzian School at Cheam, Surrey.') + ' 1861 ' + A(u, 'here'))
    title('Pestalozzi and Elementary', BL('Pestalozzi and Elementary Education.') + ' 1908', (0,))
    u = one('p', 'Pestalozzi: The Man').a['href']; title('Pestalozzi: The Man', A(u, BL('Pestalozzi: The Man and His Work')) + '. 1960')
    gs = one('h2', 'Gerald Gutek').find_parent('section'); title('Pestalozzi and Education', BL('Pestalozzi and Education.') + ' 1968', root=gs)
    # ---- Photo Credits: one form for all, a full stop after each
    r = one('h2', 'Resources - Photo Credits').find_parent('section')
    for x in r.select('u,strong'): x.unwrap()
    st = r.select_one('.mm-set'); im = st.select_one('.mm-imgs').extract(); ps = [x.extract() for x in st.select('p')]; assert len(ps) == 3
    f = s.new_tag('div'); f['class'] = ['mm-float', 'mm-two']; f.append(im); st.insert_before(f)
    for x in ps: st.insert_before(x)
    st.decompose()
    def credit(start, lab, html):
        p = one('p', start, r); u = [a['href'] for a in p.select('a')]; p['class'] = ['mm-hanglab']; fill(p, '<span class="mm-lab">%s </span>' % lab + html(u))
    credit('Pestalozzi', 'Pestalozzi', lambda u: A(u[0], 'Francisco Javier Ramos') + ', <em>\u2018Portrait of the famous Swiss pedagogue ' + A(u[1], 'Johann Heinrich Pestalozzi') + '\u2019</em>. (1746-1827)')
    credit('Stans', 'Stans', lambda u: 'Konrad Grob, <em>\u2018' + A(u[0], 'Pestalozzi With the Orphans in Stans') + '\u2019</em>. (1879)')
    credit('Burgdorf Castle', 'Burgdorf Castle', lambda u: A(u[0], 'Roland Zumbuehl') + ', ' + A(u[1], '2014-Burgdorf-Schloss') + ', ' + A(u[2], 'CC BY-SA 4.0') + '.')
    credit('Plaque', 'Plaque', lambda u: A(u[0], 'WillYs Fotowerkstatt') + ', ' + A(u[1], 'Burgdorf Schloss Pestalozzitafel') + ', ' + A(u[2], 'CC BY 3.0') + '.')
    credit('Yverdon Castle', 'Yverdon Castle', lambda u: 'By ' + A(u[0], 'Roland Walliser') + '.')
    credit('Statue', 'Statue', lambda u: 'I took this photo in Yverdon-les-Bains, in 2014.')
    credit('Grave in Birr', 'Grave in Birr', lambda u: A(u[0], 'Roland Zumbuehl') + ', ' + A(u[1], 'Birr-Grab-Pestalozzi') + ', ' + A(u[2], 'CC BY-SA 3.0') + '.')
    c = one('p', 'This site is an excellent source'); L = c.find_all('a'); assert L[0].next_sibling == ', '; L[0].next_sibling.replace_with(' and ')
    main.smooth()
    for x in list(main.find_all(string=True)):
        if '\u00a0' in x: x.replace_with(x.replace('\u00a0', ' '))
    # owner 28 Dec 07:58 "in this section increase the space above each of the blue sub-headings" (Descriptions of Pestalozzi): 60, was 40
    k = 0; sec = one('h2', 'Descriptions of Pestalozzi').find_parent('section')
    while not T(sec).startswith('Resources - Online'):
        for x in sec.find_all(['h2', 'p'], recursive=False):
            if 'mm-hc-0432FF' in x.get('class', []) or 'mm-rt' in x.get('class', []): x['data-above'] = '60'; k += 1
        sec = sec.find_next_sibling('section')
    assert k == 7, k
    # owner 28 Dec 07:59 "remove the red lines from the resources section": every red name from Resources - Online on
    k = 0
    while sec is not None:
        for x in sec.find_all('h2', recursive=False):
            if 'mm-hc-EE0000' in x['class']: x['class'] = x['class'] + ['mm-noline']; k += 1
        sec = sec.find_next_sibling('section')
    assert k > 15, k
    # owner 28 Dec 08:00 "add a divider above Pestalozzi International"
    one('h2', 'Pestalozzi International').find_parent('section').find_previous_sibling('section').append(dividers[0])
    # owner 28 Dec 08:00 "add a divider above Centre of Information and Research on Pestalozzi"
    one('h2', 'Centre of Information').find_parent('section').find_previous_sibling('section').append(dividers[1])
    # quotation marks all curly; the marks that Word sets inside or outside the italics stand together
    for t in list(main.find_all(string=True)):
        if t.parent.name != 'script' and '"' in t:
            v = str(t); pr = t.find_previous(string=True); before = str(pr)[-1:] if pr is not None and pr.find_parent('p') is t.find_parent('p') else ' '
            v = ''.join(('\u201c' if (v[i - 1] if i else before) in ' \u00a0(\u2018[' or (i == 0 and t.find_parent('p') is not None and T(t.find_parent('p')).startswith(v.strip()[:20])) else '\u201d') if c == '"' else c for i, c in enumerate(v)); t.replace_with(v)
    for o, w, k in FIX:
        n = 0
        for t in list(main.find_all(string=True)):
            if t.parent.name != 'script' and o in t:
                n += t.count(o); t.replace_with(t.replace(o, w))
        assert n == k, (o, n)


# an entry with its badges: the badges as the template's, the next entry 40 below as every entry (as on 7.5)
_E = 'html body main p.mm-pdfend'
_B = 'html:not(#mm-q):not(#mm-r):not(#mm-s):not(#mm-t):not(#mm-u) body main '
CSS = ('%s{text-align:left !important}%s .mm-bj{white-space:nowrap}%s a.pdf{display:inline-block;vertical-align:.12em;font-family:var(--sans,sans-serif);font-size:11px;font-weight:400;letter-spacing:.06em;line-height:1;padding:4px 6px;border:1.5px solid #0563C1;border-radius:2px;color:#0563C1 !important;text-decoration:none !important}'
       '%s .mm-bj > a.pdf{margin-left:24px}%s a.pdf:hover{background:#0563C1;color:#fff !important}' % ((_E,) * 5)
       + 'html body main p.mm-rt{text-align:left !important}'
       + 'html body main h2.mm-hc-EE0000 a{color:inherit !important}'   # a linked red name stays red, as in Word
       + _B + 'p.mm-verse{text-align:left !important;text-indent:0 !important}'
       + '@media (min-width:1024px){' + _B + '.mm-float.mm-plaque{margin-right:calc(58% - 151px) !important}}'   # Word stands the plaque beside its translation, 42% across
       + _B + '.mm-float.mm-two .mm-imgs{display:flex !important;flex-direction:row !important;flex-wrap:nowrap !important;gap:24px !important}'
       + _B + 'h2 .mm-yr{margin-left:20px;white-space:nowrap}' + _B + 'p:is(.mm-ragged,.mm-hanglab){text-align:left !important}' + _B + 'p.mm-pdfend .mm-e{display:inline-block;width:6px}')

_B2 = 'html:not(#mm-q):not(#mm-r):not(#mm-s):not(#mm-t):not(#mm-u) body main '
# owner 28 Dec 2026 07:55 "rows with 3 or 4 photos : increase the gap by 50%": 57.6, was 38.4 (48 at 1024, was 32); on tablets 24, was 16, where the row has room for it
_R = _B2.replace('body main', ':not(#mm-v) body main').replace(' :not', ':not')
_g = lambda k: _R + '.mm-row.' + k + ',' + _R + '.mm-row.' + k + ' .mm-imgs'
CSS += ('@media (min-width:831px){' + _g('mm-gap3') + '{column-gap:min(57.6px,4.6875vw) !important}}@media (min-width:1000px){' + _g('mm-gap4') + '{column-gap:min(57.6px,4.6875vw) !important}}'
        '@media (min-width:720px) and (max-width:830px){' + _g('mm-gap3') + '{column-gap:24px !important}}'
        + _B2 + '.mm-float.mm-plaque .pim{height:220px !important;width:151px !important}'   # owner 08:23 "make the plaque 220 high, centred on the first and last lines of the memorial"
        + _B2 + 'section > h2.mm-noline{border-bottom:0 !important}')   # owner 07:59
