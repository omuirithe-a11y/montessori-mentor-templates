# 2.4.1 Mixed-Age Groups - page settings (30 Dec 2026), Essay template
# Word: Drive 1DSugq3p15-wwPwSrp0zLHMwEQNKoR1sK (f4d4593c); PDF 1Y7jMdDapnG1W6EMK-STBaXxIUK1AUDZY (58527480), both saved 30 Dec 15:36
import re
GREYS_TO_INK = True
KEEP_SPELLING = ['socialization with a younger', 'socialization with an age', 'The socialization sessions', 'Same-Age Socialization', 'more organizing statements']   # quoted words and a published title
# typos corrected (owner 27 Oct: correct all typos; listed for him)
TEXT_EDITS = [
 ('More than 75 years after her death', 'Almost 75 years after her death'),   # his yes, 30 Dec 19:50 (she died 6 May 1952)
 # owner 30 Dec 19:30: "a range of abilities are present" stays as he wrote it ("don't change this")
 ('or it also doesn’t factor in the many', 'nor does it factor in the many'),
 ('less than 100m2', 'less than 100m²'),
 ('with 2 and 3 teachers is becoming', 'with 2 and 3 teachers are becoming'),
 ('more adults in the solution', 'more adults is the solution'),
 ('theoretical support mixed-ages', 'theoretical support for mixed ages'),
 ('" Most schools', '“Most schools'),
 
 ('Pg. ', 'p. '), ('p.204/5', 'p. 204/5'), ('p.69.', 'p. 69.'),
 ('From ‘Lectures in London (1927) and India (1940 and 1943).', 'from ‘Lectures in London (1927) and India (1940 and 1943)’.'),
 ('[From Lectures in London (1927) and India (1940 and 1943) ]', '[From Lectures in London (1927) and India (1940 and 1943)]'),
 ('indistinguishable from one from the other', 'indistinguishable from the other'),
 ('Mixed-age groups then, are', 'Mixed-age groups, then, are'),
 ('Lillian Katz', 'Lilian Katz'),
 ('two roles -teacher', 'two roles - teacher'), ('receives it- but', 'receives it - but'),
 ('learn in multiplicity of ways', 'learn in a multiplicity of ways'),
 ('stimulating activities., such', 'stimulating activities, such'),
 ('which is what happening in', 'which is what’s happening in'),
 ('fixed it and -crucially- they', 'fixed it and - crucially - they'),
 ('from the 4 and 5-year-olds', 'from the 4- and 5-year-olds'),
 ('doctors have clinicians a play-based', 'doctors and clinicians have a play-based'),
 ('during argument. “', 'during argument.”'),
 ('at 3-years-of age', 'at 3 years of age'), ('volunteered to come read', 'volunteered to come and read'),
 ('environment that next stage', 'environment the next stage'), ('and now they’re now ready', 'and now they’re ready'),
 ('experience -in very', 'experience - in very'), ('cultures- that', 'cultures - that'),
 ('hammer -or the saw- and', 'hammer - or the saw - and'),
 ('In a mixed-ages classroom', 'In a mixed-age classroom'),
 ('Ot isn’t controlled', 'Or isn’t controlled'), ('How top decide', 'How to decide'),
 ('Cultural materials. it’s been', 'Cultural materials. It’s been'),
 ('a natural “osmosis”.', 'a natural ‘osmosis’.'),
 ('House or -more accurately in this context- a', 'House or - more accurately in this context - a'),
 ('make it and -sometimes- serve', 'make it and - sometimes - serve'),
 ('form social bonds a develop', 'form social bonds and develop'),
 ('needs and feeling of', 'needs and feelings of'),
 ('Older children practice leadership', 'Older children practise leadership'),
 ('diversity -in ages', 'diversity - in ages'), ('other elements- that', 'other elements - that'),
 ('‘24 socially withdrawn', '“24 socially withdrawn'),
]
KATZ = 'https://www.google.com/search?q=Lilian+Katz'


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    B = lambda h: BeautifulSoup(h, 'html.parser').find()
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ')).strip()
    def one(sel, start):
        x = [e for e in main.select(sel) if T(e).startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    assert len(main.find_all('img')) == 143, len(main.find_all('img'))
    # one name in a dark grey: the colour of the text
    for x in list(main.select('span.mm-wcol')):
        if '474747' in x.get('style', ''): x.unwrap()
    # Blake's two lines and their source are one quotation, as in Word
    a, b, u = one('blockquote, p', 'To see a World'), one('blockquote, p', 'And a Heaven'), one('ul', 'William Blake')
    top = lambda e: e.find_parent('blockquote') or e
    a, b = top(a), top(b)
    q = B('<blockquote class="pullquote"><p class="mm-verse"><em>To see a World in a Grain of Sand</em><br/><em>And a Heaven in a Wild Flower</em></p><cite>- William Blake, <em>Auguries of Innocence.</em> (1803)</cite></blockquote>')
    a.insert_before(q); a.decompose()
    if b.name: b.decompose()
    u.decompose()
    # a tab after the dash of one source line
    c = one('cite', '- The Child, Society, and the World'); [t.replace_with('') for t in c.select('span.mm-t')]; c.smooth()
    x = c.find(string=True); x.replace_with(NavigableString('- ')); assert T(c) == '- The Child, Society, and the World, p. 69. (1989).', T(c)
    # the page number of the first long quotation: "Pg.65 (1989)", its full stop slanted
    c = one('cite', '- Maria Montessori, The Child, Society and the World: Unpublished'); em = c.find('em')
    c.clear(); c.append('- Maria Montessori, '); c.append(B('<em>The Child, Society and the World: Unpublished Speeches and Writings,</em>')); c.append(' p. 65. (1989)')
    # the last quotation of the Summary slants from its first word, as the others do
    q = one('blockquote', '\u201cThe co-operation of the children')
    for x in list(q.select('p span.mm-wordrun')): x.unwrap()
    # an opening quotation mark standing upright before slanted words slants with them; one upright full stop inside a slanted quotation too
    for x in list(main.select('blockquote p span.mm-wordrun')):
        if not re.search(r'\w', x.get_text()): x.unwrap()
    # "heterogeneity" is bold and slanted in Word
    p = one('p', 'In essence, the goal'); x = p.find(string=lambda t: 'heterogeneity' in t); assert x.strip() == 'heterogeneity', repr(x)
    x.replace_with(B('<strong><em>heterogeneity</em></strong>'))
    # the green heading takes the red ones' line and spacing (16 above its line, 30 under it), in green
    h = one('h2', 'Research on Mixed-Age Groups'); h['class'] = ['mm-hc-EE0000', 'mm-hc-00B050', 'mm-green']
    # owner 30 Dec 19:53 "add a blue line under each of the ways of learning sections": the five numbered headings, 16 above the line and 30 under it, as the red ones
    w = [h_ for h_ in main.find_all('h2') if re.match(r'Ways of Learning \d', T(h_))]; assert len(w) == 5
    for h_ in w: h_['class'] = ['mm-hc-EE0000', 'mm-hc-0432FF', 'mm-blueline']
    # owner 30 Dec 19:54 "approximate the layout of the PDF": the row Pink Tower, balance beam, plait, coat: two pairs apart
    r = main.find_all('div', class_='mm-row')[10]; assert len(r.find_all('img')) == 4; r['class'] = r['class'] + ['mm-pairs']
    # his list a) b) c)
    o = one('ol', 'socialization with a younger child'); o['class'] = ['mm-abc']
    n = 0
    for l in main.find_all('a', href=True):
        if l['href'].startswith('https://www.google.com/search?num=10'): l['href'] = KATZ; n += 1   # the same search, without the tracking codes
        if 'lkmag95.html' in l['href']: l['href'] = 'https://eric.ed.gov/?id=ED382411'; n += 1   # the site does not answer (503): the same article on ERIC, which holds the words quoted
    assert n == 4, ('links', n)
    # source lines: "p." upright and never parted from its number; no comma before a year in brackets; 20th raised as in Word
    n = 0; s_new = lambda t, c_: s.new_tag(t, attrs={'class': c_})
    for c in main.find_all('cite'):
        for e in c.find_all('em'):
            x = [z for z in e.find_all(string=True)][-1]; m_ = re.search(r'\s*(?:p|Pg)\.\s*$', x)
            if m_: x.replace_with(NavigableString(x[:m_.start()])); e.insert_after(' p. '); n += 1
        c.smooth()
        for x in list(c.find_all(string=True)):
            m_ = re.search(r'\b(?:p|Pg)\.\s*(\d+(?:/\d+)?)', x)
            if m_:
                k = s_new('span', 'mm-nb'); k.string = 'p. ' + m_[1]; y = NavigableString(x[:m_.start()]); z = NavigableString(x[m_.end():]); x.replace_with(y); y.insert_after(k); k.insert_after(z)
    assert n == 2, ('p.', n)
    c = one('cite', '- Lilian Katz, The Case for'); x = [z for z in c.find_all(string=True)][-1]; assert x == ', (1990)', repr(x); x.replace_with(NavigableString(' (1990)'))
    x = main.find(string=lambda t: 'In the 20th century' in t); a_, b_ = x.split('20th', 1); k = NavigableString(a_ + '20'); x.replace_with(k); u = B('<sup class="mm-th">th</sup>'); k.insert_after(u); u.insert_after(NavigableString(b_))
    main.smooth()
    j = open('/home/claude/mm/pages/mixed-age-groups-r150.js', encoding='utf-8').read()   # the finished essay pages' script: rows 150 high; at 641 to 830 a row shrinks to fit (11 Nov)
    main.append(B('<style id="mm-r150-css"></style>')); main.append(B('<script id="mm-r150"></script>')); main.find('script', id='mm-r150').string = j


# red and green lines under the section headings: the numbers' "red-line" (letters 16 above their line), as on 2.5.1
CSS = ('html body main cite span.mm-nb{white-space:nowrap}@media (max-width:640px){html:not(#mm-1):not(#mm-2) body main .mm-row[data-level="10"]{gap:10px !important}}'
       'html body main sup.mm-th{font-size:.65em !important;line-height:0 !important;vertical-align:super}/* a leftover rule of the template gives the page\'s tenth group of rows half the space between images: as the other rows */@media (min-width:831px){html:not(#mm-1):not(#mm-2) body main .mm-row[data-level="10"]{gap:38.4px !important}}'
       'html body main section > h2.mm-hc-EE0000,html body main section > h2.mm-hc-00B050{border-bottom:1px solid currentColor !important}html:not(#mm-q):not(#mm-r) body main section > h2.mm-green{color:#00B050 !important}html:not(#mm-q):not(#mm-r) body main section > h2.mm-blueline{color:#0432FF !important}/* 30 Dec 19:54: the row as in the PDF, two pairs apart */@media (min-width:641px){html:not(#a1):not(#a2):not(#a3):not(#a4) body main#content .mm-row.mm-pairs figure.ph.ph.ph:nth-of-type(3){margin-left:max(0px,min(23.4%,100% - 660px)) !important}}@media (min-width:831px){html:not(#a1):not(#a2):not(#a3):not(#a4) body main#content .mm-row.mm-pairs figure.ph.ph.ph:nth-of-type(3){margin-left:max(0px,min(23.4%,100% - 725px)) !important}}'
       '/* images beside text 120 high, tablets too */@media (min-width:641px) and (max-width:1023px){html:not(#mm-1):not(#mm-2) body main .mm-float .pim.pim{height:120px !important}}@media (min-width:641px) and (max-width:830px){html:not(#mm-1) body main .mm-float{margin-top:-9px !important}}'
       'html body main .mm-row{clear:both}html body main .mm-float{position:relative;z-index:1}'
       '/* 30 Dec 19:55: 22 between lines of quotations, as the text */html:not(#mm-q):not(#mm-r) body main blockquote,html:not(#mm-q):not(#mm-r) body main blockquote p,html:not(#mm-q):not(#mm-r) body main blockquote cite,html:not(#mm-q):not(#mm-r) body main blockquote span.mm-attr{line-height:34px !important}@media (max-width:640px){html:not(#mm-q):not(#mm-r) body main blockquote,html:not(#mm-q):not(#mm-r) body main blockquote p,html:not(#mm-q):not(#mm-r) body main blockquote cite,html:not(#mm-q):not(#mm-r) body main blockquote span.mm-attr{line-height:33px !important}}'
       '/* 12 Nov: no line under a Table of contents entry */html:not(#mm-q) body .toc a,html:not(#mm-q) body .toc a:hover{border-bottom:0 !important}'
       '/* 27 Dec: lists: numbered text 30 from the margin, dash lists 24, dash, 54 */@media (min-width:641px){html:not(#mm-u):not(#mm-v) body main ol>li{padding-left:30px !important}html:not(#mm-u):not(#mm-v) body main section > ul{padding-left:54px !important}html:not(#mm-u):not(#mm-v) body main section > ul li::before{left:-30px !important}}'
       'html:not(#mm-q) body main ol.mm-abc>li::before{content:counter(mmn,lower-alpha) ")" !important}'
       'html:not(#mm-q) body main blockquote p.mm-verse{text-indent:0 !important;padding-left:48px !important}'
       '/* the four RIT lines: the words in one column, as in Word */@media (min-width:641px){html:not(#mm-q) body main p.mm-hanglab{padding-left:11em !important;text-indent:-11em !important}html:not(#mm-q) body main p.mm-hanglab .mm-lab{min-width:11em !important}}')
