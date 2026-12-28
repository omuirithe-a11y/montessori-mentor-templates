# 7.7 Friedrich Froebel - page settings (28 Dec 2026), Education template
# Word: Drive 1IRQM75-B0asyUYxhk9cu_uH0uewYX7QS (e78785f8...); PDF 1Vy14oTJt5-u5HokJhSQJWT1dlKGmF9wZ (93b39de5...)
import re, copy
TITLE_LINES = ('Friedrich Fröbel -', 'Originator of the Kindergarten')   # his pattern, 25 Dec 21:50
CAPTIONS_FROM_WORD = True
KEEP_DIVIDERS = True   # built while dividers above red names were a rule (removed 28 Dec 21:54): this page keeps them
MASK_WHITE = ['image12.jpg', 'image14.jpg', 'image13.jpg', 'image21.png', 'image67.jpg', 'image68.jpg', 'image73.jpg', 'image72.jpg', 'image71.jpg', 'image74.jpg', 'image84.jpeg']   # objects on white (his rule, 4, 13, 19 Oct)
KEEP_SPELLING = ['itself is organized']   # inside a quotation

# (old, new, how many times): typos corrected (owner 27 Oct: correct all typos). Run after the Fröbel spelling and the curly marks
FIX = [
 ('connection to nature. but also', 'connection to nature, but also', 1), ('nature because a source of wisdom and inspiration and this', 'nature became a source of wisdom and inspiration, and this', 1),
 ('‘‘The Education of Man’, P. 8.', '‘The Education of Man’, Pg. 8.', 1), ('Edition, p. 40.', 'Edition, Pg. 40.', 1), ('Pg. 40. 1896.', 'Pg. 40. 1896', 1), ('Moore, p.116.', 'Moore, Pg. 116.', 1), ('of Man’, p. 55', 'of Man’, Pg. 55', 1), (', p. 88', ', Pg. 88', 1),
 ('the 500km from', 'the 500 km from', 1), ('less than 80km', 'less than 80 km', 1), ('weeks) and after a fortnight', 'weeks), and after a fortnight', 1),
 ('hands -intellectual, emotional, and physical development- aligned', 'hands - intellectual, emotional, and physical development - aligned', 1),
 ('at the University in Gottingen and Berlin', 'at the universities in Göttingen and Berlin', 1), ('The he shouted', 'Then he shouted', 1), ('institution be called.”', 'institution be called.’”', 1),
 ('fostered creativity, problem-solving, and developed', 'fostered creativity and problem-solving, and developed', 1), ('at this stage.. It', 'at this stage. It', 1), ('all that is good.', 'all that is good.”', 1),
 ('teach and educate.“', 'teach and educate.”', 1), ('who he trained as skilled guides who nurture', 'whom he trained as skilled guides to nurture', 1),
 ('methods -and the radical', 'methods - and the radical', 1), ('Julius Fröbel- as a threat', 'Julius Fröbel - as a threat', 1), ('and the monarchy and in August 1851 they', 'and the monarchy, and in August 1851 they', 1),
 ('unemployment in Germany. Marienthal', 'unemployment in Germany, Marienthal', 1), ('there were. [...]. Here', 'there were. [...] Here', 1), ('Frederic Fröbel’s birthday', 'Friedrich Fröbel’s birthday', 1),
 (' i.e. Fröbel invented', ', i.e. Fröbel invented', 1), ('Froebel.web', 'Froebel Web', 1), ('umderneath', 'underneath', 1), ('Kommt lasst uns', 'Kommt, lasst uns', 1), ('Come let us live', 'Come, let us live', 1),
 ('Inus, the second', 'Thus, the second', 1), ('incarnate-Hegel for tots--and', 'incarnate - Hegel for tots - and', 1),
 ('‘House above the cellar,’ which', '‘House above the cellar’, which', 1), ('of a kindergarten is now a', 'of a kindergarten, is now a', 1), ('14.1-kilometer', '14.1-kilometre', 1), ('linear meters', 'linear metres', 1),
 (', and have an informative', ', and has an informative', 1), ('for the use by students', 'for use by students', 1), ('Sonntagsblatt“', 'Sonntagsblatt”', 1), ('“ (Friedrich Fröbel’s weekly', '” (Friedrich Fröbel’s weekly', 1),
 ('website have detailed', 'website has detailed', 1), (', and have this to say', ', and has this to say', 1), ('including a the', 'including the', 1), ('how Froebel the intended they', 'how Froebel intended they', 1),
 ('a series interesting', 'a series of interesting', 1), ('inspired new a design', 'inspired a new design', 1), ('Froebel’s’ Gifts', 'Froebel’s Gifts', 1), ('(10 minute)', '(10-minute)', 1),
 ('Realm, by George', 'Realm’, by George', 0), ('Thuringer Forest', 'Thuringian Forest', 1), ('Frederich and Luise', 'Friedrich and Luise', 1), ('Fröbels Course', 'Fröbel’s Course', 1),
 ('(3edonation)', '(3rd donation)', 1), ('(4edon)', '(4th donation)', 1), ('Castle in 1930', 'Castle in 1830', 1),   # the date is printed under the engraving: "Das Schloss von Yverdon um 1830"
 # found by the reviewer, 28 Dec
 ('and fabric cutting and a page', 'and fabric cutting’, and a page', 1), ('with Fröbel, as does', 'with Fröbel, as is', 1), (', has some advice on', ' has some advice on', 1), ('community, and nature and he strove', 'community, and nature, and he strove', 1),
 (', by Tina Bruce', ', by Tina Bruce.', 1), (', by Patsy Stafford', ', by Patsy Stafford.', 1), ('Marenholtz-Buelow', 'Marenholtz-Bülow', 1),
 # facts, his answers of 28 Dec 10:13
 ('On August 24, 1850', 'On August 4, 1850', 1), ('an event with 300 children and more than 25 children', 'an event with more than 300 children and 25 adults', 1), 
 ('to this day as the Fröbel School', 'to this day as the Free Fröbel School', 1),   # his words, 28 Dec 10:44
 ('Evelyn Lawrence. ', 'Evelyn Lawrence, ', 1),
]
AR = 'https://archive.org/download/%s/%s.pdf'
UR = 'https://ursecure.roehampton.ac.uk/digital-collection/froebel-archive/%s/index.html'
def LINK(u):   # Word's address -> the working or lasting one
    if u.startswith('file:') and 'froebelian-principles' in u: return 'https://www.froebel.org.uk/about-us/froebelian-principles'   # an address on his own computer
    if u.startswith('file:') and 'Singing' in u: return 'https://files.froebel.org.uk/production/documents/pamphlets/FT_Singing-with-young-children_pamphlet_Nov25.pdf'   # the same pamphlet on the Trust's site
    if u.startswith('https://vdoc.pub/'): return 'https://archive.org/details/isbn_9780024035455'   # the site is gone (domain for sale): the same book, Roopnarine and Johnson, at the Internet Archive
    if 'silverchair.com' in u: return 'https://direct.mit.edu/books/oa-monograph/chapter-pdf/2232969/c000500_9780262370653.pdf'   # Word's address expires and led to the notes; this is the chapter
    if u.startswith('http://www.bundesarchiv.de'): return 'https://www.bundesarchiv.de/en/'
    if 'web.archive.org' in u and 'froebel-songs-games' in u: return UR % 'froebel-songs-games'
    if 'web.archive.org' in u and 'pedagogics-kindergarten' in u: return UR % 'pedagogics-kindergarten'
    if 'motherplaynurser00froe' in u: return AR % (('motherplaynurser00froe',) * 2)
    if 'autobiographyoff00fruoft' in u: return AR % (('autobiographyoff00fruoft',) * 2)
    if 'in.ernet.dli.2015.168719' in u: return 'https://archive.org/download/in.ernet.dli.2015.168719/2015.168719.Mother-Play-And-Nursery-Songs-Poetry-Music-And-Pictures.pdf'
    return re.sub(r'\?utm_source=.*$', '', u)


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    F = lambda h: list(BeautifulSoup(h, 'html.parser').contents)
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ').replace('–', '-')).strip()
    def one(sel, start, root=main, k=1):
        x = [p for p in root.select(sel) if T(p).startswith(start)]; assert len(x) == k, (start, len(x)); return x[0]
    def fill(e, h):
        e.clear()
        for c in F(h): e.append(c)
    def sec(name, k=1, i=0):
        x = [h.find_parent('section') for h in main.select('h2') if T(h) == name]; assert len(x) == k, (name, len(x)); return x[i]
    for a in main.select('a[href]'): a['href'] = LINK(a['href'])
    for a in main.select('a.mm-nou'): a['class'] = [c for c in a['class'] if c != 'mm-nou']
    for x in main.select('span.mm-wcol'):   # red and blue by their class
        m = re.search(r'(EE0000|0432FF)', x.get('style', ''), re.I)
        if m: x['class'] = ['mm-hc-' + m[1].upper()]; del x['style']
    for x in main.select('a > span.mm-wcol'): x.unwrap()   # links in one colour
    for r in main.select('.mm-row'):   # as he set it on 7.6, 28 Dec 07:55: the rows of 3 or 4
        k = len(r.select('img'))
        if k in (3, 4): r['class'] = r['class'] + ['mm-gap%d' % k]
    main.smooth()
    # curly marks everywhere; the words themselves unchanged
    for bl in main.select('p,h2,li,figcaption,cite'):
        if bl.find(['p', 'cite']) is not None: continue
        prev = ' '
        for t in list(bl.find_all(string=True)):
            v = str(t).replace('\u00a0', ' '); o = ''
            for i, c in enumerate(v):
                if c in '\'"':
                    op = prev in ' (\u2018\u201c[-' or prev.isspace(); c = {'"': '\u201c\u201d', "'": '\u2018\u2019'}[c][0 if op else 1]
                o += c; prev = c
            if o != str(t): t.replace_with(o)
    # ---- Fröbel in his own text; published titles, names of organisations and quoted words keep their spelling
    KEEP = ['Froebel Web', 'Froebel.web', 'Froebel College', 'Reminiscences of Froebel', 'Autobiography of Friedrich Froebel', 'Froebel Gifts website', 'Froebel 101', 'Taisce Froebel']
    names = ('Resources - Quotations',)
    allsec = main.select('section'); green = [i for i, x in enumerate(allsec) if x.h2 is not None and T(x.h2) == 'Resources - Quotations'][0]
    own = []
    for x in allsec[:green]: own += [e for e in x.select('p,h2,figcaption,td,th') if e.find_parent('blockquote') is None]
    own = [e for e in own if not T(e).startswith('‘All that Middendorf')]
    own += main.select('figcaption')
    own += [c for c in main.select('cite') if T(c).startswith('- Friedrich Froebel')]
    for st in ('A selection from the book', 'Froebel’s reflections after', 'The house where Froebel', 'The Froebel House in Griesheim', 'There is a wonderfully detailed', 'In June 1817', 'Frôbel moved here', 'Based in Maynooth', 'Resources - Froebel’s Gifts', 'The archive of the BBF',
               'Online exhibition based', 'The Pestalozzi-Fröbel Association', 'Photo of the house', 'The Froebel Table', 'Froebel’s grave', 'Friedrich Froebel, Father of Kindergarten'): own.append(one('p,h2', st))
    # the Froebel Gifts paragraph: his own sentences after the quotation
    for e in own:
        for t in list(e.find_all(string=True)):
            if t.find_parent('a') is not None and T(t.find_parent('a')).startswith(('Bad-Lieb', 'Reminis')): continue
            v = str(t)
            if T(e).startswith('Friedrich Froebel, Father'): v = v.replace('associated with Froebel', 'associated with Fröbel')
            elif T(e).startswith('Based in Maynooth'): v = v.replace('linked to Froebel are', 'linked to Fröbel are')
            else:
                for i, k in enumerate(KEEP): v = v.replace(k, '\x00%d\x00' % i)
                v = re.sub('Froebel|Frôbel|Frobel', 'Fröbel', v)
                for i, k in enumerate(KEEP): v = v.replace('\x00%d\x00' % i, k)
            if v != str(t): t.replace_with(v)
    p = one('p', '‘Researching the Froebel'); n = 0
    for t in p.find_all(string=True):
        if 'All of the Froebel Gift' in t: t.replace_with(t.replace('All of the Froebel Gift', 'All of the Fröbel Gift')); n += 1
    assert n == 1
    # ---- the essay
    p = one('p', 'He returned to Thuringia'); h = p.decode_contents()
    h2 = h.replace('‘<em>Care, Playing and Activity Institute’ </em>in', '<em>‘Care, Playing and Activity Institute’</em> in').replace('(<em>“Institute where small children are occupied”),</em>', '(<em>“Institute where small children are occupied”</em>),'); assert h2.count('</em>),') == 1 and 'Institute’</em> in' in h2; fill(p, h2)
    # his new text of 28 Dec 10:18
    u = p.a['href']; fill(p, 'He returned to Thuringia in 1816 and the following year opened a school in Keilhau for children aged 7+ (which exists to this day, now named the Keilhau Free Fröbel School) and spent the next 15 years teaching, refining his philosophy and writing: in 1826 he published <em>‘The Education of Man.’</em> In 1831 he moved to Switzerland (the Keilhau school stayed open under Barop) but five years later he returned to Germany and in 1837 he opened a <em>‘Care, Playing and Activity Institute’</em> in Bad Blankenburg, which he referred to as a <em>Kleinkinderbeschäftigungsanstalt</em> (<em>“Institute where small children are occupied”</em>), but for some reason he was dissatisfied with this snappy label and sought another. The story is told <a href="%s" rel="noopener" target="_blank">by his friend Barop</a>:' % u)
    # his words, 28 Dec 10:32: the house "in line with the second paragraph"
    p = one('p', 'Fröbel’s formal education'); fl = one('figcaption', 'The house where').find_parent('div', class_='mm-float'); p.insert_before(fl.extract())
    # his updated PDF of 28 Dec 10:39: five sub-headings are red headings now
    for st in ('Early Life and Influences', 'Influence of Pestalozzi', 'The Development of the Kindergarten', 'Fröbel’s Educational Philosophy', 'Influence and Legacy'):
        h = sec(st).h2; assert 'mm-hc-0432FF' in h['class'], h; h['class'] = ['mm-hc-EE0000']
    # his words, 28 Dec 10:36: "The curriculum centred on ..." a new paragraph
    p = one('p', 'Fröbel stressed the importance'); h = p.decode_contents(); i = h.index(' The curriculum centred on hands-on'); q = F('<p></p>')[0]; fill(q, h[i + 1:]); fill(p, h[:i]); p.insert_after(q)
    c = one('cite', '- Autobiography of'); c.em.unwrap()
    p = one('p', 'In the United States, National'); [e.unwrap() for e in p.find_all('em') if T(e) == 'and']; n = one('p', 'In the United States, National').find(string=re.compile(r'^ i\.e\.')); assert n
    # his death: two paragraphs as in Word, the narrator upright, the quoted words in italics
    a = one('p', '‘All that Middendorf'); q = one('blockquote', '“Even in death'); E = lambda t: '<em>%s</em>' % t
    was = re.sub(r'\W', '', T(a) + T(q))
    fill(a, '‘All that Middendorf told her of Froebel’s death and his funeral must be read in her <em>“Reminiscences.”</em> Nothing more touching and at the same time more elevating can be imagined: ' + E('“As a child, Friedrich Froebel, the friend of children and the apostle of child-happiness, fell asleep. Without a struggle and without pain ended a life which never for a moment had had an egotistical thought but which had been entirely dedication to mankind and childhood.”'))
    b = F('<p>' + E('“Even in death,”') + ' Middendorf told her, ' + E('“no trace of pain was to be seen on Froebel’s face. A holy earnestness and inward cheerfulness shone from it. It was as if his gaze had turned inwards and had only left a sweet and happy smile. The countenance showed an extraordinary tenderness; the lips were slightly opened as if the mouth wanted to speak of the secrets of the other world: ‘I now see in light, what I have seen indistinctly till now. Believe and follow the truth, it guides you to freedom and to bliss,’”') + ' and softly she added, once more, ' + E('“Thus I, too, should wish to die.”') + '’</p>')[0]
    assert re.sub(r'\W', '', T(a) + T(b)) == was; q.replace_with(b)
    # Weston: the quotation in double marks, as the others
    q = one('blockquote p', '‘His views on'); t = q.find(string=True); t.replace_with('“' + str(t)[1:]); t = q.find_all(string=True)[-1]; assert str(t).rstrip().endswith('splendidly!’'); t.replace_with(str(t).rstrip() + '”')
    # ---- resources: each title an entry, 40 between entries, its description 22 under it, the badges beside its last word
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
    p = one('p', 'Taisce Froebel PDF'); u = p.select_one('a.pdf')['href']; fill(p, '<span class="mm-hc-0432FF">Taisce Froebel</span> <a href="%s">PDF</a>' % u); entry('Taisce Froebel PDF')
    p = one('p', 'Friedrich Fröbel’s Course of'); fill(p, '<span class="mm-hc-0432FF">Friedrich Fröbel’s Course of Paper-Cutting.</span> 1889')
    for st in ('Froebel Archive Digital Collection', 'Berlin Legacy of', 'Friedrich Fröbel’s Course of', 'Friedrich Froebel: The Inventor', 'Friedrich Froebel, Father', 'Impressions of Keilhau', 'A Froebelian Practice Guidance Paper', '‘EYFS Best', 'The Giant Whose', 'Friedrich Froebel - His life',
               'The importance of play for', 'Learning Through Play', 'The Voice of Early', 'Froebel’s Theory of Play', 'Revisiting Friedrich', 'Froebel, Steiner and', 'Some implications', 'Friedrich Froebel: a path', 'Froebel’s Songs and Games', 'The Songs and Music', 'Mother-Play And', 'Theory to Practice',
               'Songs, Rhymes and', 'A Froebelian Approach', 'Froebel Gifts: What', 'Froebel Kindergarten Gift 2', '‘Fröbel and the Gifts', 'The Seed-Bed', 'A Froebelian practice guidance paper', 'Can you learn the design', 'Original kindergarten', 'Froebel at MIT', 'Shape Grammars: Seven', 'Shape Grammars - Kind',
               '‘Inheriting', 'Can You Learn the Design', 'Froebel Kindergarten Gifts -', 'Learning By Doing', 'Froebel’s’ Gifts', 'Who was Froebel', 'The Education of Man, translated', 'Autobiography of Friedrich Froebel, translated', 'Pedagogics of', 'Irene Lilley', 'Norman Brosterman, ', 'Peter Weston, ', 'Joe Frost', 'Evelyn Lawrence', 'Tina Bruce, ', 'Helen Tovey', 'Joachim Liebschner, ', 'Tamar Zinguer'): entry(st)
    e = entry('Course of paper-plaiting', k=2, i=0)
    p = one('p', '‘EYFS Best'); t = p.find(string=re.compile('‘')); t.replace_with(t.replace('‘', '', 1))
    # the marks of titles in one colour with the title
    p = one('p', '‘Inheriting'); us = [a['href'] for a in p.select('a')]; assert len(us) == 2; fill(p, '<span class="mm-hc-0432FF">‘Inheriting Froebel’s Gifts’</span> is <a href="%s" rel="noopener" target="_blank">Episode 492</a> of ‘99percentinvisible’, a podcast focused on <a href="%s" rel="noopener" target="_blank">architecture and design</a>.' % tuple(us))
    p = one('p', 'A chapter from'); u = p.a['href']; fill(p, 'A chapter from the book ‘<a href="%s" rel="noopener" target="_blank">Shapes of Imagination: Calculating in Coleridge’s Magical Realm</a>’, by George Stiny.' % u)
    p = one('p', 'The Froebel Gifts website'); x = p.select_one('.mm-hc-EE0000'); x.string = 'Froebel Gifts'; x.insert_after(' ')
    p = one('p', '‘‘The leading'); p.em.decompose(); t = p.find(string=True); t.replace_with('‘' + str(t).lstrip('‘'))
    p = one('p', 'Fröbel moved here'); t = p.find_all(string=True)[-1]; assert str(t).strip() == ','; t.replace_with('.')
    p = one('p', 'Promotes research')
    # the Pestalozzi-Fröbel Association begins an entry of its own
    p = one('p', 'The Pestalozzi-Fröbel Association'); p['class'] = ['mm-rt']; p.span.string = T(p.span); p.span.insert_after(' ')
    # books: the year after the title, one form
    b = sec('Resources - Books')
    for p in b.select('p'):
        h = p.decode_contents(); h2 = re.sub(r'<span class="mm-t">\s*</span>', ' ', h); h2 = re.sub(r'\s+</em>', '</em> ', h2); h2 = re.sub(r'[\s\u00a0]+', ' ', h2)
        h2 = re.sub(r'</em>\.? ((?:18|19|20)\d\d)', r'</em>. \1', h2); fill(p, h2.strip())
    for st, en in (('Froebel USA', 'Resources'), ('EBSCO', 'Bibliography'), ('The Froebel Trust', 'Reading list')):
        p = one('p', st, b); u = p.a['href']; p.attrs.pop('style', None); p['class'] = ['mm-src']; fill(p, '<span class="mm-lab"><span class="mm-hc-EE0000">%s</span> </span><a href="%s" rel="noopener" target="_blank">%s</a>' % (st, u, en))
    p = one('p', 'The Education of Man, translated', b); h = p.decode_contents(); assert h.endswith('</a> 1826'); fill(p, h[:-5] + '. 1887')   # his "change", 28 Dec 10:13
    p = one('p', 'Tamar Zinguer', b); a = p.a['href']; fill(p, 'Tamar Zinguer, <em>Architecture in Play: Intimations of Modernism in Architectural Toys</em>. 2015, reviewed <a href="%s" rel="noopener" target="_blank">here</a>' % a)
    one('p', 'The Voice of Early').append('.')
    p = one('p', 'There is a wonderfully'); x = p.find(string=re.compile('reads, “$')); x.replace_with(str(x)[:-1]); p.em.insert(0, '“')
    x = [e for e in main.select('p') if T(e).startswith('“Even in death')][0].find_all(string=True)[-1]; assert str(x) == '’'; x.replace_with('\u200a’')
    r7 = one('p', 'Friedrich Fröbel’s Course of').find_next('div', class_='mm-row'); r7['class'] = r7['class'] + ['mm-gap7']
    f = b.select_one('.mm-float'); b.h2.insert_after(f.extract())   # beside the first lines, as in Word
    p = one('p', 'There are many detailed', b); p['data-above'] = '40'
    # photo credits
    r = sec('Photo Credits')
    for nm in ('Friedrich and Luise', 'Frederich and Luise', 'Friedrich Fröbels Course', 'Friedrich Fröbel’s Course', 'Course of paper-plaiting'):
        for h in [h for h in main.select('h2,p') if T(h).startswith(nm)]:
            q = h.find_parent('section')
            if q is r or q in r.find_all_previous('section'): continue
            h.name = 'p'; h['class'] = ['mm-rt']; inner = h.decode_contents(); fill(h, '<span class="mm-hc-0432FF">%s</span>' % inner)
            for c in list(q.contents): r.append(c.extract())
            q.decompose()
    for st in ('The Froebel Table', 'The Fröbel Table', 'Professor Francis', 'By Lynn J.'):
        for p in main.select('p'):
            if T(p).startswith(st) and not st.startswith('The'): p['data-above'] = '22'   # belongs to the entry above it, as in Word
    for a in r.select('a'):
        if T(a).startswith('http'): a['class'] = ['mm-url']
    p = [p for p in r.select('p') if 'Luise' in T(p)][0].find_next_sibling('p'); p['data-above'] = '22'
    # the table in Word's colours: red numbers, blue headings
    tb = main.select_one('table')
    for c, q in [(c, 'mm-hc-0432FF') for c in tb.select('th')] + [(x.td, 'mm-hc-EE0000') for x in tb.select('tbody tr')]: fill(c, '<span class="%s">%s</span>' % (q, T(c)))
    # his words, 28 Dec 10:35: the source link on the last line of the table, at the right margin
    p = one('p', 'Source'); u = p.a['href']; assert T(p) == 'Source'; c = tb.select('tbody tr')[-1].find_all('td')[-1]; c['class'] = ['mm-src-end']; c.append(' '); c.append(F('<a href="%s" rel="noopener" target="_blank">Source</a>' % u)[0]); p.decompose()
    # one caption over two images in Word: its words divided between the two
    c = one('figcaption', 'Yverdon Castle in 1930'); f1 = c.find_parent('figure').find_previous_sibling('figure'); x = s.new_tag('figcaption'); x.string = 'Yverdon Castle in 1930 ...'; f1.append(x); c.string = '... and today.'   # his words, 28 Dec 10:33
    # the school's name under the school, not under the plaque beside it
    c = one('figcaption', 'Keilhau Free'); f1 = c.find_parent('figure').find_previous_sibling('figure'); f1.append(c.extract())
    for x in main.select('cite .mm-t, blockquote .mm-t'): x.replace_with(' ')
    main.smooth()
    for c in main.select('cite'):
        for y in list(c.find_all(string=True)): y.replace_with(re.sub(r'\s+', ' ', str(y)))
    # his words, 28 Dec 10:42: "A selection from the book - divider above this section"; "Rita Kramer - add divider above, remove divider below" (Word's line)
    g = main.select('p.mm-gl'); assert len(g) == 1; g = g[0].extract(); sec('Rita Kramer').find_previous_sibling('section').append(g)
    one('p', 'A selection from the book').insert_before(copy.copy(g))
    # his words, 28 Dec 10:52: "in the resources sections, add dividers between all elements/categories/organisations/etc (i.e. in red) but do not place a divider below or above a red or green line"
    on = False; k = 0
    for x in main.select('section'):
        h = x.h2
        if h is not None and T(h) == 'Resources - Quotations': on = True
        if not on: continue
        pv = x.find_previous_sibling('section')
        if h is not None and 'mm-hc-EE0000' in h['class'] and x.find(True) is h and not (len(pv.find_all(True, recursive=False)) == 1 and pv.h2 is not None and 'mm-hc-00B050' in pv.h2['class']):
            last = pv.find_all(True, recursive=False)[-1]
            if 'mm-gl' not in last.get('class', []): pv.append(copy.copy(g)); k += 1
    p = one('p', 'The Pestalozzi-Fröbel Association'); p.insert_before(copy.copy(g)); print('dividers added', k + 1)
    # his words, 28 Dec 10:53: a caption under the image of the letters
    fg = sec('Resources - Articles').select('.mm-float figure'); assert len(fg) == 1; x = s.new_tag('figcaption'); x.string = 'A sample of Fröbel’s handwriting'; fg[0].append(x)
    # his words, 28 Dec 10:58, on the distance between the blue sections of Resources - Articles: "increase the 40 to 50"
    x = sec('Resources - Articles'); k = 0
    while x.h2 is None or T(x.h2) != 'Resources - Music, Songs, Finger-Plays, etc.':
        for e in x.select('p.mm-rt'):
            if k: e['data-above'] = '50'
            k += 1
        x = x.find_next_sibling('section')
    assert k == 15, k
    # his words, 28 Dec 11:36: "make it 50 in all resources sections without dividers": Music and Books too (Articles above); the sections with dividers keep 40
    for nm, end, kn in (('Resources - Music, Songs, Finger-Plays, etc.', 'Resources - Fröbel’s Gifts', 6), ('Resources - Books', 'Photo Credits', 16)):
        x = sec(nm); k = 0
        while x.h2 is None or not T(x.h2).startswith(end):
            assert not x.select('p.mm-gl')
            for e in x.select('p'):
                if 'mm-rt' in e.get('class', []) or 'mm-src' in e.get('class', []) or e.get('data-above') == '40':
                    if k: e['data-above'] = '50'
                    k += 1
            x = x.find_next_sibling('section')
        print('fifty', nm, k); assert k == kn, (nm, k)
    # his words, 28 Dec 11:37: "did you only add one stamp?": his whole picture of the two stamps, as he sent it
    import base64, os
    i = main.select_one('img[data-name="image82.jpg"]'); i['data-name'] = 'two-stamps.jpg'
    i['src'] = 'data:image/jpeg;base64,' + base64.b64encode(open(os.path.join('/home/claude/mm/pages/friedrich-froebel-images', 'two-stamps.jpg'), 'rb').read()).decode()
    i.parent['style'] = 'aspect-ratio:%.5f' % (953 / 409)
    r = i.find_parent('div', class_='mm-row'); r['class'] = r['class'] + ['mm-wide3']   # 28 Dec 13:15: found by preview_gate.py on tablets
    # his words, 28 Dec 11:38: "make Frobel's desk 220"
    i = main.select_one('img[data-name="image85.jpg"]'); i.find_parent('div', class_='mm-float')['class'] = ['mm-float', 'mm-desk']
    # his words, 28 Dec 11:39: "add brackets around all book dates"
    k = 0
    for e in sec('Resources - Books').select('p') + [one('p', 'Friedrich Fröbel’s Course of Paper-Cutting. 1889')]:
        for x in e.find_all(string=re.compile(r'\b(18|19|20)\d\d\b')):
            y, c = re.subn(r'(?<=\. )((?:18|19|20)\d\d)\b|^(\s*)((?:18|19|20)\d\d)\b', lambda m: '(%s)' % m[1] if m[1] else '%s(%s)' % (m[2], m[3]), str(x))
            if c: x.replace_with(y); k += c
    print('brackets', k, [T(e) for e in sec('Resources - Books').select('p')]); assert k == 12, k
    # his words, 28 Dec 11:53, on the row of five under "Kommt, lasst uns ...": "increase the gap between these photos by 50%"
    r = [e for e in main.select('blockquote') if T(e).startswith('“Kommt')][0].find_next('div', class_='mm-row'); assert len(r.select('img')) == 5; r['class'] = r['class'] + ['mm-gap5']
    # his words, 28 Dec 11:55, with two pictures (Froebel at MIT ... Who was Froebel): "make the spacing above those blue headings 50"
    L = main.select('p.mm-rt'); i0 = [k for k, e in enumerate(L) if T(e).startswith('Froebel at MIT')][0]; i1 = [k for k, e in enumerate(L) if T(e).startswith('Who was Froebel and')][0]; assert i1 - i0 == 8, (i0, i1)
    for e in L[i0:i1 + 1]: e['data-above'] = '50'
    # his words, 28 Dec 12:13, on Friedrich Fröbel’s Course of Paper-Cutting and Course of paper-plaiting in Photo Credits: "make the spacing under the captions 40 also, and make the spacing above the two captions 50"
    k = 0
    for e in main.select('p.mm-hanglab'):
        q = e.find_previous_sibling('p')
        if 'mm-rt' in (q.get('class') or []): q['data-above'] = '50'; e['data-above'] = '40'; k += 1
    assert k == 2, k
    # his words, 28 Dec 11:41: 75 above Irene Lilley
    one('p', 'Irene Lilley')['data-above'] = '75'
    # his words, 28 Dec 10:41: centred in Word, so centred on the page
    q = one('blockquote', '“Kommt'); q['class'] = q['class'] + ['mm-mid']
    # the green and red names from Resources on: no red lines, as he set it on 7.6 (28 Dec 07:59)
    on = False; k = 0
    for h in main.select('h2'):
        if T(h) == 'Resources - Quotations': on = True
        if on and 'mm-hc-EE0000' in h.get('class', []): h['class'] = h['class'] + ['mm-noline']; k += 1
    assert k > 12, k
    ids = {}
    for x in main.select('section[id]'):
        i = x['id'].replace('fr-bel', 'froebel'); ids[i] = ids.get(i, 0) + 1; x['id'] = i if ids[i] == 1 else '%s-%d' % (i, ids[i])
    main.smooth()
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
CSS += _g('mm-gap5') + '{column-gap:min(57.6px,4.6875vw) !important}@media (max-width:830px){' + _g('mm-gap5') + '{column-gap:24px !important}}@media (max-width:640px){' + _g('mm-gap5') + '{column-gap:15px !important}}'   # 28 Dec 11:53
CSS += '@media (min-width:641px) and (max-width:830px){' + _R + '.mm-row.mm-gap5 .pim{height:calc((100vw - 176px)/4.54) !important;width:auto !important}}@media (min-width:831px) and (max-width:959px){' + _R + '.mm-row.mm-gap5 .pim{height:min(150px,calc((81.25vw - 80px)/4.54)) !important;width:auto !important}}'   # tablets: the five fill the column with the wider gap
# his words, 28 Dec 11:57, on Cover, 13, 17 ... in Photo Credits: "i meant between the numbers and the text" (not between the lines): the links 24 from the longest label
CSS += '@media (min-width:641px){' + _R + 'p.mm-hanglab{padding-left:66px !important;text-indent:-66px !important}' + _R + 'p.mm-hanglab .mm-lab{min-width:66px !important;text-indent:0 !important;margin-right:0 !important}}'
# 28 Dec 13:15 (preview_gate.py): at tablet width the row of the stamps ran 15 past the edge until a script had fitted it; now it fits from the start
CSS += '@media (min-width:641px) and (max-width:830px){' + _R + '.mm-row.mm-wide3 .pim{height:calc((100vw - 130px)/5.11) !important;width:auto !important}' + _g('mm-wide3') + '{column-gap:24px !important;padding-left:0 !important;padding-right:0 !important;justify-content:center !important;overflow:visible !important}}'
CSS += '@media (min-width:831px) and (max-width:1000px){' + _R + '.mm-row.mm-wide3 .pim{height:min(150px,calc((90.625vw - 82px)/5.11)) !important;width:auto !important}}'
CSS += _R + '.mm-float.mm-desk .pim{height:220px !important;width:auto !important}'   # 28 Dec 11:38
CSS += ('@media (min-width:831px){' + _g('mm-gap3') + '{column-gap:min(57.6px,4.6875vw) !important}}@media (min-width:1200px){' + _g('mm-gap4') + '{column-gap:min(57.6px,4.6875vw) !important}}'
        '@media (min-width:720px) and (max-width:830px){' + _g('mm-gap3') + '{column-gap:24px !important}}'
        '@media (min-width:831px){' + _g('mm-gap7') + '{column-gap:min(38.4px,3.125vw) !important}}@media (max-width:640px){' + _g('mm-gap7') + '{column-gap:10px !important}}'   # the same gaps as the row of seven under it
        + _B + 'section > h2.mm-noline{border-bottom:0 !important}')
