# 2.5.1 The Montessori Materials - page settings (25 Dec 2026), Essay template (claude/essential-elements-plan.md)
# Word: Drive 1LlETbxCCz5yRBupd9tJtCiGt3HQHCluG; PDF 1u-CE7v-1zdNM_Vn-FnoBheImQWnk-2sU, both of 26 Dec 08:35 (1175b009, ee9568fb)
import re
GREYS_TO_INK = True
LEFT_ALIGN = {'Click on the links': '(max-width:830px)'}   # beside the image at these widths the short line was stretched
MASK_WHITE = ['image18.jpg', 'image31.tif']   # an object on white, and an old photograph scanned on white paper: the white takes the page colour (his rule, 13, 19 Oct)
KEEP_SPELLING = ['Materialized Abstractions', 'materialized abstraction', 'size, shape, and color', 'shapes, colors, textures']   # Montessori's own term and words inside quotations
DROP = ['Web developer - add links']   # his note in Word to the web developer: the five links it asks for are made below
# typos corrected (owner 27 Oct: correct all typos; listed for him)
TEXT_EDITS = [
 # his words 25 Dec 19:50 "correct all three"
 ('each of the roman numerals from 0 to 9', 'each of the numerals from 0 to 9'),
 ('was 37 years of age', 'was 36 years of age'),
 ('(i.e., no phonemes)', '(i.e., each letter almost always has the same sound)'),
 ('the materials -along with', 'the materials - along with'), ('blocks of time- are', 'blocks of time - are'), ('corner-stones', 'cornerstones'),
 ('contextual and active-learning', 'contextual and active learning'), ('ancient history -', 'ancient history - '), ('2500 years ago- but', '2500 years ago - but'),
 ('"I hear and I forget', '\u201cI hear and I forget'), ('I do and I understand,"', 'I do and I understand,\u201d'), ('the mid 18th century', 'the mid-18th century.'),
 ('that that children', 'that children'), ('("head, heart, and hand\u201d)', '(\u201chead, heart, and hand\u201d)'), ('upon familiar.', 'upon the familiar.'),
 ('whole child -physically', 'whole child - physically'), ('intellectually- and', 'intellectually - and'),
 ('Pestalozzi, Frobel, Itard', 'Pestalozzi, Fr\u00f6bel, Itard'),
 ('Itard and Seguin had written', 'Itard and S\u00e9guin had written'), ('Itard and Seguin had provided', 'Itard and S\u00e9guin had provided'),
 ('p.116.', 'p. 116.'), ('p.122.', 'p. 122.'), ('p.11.', 'p. 11.'), ('p.397.', 'p. 397.'), ('p.152-3.', 'p. 152-3.'), ('P. 61.', 'p. 61.'),
 ('she found \u201dbecame', 'she found \u201cbecame'),
 ('Nuccitelli -the building', 'Nuccitelli - the building'), ('daughter- as the', 'daughter - as the'),
 ('teacher\'s principle duty', 'teacher\'s principal duty'), ('and the child.\u201c', 'and the child.\u201d'), ('own initiative. \u201d', 'own initiative.\u201d'),
 ('gradually built-up reliable', 'gradually built up reliable'), ('so forth- were', 'so forth - were'), ('had opened to door', 'had opened the door'),
 ('choose them independent of the adult', 'choose them independently of the adult'), ('refine their sense and', 'refine their senses and'),
 ('or -in this instance- ', 'or - in this instance - '), ('. ---------------->', '.'),
 ('long history is the western', 'long history in the western'), ('didn\u00b4t', 'didn\u2019t'),
 ('curriculum -Sensorial, Language, etc.- so', 'curriculum - Sensorial, Language, etc. - so'),
 ('apparent to the sense.', 'apparent to the sense.\u201d'), ('judgement).\u201c', 'judgement).\u201d'),
 ('these first Mathematics presentation,', 'these first Mathematics presentations,'),
 ('aged 4 1/2', 'aged 4\u00bd'), ('aged - 6 to 7', 'aged 6 to 7'), ('Mathematics, etc, and', 'Mathematics, etc., and'), ('like the bible', 'like the Bible'),
 ('the child to practice copying', 'the child to practise copying'), ('remember to practice with the materials', 'remember to practise with the materials'), ('they can practice without', 'they can practise without'), ('which the AMI training fills the gap with the suggestion', 'which the AMI training fills with the suggestion'), ('from it. moreover', 'from it. Moreover'),
]
LINKS = {'https://intelltheory.com/': 'https://en.wikipedia.org/wiki/Jean_Marc_Gaspard_Itard',   # 25 Dec: the address now opens a football betting site
         'https://amshq.org/Blog/2023-09-11': 'https://amshq.org/blog/curriculum/2023-09-11-tracing-the-spiral-curriculum/',   # the same article at its new address
         'https://www.montessorisociety.org.uk/Articles/4441937': 'https://montessorisociety.org.uk/how-important-are-the-montessori-materials/',   # the same article (it holds the words quoted); Word's address opens the list of articles
         'https://montessoriworld.org/info/Margaret-Homfray.html': 'https://www.montessoriworld.org/about-montessoriworld'}   # page not found; her biography on the same institute's site
# owner 26 Dec 10:20: the nine "Characteristics of the Materials 1-9" deleted from the table of contents
TOC_ONLY = ['The History and Evolution of the Montessori Materials', 'Purpose of the Materials', 'Characteristics of the Materials', 'Categories/Types of Materials', 'Extra Materials', 'The Role of the Adult']
AREAS = [('Practical Life', '/the-practical-life-curriculum-2/'), ('Sensorial', '/the-sensorial-curriculum/'), ('Culture', '/the-culture-curriculum/'), ('Language', '/the-english-curriculum/'), ('Mathematics', '/the-mathematics-curriculum/')]


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    B = lambda h: BeautifulSoup(h, 'html.parser').find()
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ')).strip()
    def one(sel, start):
        x = [e for e in main.select(sel) if T(e).startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    def fig(nm): return main.find('img', attrs={'data-name': nm}).find_parent('figure')
    # owner 26 Dec 10:14 "delete this": the museum image and its caption beside the first paragraph
    f = fig('image1.jpg').find_parent('div', class_='mm-float'); assert len(f.find_all('img')) == 1; f.decompose()
    # owner 26 Dec 10:14: "- Montessori, Maria Montessori Speaks to Parents, p. 20." -> "- Maria Montessori Speaks to Parents, p. 20."
    c = one('blockquote', '\u201cDuring many years').find('cite'); x = next(z for z in c.find_all(string=True) if 'Montessori,' in z); x.replace_with(NavigableString(re.sub(r'Montessori,\s*', '', x, count=1))); assert T(c) == '- Maria Montessori Speaks to Parents, p. 20.', T(c)
    # the five images of the first row in the PDF's order: Pestalozzi, Froebel, the desk, Itard, Seguin
    FIVE = ('image6.jpg', 'image5.png', 'image2.jpg', 'image4.jpg', 'image3.jpg')   # names in the Word file of 26 Dec 08:35
    row = next(f_.parent for f_ in map(fig, FIVE) if f_.find_parent('div', class_='mm-row')); olds = [fig(nm).find_parent('div', class_='mm-float') for nm in FIVE]
    for nm in FIVE: row.append(fig(nm).extract())
    for o_ in olds:
        if o_ is not None and not o_.find('img'): o_.decompose()
    # Froebel written with his o (owner 25 Dec "always use Fr\u00f6bel, everywhere")
    n = 0
    for x in list(main.find_all(string=lambda t: 'Froebel' in t)): n += x.count('Froebel'); x.replace_with(NavigableString(x.replace('Froebel', 'Fr\u00f6bel')))
    assert n == 2, ('Froebel', n)
    # the section heading's red is the site's red
    for h in main.select('h2.mm-hc-FF0000'): h['class'] = ['mm-hc-EE0000']
    # Word's tabs at the start of quotations, attributions and one paragraph: they start at the margin like the rest of the page
    for t in main.select('blockquote span.mm-t, main p > span.mm-t, p > span.mm-t'):
        if not ''.join(str(z) for z in t.previous_siblings).strip(): t.decompose()
    c = one('blockquote', '\u201cBased on the apparatus').find('cite')
    for t in c.select('span.mm-t'): t.replace_with(' ')
    # quotations written without their quotation marks, or with one of them
    n = 0
    for st in ('The didactic material must', 'The teacher must make sure', 'The teacher must not content', 'The objects in our system', 'A child is constantly'):
        p = one('blockquote', st).find('p'); tx = [t for t in p.find_all(string=True) if t.strip()]
        tx[0].replace_with(NavigableString('\u201c' + tx[0].lstrip())); tx = [t for t in p.find_all(string=True) if t.strip()]
        tx[-1].replace_with(NavigableString(tx[-1].rstrip() + '\u201d')); n += 1
    report.append(('settings', 'quotation marks added', str(n)))
    # the Peripatetic axiom is a line of the text in Word, its two phrases in quotation style, the words between upright
    q = one('blockquote', '\u2018Nihil est'); q.replace_with(B('<p><em>\u2018Nihil est in intellectu quod non sit prius in sensu\u2019</em> is a Latin phrase that translates to, <em>\u2018There is nothing in the intellect that didn\u2019t first pass through the senses\u2019</em>.</p>'))
    for e in list(main.select('span.mm-wordrun')):   # single marks upright inside a slanted quotation
        if not re.search(r'\w', e.get_text()): e.unwrap()
    # Word's slanted bracket before a year stands upright like the one that closes it
    n = 0
    for e in list(main.select('cite em')):
        x = [z for z in e.find_all(string=True)][-1]
        if x.rstrip().endswith('('): x.replace_with(NavigableString(x.rstrip()[:-1])); e.insert_after('('); n += 1
        if not e.get_text(): e.decompose()
    assert n == 2, ('brackets', n)
    # the five stages: numbers and names blue, as in Word
    n = 0
    for st in ('Pink Tower - aged', 'Binomial Cube', 'Trinomial Cube', 'Elementary algebra', 'Cube roots'):
        li = one('ol > li', st); k = s.new_tag('span', attrs={'class': 'mm-hc-0432FF'})
        for z in [z for z in list(li.contents) if getattr(z, 'name', None) != 'ul']: k.append(z.extract())
        li.insert(0, k); li.parent['class'] = li.parent.get('class', []) + ['mm-stage']; n += 1
    for x in list(main.find_all(string=lambda t: '(a + b' in t)):
        a_, b_ = x.split('(a + b', 1); w = s.new_tag('span', attrs={'class': 'mm-nb'}); w.string = '(a + b' + b_; x.replace_with(w); w.insert_before(a_)   # a formula stays on one line
    # the five areas linked to their pages, as his note in Word asks
    for nm, u in AREAS:
        li = one('ol > li', nm); li.clear(); a = s.new_tag('a', href=u); a.string = nm; li.append(a)
    n = 0
    for a in main.find_all('a', href=True):
        for o, w in LINKS.items():
            if a['href'].startswith(o): a['href'] = w; n += 1
        t = a.get_text()   # the link stops with the word
        if t != t.rstrip(): x = [z for z in a.find_all(string=True)][-1]; x.replace_with(NavigableString(x.rstrip())); a.insert_after(' ')
    left = [a['href'] for a in main.find_all('a', href=True) if any(a['href'].startswith(o) for o in LINKS)]; assert not left, ('old links left', left)
    report.append(('settings', 'old links replaced', str(n)))   # his own new link in Word for Itard is used as it stands (25 Dec 19:50)
    a = next(a for a in main.find_all('a') if a.get_text() == 'Spiral Curriculum\u2019'); a.string = 'Spiral Curriculum'; a.insert_after('\u2019')
    # owner 26 Dec 10:15 "Evolution of how materials have been stored. reduce the space under this": 20 (was 40)
    e = one('p', 'Evolution of how materials'); e['class'] = e.get('class', []) + ['mm-rowtitle']
    # owner 26 Dec 10:17 "double the space between these images" (number rods, spiral, sandpaper numerals); 10:19 "increase the space bwteeen those images by 50%" (pink tower, cubes, baric tablets, decanomial)
    for nm, c_ in (('image8.jpg', 'mm-gap2'),   # owner 26 Dec 10:44 "double the space between those images" (how materials have been stored)
                   ('image18.jpg', 'mm-gap2'), ('image24.JPG', 'mm-gap15')):
        r_ = fig(nm).find_parent('div', class_='mm-row'); r_['class'] = r_['class'] + [c_]
    # owner 26 Dec 10:20 "centre that image on the space" (beside the five areas)
    f = fig('image25.jpg').find_parent('div', class_='mm-float'); f['class'] = f['class'] + ['mm-centred']
    # owner 26 Dec 10:43 "Role of the adult, change to The Role of the Adult in the table of contents and the section at the end"
    h = one('h2', 'Role of the Adult'); x = next(z for z in h.find_all(string=True) if 'Role of' in z); x.replace_with(NavigableString(x.replace('Role of', 'The Role of', 1)))
    # owner 26 Dec 10:12 "Add a divider below the table of contents"
    main.find('section').insert(0, B('<p class="mm-gl"></p>'))
    j = open('/home/claude/mm/pages/the-montessori-materials-spacing.js', encoding='utf-8').read()
    main.append(B('<script id="mm-one-spacing"></script>')); main.find('script', id='mm-one-spacing').string = j


# hero (decided 18 Oct 2026, essential-elements-heroes): centred on computers; up to 830 the frame starts just left of the pink tower
CSS = ('/* red line under red headings, 16 below the letters (8 Nov) */html body main section > h2.mm-hc-EE0000{border-bottom:1px solid currentColor !important}'
       'html body main .mm-row{clear:both}/* the image beside the list of areas and beside quotations opens on a click: it lies over the lines, not under them */html body main .mm-float{position:relative;z-index:1}@media (max-width:830px){html body .hero{background-position:-31px center !important}}'
       '/* 12 Nov: the gap between lines of quotations 20 */html:not(#mm-q):not(#mm-r) body main blockquote,html:not(#mm-q):not(#mm-r) body main blockquote p,html:not(#mm-q):not(#mm-r) body main blockquote cite,html:not(#mm-q):not(#mm-r) body main blockquote span.mm-attr{line-height:32px !important}'
       '/* 12 Nov: no line under a Table of contents entry */html:not(#mm-q) body .toc a,html:not(#mm-q) body .toc a:hover{border-bottom:0 !important}'
       '/* the five stages: the numbers blue like the names, as in Word */html body main ol.mm-stage>li::before,html body main ol.mm-stage>li::marker{color:#0432FF !important}'
       '/* their lines stand under a dash, as in Word */html:not(#mm-q) body main ol.mm-stage ul.mm-inner>li::before{content:"-" !important}'
       '/* 26 Dec 10:19: the dash under the first letter of the blue sub-heading, and half the space between the dash and the words */html:not(#mm-q) body main ol.mm-stage ul.mm-inner{padding-left:22px !important}html:not(#mm-q) body main ol.mm-stage ul.mm-inner>li::before{left:-22px !important}'
       '/* 26 Dec 10:17 and 10:19: twice, and one and a half times, the template\'s space between images in a row, less where the row would not fit */@media (min-width:831px){html:not(#mm-q) body main .mm-row.mm-gap2{gap:6.737% !important}html:not(#mm-q) body main .mm-row.mm-gap15{gap:max(3.368%,min(5.053%,(100% - 756px)/3)) !important}}@media (min-width:760px) and (max-width:830px){html:not(#mm-q) body main .mm-row.mm-gap2.mm-fits{gap:20px !important}}'
       'html body main ol.mm-stage span.mm-nb{white-space:nowrap}')
