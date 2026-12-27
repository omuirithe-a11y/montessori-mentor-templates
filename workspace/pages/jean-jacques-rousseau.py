# 7.5 Jean-Jacques Rousseau - page settings (27 Dec 2026), Education template
# Word: Drive 1HLipZ00WUOG1tuInWkySgcxILmxSW69n (a5d4d994...); PDF 1EHCEX1IYxmy06YJQE39jF371k8AbbCv8 (4db66a3b...)
import re
TITLE_LINES = ('Jean-Jacques Rousseau -', 'A Revolutionary Approach to Education')   # his pattern, 25 Dec 21:50
CAPTIONS_FROM_WORD = True
MASK_WHITE = ['image22.png']   # the coloured engraving stands on white: the white takes the page colour (his rule, 13, 19 Oct)
WIPE = {'image22.png': [(974, 0, 1006, 28)]}   # the screenshot's closing cross, on the white beside the engraving
KEEP_SPELLING = ["don't even realize it", 'program\u2019s three parts']   # a published title, and words inside a quotation

# (old, new, how many times): typos corrected (owner 27 Oct: correct all typos)
FIX = [
 ('from childbirth -an event', 'from childbirth - an event', 1), ('of his life- so', 'of his life - so', 1),
 ('citizenship ang a love', 'citizenship and a love', 1),
 ('wholeheartedly -', 'wholeheartedly - ', 1), ('\u2018Confessions\u2019- and', '\u2018Confessions\u2019 - and', 1),
 ('social structures inevitably result in', 'social structures inevitably results in', 1),
 ('whole child -their', 'whole child - their', 1), ('well-being- and', 'well-being - and', 1),
 ('\u201cage of nature,\u201d this', '\u201cage of nature\u201d, this', 1), ('"negative education," which', '"negative education", which', 1),
 ('for Emile\u2014Sophie\u2014who', 'for Emile - Sophie - who', 1),
 ('embodying the virtues such as', 'embodying virtues such as', 1), ('and ultimately, fosters', 'and ultimately fosters', 1),
 ('and by allowing them to make mistakes (and to learn from them) helps', 'and, by allowing them to make mistakes (and to learn from them), helps', 1),
 ('the poster=child or either parenting or', 'the poster-child for either parenting or', 1), ('a structured curricula', 'a structured curriculum', 1),
 ('Friedrich Froebel', 'Friedrich Fr\u00f6bel', 1), ('pilgrimage -Thomas', 'pilgrimage - Thomas', 1), ('respects- until', 'respects - until', 1),
 ('la verit\u00e9', 'la v\u00e9rit\u00e9', 1), ('throne ; and', 'throne; and', 1),
 ('[\u2026] though am not a fool', '[\u2026] though I am not a fool', 1), ('and have enjoyed them at', 'and I have enjoyed them at', 1),
 ('pure delight, which need in', 'pure delight, which I need in', 1), ('that one sees more at my age', 'that one sees no more at my age', 1),
 ('one- eyed', 'one-eyed', 1), ('Sinancourt', 'Senancour', 1),
 ('vulnerable-child child fallacy', 'vulnerable-child fallacy', 1), ('different from -and in many ways opposite to- that', 'different from - and in many ways opposite to - that', 1),
 # facts, owner 27 Dec 2026 22:24 "correct facts 1,2,3,5, and 6. #4 use the section and page number"
 ('the ages of 13 and 16 Rousseau', 'the ages of 13 and 15 Rousseau', 1), ('1728, at the age of 16', '1728, at the age of 15', 1),
 ('Benjamin Franklin, Napoleon Bonaparte, Marie Antoinette', 'Benjamin Franklin, Marie Antoinette', 1),
 ('a grateful nation\u201d. The inscription', 'a grateful nation\u201d. (Napoleon Bonaparte visited the empty tomb in 1800.) The inscription', 1),
 ('referencing Locks', 'referencing Locke', 1), ('where where', 'where', 1), ('Rousseau Transparency and', 'Rousseau: Transparency and', 1),
]
INFED = 'https://markksmith.net/books/'   # infed.org was taken offline in 2026: its editor's page says so and leads to the saved articles
LINKS = {   # Word's address -> the working one
 'https://infed.org/dir/welcome/jean-jacques-rousseau-on-nature-wholeness-and-education/': INFED, 'https://infed.org/dir/aboutus/': INFED,
 'http://www.allposters.com/-sp/Frontispiece-for-Emile-by-Jean-Jacques-Rousseau-1762-Posters_i1587514_.htm': 'https://commons.wikimedia.org/wiki/File:Jean-Jacques_Rousseau_Emile_ou_de_l%C3%A9ducation_Amsterdam_Jean_N%C3%A9aulme,_1762_-_BBB-458.jpg',
 'https://www.savoie-mont-blanc.com/en/accueil-velo-label/les-charmettes-house-of-jean-jacques-rousseau-161154/': 'https://www.explore-savoie.com/en/sit/les-charmettes-house-of-jean-jacques-rousseau-161154/',   # the same listing at its present address (the old one refuses every check)
 'https://www.flickr.com/people/97006177@N00': 'https://commons.wikimedia.org/wiki/Category:Photographs_by_Michal_Osmenda',
 'https://ia600608.us.archive.org/4/items/rousseausemileor00rousiala/rousseausemileor00rousiala.pdf': 'https://archive.org/download/rousseausemileor00rousiala/rousseausemileor00rousiala.pdf',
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
    NW = lambda t: '<span class="mm-wordrun" style="font-style:normal !important;white-space:nowrap">%s</span>' % t
    def join(a, *more):   # a title and its lines: one entry
        for b in more:
            a.append(s.new_tag('br'))
            for x in list(b.contents): a.append(x.extract())
            b.decompose()
    # links
    for a in main.select('a[href]'):
        h = a['href']
        if h in LINKS: a['href'] = LINKS[h]
        elif h.startswith('His%20own'): a['href'] = 'https://www.gutenberg.org/ebooks/5427'   # Word holds a sentence here instead of an address
        elif h.startswith('file:') and 'van%20Loo' in h: a['href'] = 'https://commons.wikimedia.org/wiki/File:Louis-Michel_van_Loo_001.jpg'
        elif h.startswith('file:') and 'Ramsay' in h: a['href'] = 'https://commons.wikimedia.org/wiki/File:Allan_Ramsay_-_Jean-Jacques_Rousseau_(1712_-_1778)_-_Google_Art_Project.jpg'
    assert not main.select('a[href^="file:"], a[href*="infed.org"]')
    # Word's grey in Death: the text colour
    for x in main.select('span.mm-wcol'):
        if '374151' in x.get('style', ''): x.unwrap()
    # second row: Locke has his caption in Word too
    figs = one('figcaption', 'Diderot').find_parent('div', class_='mm-imgs').select('figure'); assert len(figs) == 5 and not figs[3].find('figcaption')
    figs[3].append(F('<figcaption>Locke</figcaption>')[0])
    # the two opposite views
    p = one('blockquote p', 'Rousseau:'); fill(p, '<span class="mm-lab">' + UP('Rousseau:') + ' </span>\u201cThe state of reflection is a state contrary to nature and the man who meditates is a depraved animal.\u201d')
    p = one('blockquote p', 'Diderot:'); fill(p, '<span class="mm-lab">' + UP('Diderot:') + ' </span>\u201cHe who does not want to reason is a fanatic; he who cannot is a fool; he who dares not is a slave.\u201d')
    # sources on their own line, as Word prints them
    p = one('blockquote p', '"Dare I expound'); fill(p, '\u201cDare I expound the greatest, most important, and most useful rule in all of education? It is not to gain time but to lose it.\u201d'); p.insert_after(F('<cite>- Rousseau, <em>\u2018Emile\u2019</em>, Book II.</cite>')[0])
    p = one('blockquote p', '\u201cDo not be afraid'); fill(p, '\u201cDo not be afraid to educate your women as women; teach them a woman\u2019s business, that they be modest, that they may know how to manage their house and look after their family.\u201d'); p.insert_after(F('<cite>- Rousseau, <em>\u2018Emile\u2019</em>, Book V.</cite>')[0])
    for a_, b_ in (('\u201cWe know nothing', '\u201cWe know nothing'), ('\u201cIf ever a child', '\u201cIf ever a child')):
        p = one('blockquote p', a_); x = p.find_all(string=True)[-1]; t = re.sub(r'(\u2019\.|\.\u2019)\s*$', '.\u201d', str(x)); assert t != str(x); x.replace_with(t)
    cs = {'- Rousseau, Confessions, Pg. 39': '- Rousseau, <em>\u2018Confessions\u2019</em>, Pg. 39.', '- Rousseau, Confessions, Book II': '- Rousseau, <em>\u2018Confessions\u2019</em>, Book VI.', '- Rousseau, from his': '- Rousseau, from his Preface to <em>\u2018Emile, or Education\u2019</em>.',
          '- \u2018Thoughts Concerning': '- <em>\u2018Thoughts Concerning Education\u2019</em>, Sec. 40, Pg. 6. (1693)', '- Confessions, Book I': '- <em>\u2018Confessions\u2019</em>, Book I.', '- Rousseau, \u2018Confessions': '- Rousseau, <em>\u2018Confessions\u2019</em>, Pg. 66.'}
    for k in cs:
        c = [x for x in main.select('blockquote cite') if T(x).startswith(k) and not x.get('data-x')]; assert len(c) >= 1, k
        fill(c[0], cs[k]); c[0]['data-x'] = '1'
    for c in main.select('cite[data-x]'): del c['data-x']
    p = one('p', 'Published in 1762'); a = p.find('a'); assert str(a.previous_sibling).endswith('\u2018'); a.previous_sibling.replace_with('Published in 1762, '); fill(a, '<em>\u2018Emile, or On Education\u2019</em>')
    x = [t for t in one('p', 'Rousseau believed that education should').find_all(string=True) if 'opens Emile' in t][0]; i = x.index('Emile'); x.replace_with(*F(esc(str(x)[:i]) + '<em>Emile</em>' + esc(str(x)[i + 5:])))
    p = one('blockquote p', '\u2018Ici repose'); fill(p, '<span>\u2018Ici repose l\u2019homme de la nature et de la verit\u00e9.\u2019</span> <span>\u2018Here rests a man of nature and truth.\u2019</span>'); p['class'] = p.get('class', []) + ['mm-mid2']
    p = one('p', 'In early summer'); e = p.find_all('em')[-1]; assert T(e).startswith('Vitam'); fill(e, 'Vitam Impendere Vero/Dedicate life to truth')
    e.insert_after('.')
    # Kramer: the note belongs to the quotation
    n_ = one('p', '*10. Jean'); q = one('blockquote', '\u201cIn the dawn'); n_.extract(); q.append(F('<cite>*10. Jean Jacques Rousseau, \u00c9mile (New York, Everyman\u2019s Library, 1911), p. 31.</cite>')[0])
    # Quotations by Rousseau: the words in italics, the source upright, alike
    sec = main.select_one('#quotations-by-rousseau')
    for p in sec.select('p'):
        m = re.match(r'^(.*?)\s*- \u2018(The Social Contract|Confessions),\u2019 (Pg\. \d+)\.?$', T(p))
        if not m: assert T(p) == 'On teaching music', T(p); continue
        fill(p, '<em>%s</em> ' % esc(re.sub(r'([a-z])$', r'\1.', m[1])) + NW('- \u2018%s\u2019,' % m[2]) + ' ' + NW(m[3] + '.'))
    p = one('p', 'I have never believed', sec); L = p.select('.mm-wordrun'); assert len(L) == 2 and T(L[1]) == 'Pg. 67.'; L[0].string = '- \u2018Reveries of the Solitary Walker\u2019,'; L[1].string = 'Sixth Walk.'
    for st, src in (('\u201cRousseau was unhappy', 'Stendhal.'), ('\u201cThe eloquent', 'Casanova.'), ('\u201cHe is a Composition', 'David Hume.')):
        p = one('blockquote p', st); fill(p, esc(re.sub(r'\s*- (Stendhal|Casanova|David Hume)\.?$', '', T(p))) + ' ' + NW('- ' + src))
    # Note 2
    p = one('p', 'The gardens are now named'); L = p.find_all('a'); u = [a['href'] for a in L]; assert len(u) == 4
    A = lambda h, t: '<a href="%s" rel="noopener" target="_blank">%s</a>' % (esc(h), t)
    fill(p, 'The gardens are now named ' + A(u[0], 'Jean-Jacques Rousseau Park') + ', and there is a ' + A(u[1], 'walking tour') + ' (5km) available to ' + A(u[2], 'download') + ': <em>The Writers\u2019 Trail - A trail that encourages strolling in the footsteps of Jean-Jacques Rousseau, G\u00e9rard de Nerval and Etienne Pivert de Sinancourt. It walks between the Jean-Jacques Rousseau park and the Royal Abbey of Chaalis. Throughout your journey, you will be guided by the writers\u2019 texts.</em> The ' + A(u[3], 'Ch\u00e2teau d\u2019Ermenonville') + ' is now a hotel.')
    # Resources - Online
    r = main.select_one('#resources-online'); h2 = main.select_one('#jean-jacques-rousseau-on-nature-wholeness-and-education'); hd = h2.find('h2')
    n_ = s.new_tag('p')
    for x in list(hd.contents): n_.append(x.extract())
    hd.decompose(); r.append(n_)
    for x in list(h2.contents): r.append(x.extract())
    h2.decompose(); join(n_, one('p', '\u2018By infed.org', r))
    a = n_.find_all('a')[1]; a.string = 'infed.org'; a.next_sibling.replace_with(str(a.next_sibling).replace(' the encyclopaedia', ', the encyclopaedia', 1))
    join(one('p', 'Jean-Jacques Rousseau (1712-78)', r), one('p', 'Profile by Michel', r)); join(one('p', 'Rousseau (1712-1778). Noble', r), one('p', 'By Donald Clark', r)); join(one('p', '\u2018BBC', r), one('p', '\u2018To celebrate', r))
    for st in ('Rousseau Association', 'The Jean-Jacques Rousseau Museum', 'Rousseau at the Stanford'): p = one('p', st, r); p.append('.')
    a = one('p', 'Rousseau at the Encyclopedia', r).find('a'); a.string = 'Encyclopedia Britannica'; a.insert_after('.')
    a = one('p', 'Rousseau Online', r).find('a'); a.string = 'Rousseau Online'; a.next_sibling.replace_with(' ' + str(a.next_sibling).lstrip())
    a = one('p', '\u2018BBC', r).find('a'); fill(a, '<span class="mm-hc-0432FF">\u2018BBC\u2019s The Romantics: The Birth of the Individual in Modern Society\u2019</span>'); a.next_sibling.replace_with(', by Maria Popova.')
    # Resources - Books
    r = main.select_one('#resources-books')
    p = one('p', 'Some years ago', r); fill(p, T(p).replace('\u2018Confessions\u2019', '<em>\u2018Confessions\u2019</em>').replace('\u2018Jean-Jacques Rousseau: Restless Genius\u2019', '<em>\u2018Jean-Jacques Rousseau: Restless Genius\u2019</em>'))
    p = one('p', 'Emile, or On', r); u = [a['href'] for a in p.find_all('a')]; assert len(u) == 4
    B = lambda h, t: '<a class="pdf" href="%s" rel="noopener" target="_blank">%s</a>' % (esc(h), t)
    p['class'] = ['mm-pdfend']; fill(p, '<em>\u2018Emile, or On Education\u2019</em> by Jean-Jacques Rousseau, at <span class="mm-bj">' + A(u[0], 'Project Gutenberg') + '.' + B(u[1], 'PDF') + B(u[2], 'PDF') + B(u[3], 'EPUB') + '</span>')
    join(one('p', 'Maurice Cranston', r), one('p', 'Jean-Jacques: The Early', r), one('p', 'The Noble Savage', r), one('p', 'The Solitary Self', r))
    e = [x for x in one('p', 'The website', r).find_all('em')][-1]; e.string = T(e).rstrip('.\u201d') + '.\u201d'
    # Photo Credits
    r = main.select_one('#photo-credits')
    p = one('p', 'Birth House', r); u = p.find('a')['href']; lab = p.find('span', class_='mm-lab').extract(); fill(p, 'The house where Rousseau was born, in Geneva\u2019s old town, is now a ' + A(u, 'museum') + ', \u2018The House of Rousseau and Literature\u2019, with <em>\u2018Literature\u2019</em>, inevitably, referring to French-speaking literature.'); p.insert(0, lab)
    p = one('p', 'Emile', r); u = p.find('a')['href']; lab = p.find('span', class_='mm-lab').extract(); fill(p, 'Title page from the first edition of <em>Emile</em>, source ' + A(u, 'here') + '. Public Domain.'); p.insert(0, lab)
    p = one('p', 'Allegory', r); e = p.find('em'); e.previous_sibling.extract() if str(e.previous_sibling) == '\u2018' else None; e.string = '\u2018Allegory of the Revolution\u2019'; x = e.next_sibling; x.replace_with(str(x).replace('Public domain', 'Public Domain'))
    for x in r.find_all('strong'): x.unwrap()
    a = one('p', 'Vitam', r); a.append('.')
    p = one('p', 'Pantheon', r); L = p.find_all('a'); L[0].next_sibling.replace_with(', '); p.append('.')
    p = one('p', 'Crypt', r); p.append('.'); p['class'] = p.get('class', []) + ['mm-ragged']; one('p', 'Ch\u00e2teau', r).append('.')
    x = [t for t in one('p', 'Statue in Geneva', r).find_all(string=True) if t.startswith('by ')][0]; x.replace_with('By ' + str(x)[3:])
    # the parts after the essay (bright red in Word): green with the green line, as on 7.4 John Locke and every Education page (his words, 25 Dec 21:29)
    H = main.select('h2.mm-hc-FF0000'); assert len(H) == 7, len(H)
    for h in H: h['class'] = ['mm-hc-00B050']
    for st in ('Interesting and sensible', 'All the moralising'):   # justified, their last full line was pulled wide when the source goes under it
        p = one('#quotations-by-rousseau p', st); p['class'] = p.get('class', []) + ['mm-ragged']
    # the three quotations stand beside the bust, as in Word
    for st in ('\u201cThe eloquent', '\u201cHe is a Comp'):
        b = one('blockquote', st); b['class'] = ['pullquote', 'beside-photo']
    # the statue stays before Crypt in the code, as in Word (the spacing script handles it there); its bottom on the last line of text (owner 27 Dec 22:31)
    fl = main.select_one('#photo-credits .mm-float'); fl['class'] = fl['class'] + ['mm-statue', 'mm-endline']
    main.smooth()
    for x in list(main.find_all(string=True)):
        if '\u00a0' in x: x.replace_with(x.replace('\u00a0', ' '))
    for o, w, k in FIX:
        n = 0
        for t in list(main.find_all(string=True)):
            if t.parent.name != 'script' and o in t: n += t.count(o); t.replace_with(t.replace(o, w))
        assert n == k, (o, n)
    # quotation marks all curly
    for t in list(main.find_all(string=True)):
        if t.parent.name != 'script' and '"' in t: t.replace_with(re.sub(r'"', '\u201d', re.sub(r'(^|[\s(\[])"(?=\S)', '\\1\u201c', t)))


# an entry with its badges that has no description line under it: the badges as the template's, the next entry 40 below as every entry
_E = 'html body main p.mm-pdfend'
CSS = ('%s{text-align:left !important}%s .mm-bj{white-space:nowrap}%s a.pdf{display:inline-block;vertical-align:.12em;font-family:var(--sans,sans-serif);font-size:11px;font-weight:400;letter-spacing:.06em;line-height:1;padding:4px 6px;border:1.5px solid #0563C1;border-radius:2px;color:#0563C1 !important;text-decoration:none !important}'
       '%s .mm-bj > a.pdf{margin-left:24px !important}%s a.pdf:hover{background:#0563C1;color:#fff !important}' % ((_E,) * 5)
       + 'html body main p.mm-ragged{text-align:left !important}')   # a line of links only: justified it had wide holes

# owner 27 Dec 2026 22:27 "increase the gaps between those images by 50%" (Diderot ... Rousseau): 57.6, was 38.4; on tablets 24, was 16, where the row has room for it
_Q = 'html:not(#mm-q):not(#mm-r):not(#mm-s):not(#mm-t):not(#mm-u) body main #the-enlightenment .mm-row'
CSS += ('@media (min-width:831px){%s,%s .mm-imgs{column-gap:57.6px !important}}@media (min-width:720px) and (max-width:830px){%s,%s .mm-imgs{column-gap:24px !important}}' % (_Q, _Q, _Q, _Q))

# owner 27 Dec 2026 22:28 "centre this": the inscription and its translation in the middle of the page
# owner 27 Dec 2026 22:31 "align this photo with the bottom line of text and increase the size to 180"
_B = 'html:not(#mm-q):not(#mm-r):not(#mm-s):not(#mm-t):not(#mm-u) body main '
CSS += (_B + 'p.mm-mid2{text-align:center !important;text-indent:0 !important}' + _B + 'p.mm-mid2 span{display:inline-block;margin:0 18px}@media (max-width:640px){' + _B + 'p.mm-mid2 span{margin:0}}'
        + _B + '.mm-statue .pim{height:180px !important;width:120px !important}'
        )
