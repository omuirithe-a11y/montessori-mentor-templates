# 7.1.2 Active Learning - page settings (25 Dec 2026), Essay template (owner 25 Dec 10:11 "yes")
# Word: Drive 1_a6R4L6c3Wa06QxLi9HUrDy6GJwpIfl_ (16b8b74f...); PDF 1UVq9pXTzkU5DRxzsMxN6Lr_ZPo7xlvkq (409d55f9...)
import os, re
MASK_WHITE = ['image13.jpeg']   # the engraving of Froebel stands on white: the white takes the page colour (his rule; as on 7.1.1)
NO_TOC = True   # owner 25 Dec 15:12 "remove the table of contents"
KEEP_SPELLING = ['sap nor flavor', 'but the judgment']   # inside quotations (Rousseau, Locke): quoted words keep their spelling

# typos corrected (owner 27 Oct: correct all typos; listed for him)
TEXT_EDITS = [
 ('Active Learning -a pedagogical', 'Active Learning - a pedagogical'), ('and reflection- is often', 'and reflection - is often'),
 ('a counter current which', 'a counter-current which'), ('(a blank slate- a term', '(a blank slate - a term'),
 ('years ago he wrote,', 'years ago he wrote, '),
 ('More than 2500 years ago', 'More than 2300 years ago'), ('There is nothing is in the intellect', 'There is nothing in the intellect'),
 ('phantasm -the sensory image- derived', 'phantasm - the sensory image - derived'), ('memorisation of Latin text and', 'memorisation of Latin texts and'),
 ('echoed his predecessors respect', 'echoed his predecessors\u2019 respect'),
 ('-often called \u2018the father of modern education\u2019- would', '- often called \u2018the father of modern education\u2019 - would'),
 ('1658) -the first illustrated textbook for children- was', '1658) - the first illustrated textbook for children - was'),
 ('great synthesizer', 'great synthesiser'), ('as far as is possible. ', 'as far as is possible.\u201d '), ('not coercion -', 'not coercion - '),
 ('from evidence acquired gained through', 'from evidence gained through'), ('a blank slate) and asked', '(a blank slate) and asked'),
 ('a forerunner of Montessori\u2019s', ' a forerunner of Montessori\u2019s'), ('of the mind- and in his', 'of the mind - and in his'), ('physical engagement,. He', 'physical engagement. He'),
 ('language, math, art', 'language, maths, art'), ('the heart of learning -', 'the heart of learning - '),
 ('His pragmatism -which', 'His pragmatism - which'), (')- rejected the separation', ') - rejected the separation'),
 ('extended time. in stark', 'extended time, in stark'), ('but to wait . And', 'but to wait. And'),
 ('order, and movement- and', 'order, and movement - and'), ('classroom today -where', 'classroom today - where'), ('counts to 1000- the', 'counts to 1000 - the'),
 ('Socrates and Aristotle, Aquinas and Aristotle, Comenius', 'Socrates and Aristotle, Aquinas and Erasmus, Comenius'),   # owner 25 Dec 12:53 "Yes it should. Good catch."
 ('the hand -guided by the senses- is', 'the hand - guided by the senses - is'),
 ('Teachers that teacher should guide', 'Teaches that the teacher should guide'), ('learner-cantered', 'learner-centred'), ('child-cantered', 'child-centred'),
 ('actual methods-mixed-age', 'actual methods - mixed-age'), (', which is a key source', ', is a key source'), ('. in Book II, Chapter XI', ', Chapter XI'),
 ('p.148', 'p. 148'), ('negative education\u201d-the child', 'negative education\u201d - the child'), ('skills and hands - on learning', 'skills and hands-on learning'),
 ('Chapter 14. p. 25.', 'Chapter 14, p. 25.'), ('"The Absorbent Mind, p. 249', 'The Absorbent Mind, p. 249'), ('Chapter 1:The School', 'Chapter 1: The School'), ('The Absorbent Mind p203', 'The Absorbent Mind, p. 203'),
]
LINKS = {'https://www.zeit-fragen.ch/en/archives/2023/nr-8-18-april-2023/': 'https://zeit-fragen.ch/en/2023/04/18/pestalozzis-motto-head-heart-and-hand/',   # the same article at the paper's new address (old one 404, 25 Dec)
         'https://spartacus-educational.com/U3Asocrates1.htm%20': 'https://spartacus-educational.com/U3Asocrates1.htm',   # Word's address had the words " - Section #2" in it: page not found
         'https://dn790008.ca.archive.org/0/items/': 'https://archive.org/download/rousseausemileor00rousiala/rousseausemileor00rousiala.pdf',   # the same PDFs at the Internet Archive's lasting address (Word's names one of its machines)
         'https://dn721903.ca.archive.org/0/items/': 'https://archive.org/download/vittorinodafeltr00woodiala/vittorinodafeltr00woodiala.pdf'}


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    B = lambda h: BeautifulSoup(h, 'html.parser').find()
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ')).strip()
    def one(sel, start, root=main):
        x = [p for p in root.select(sel) if T(p).startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    # the leftover codes of an AI tool in References (told to him 25 Dec 11:40)
    n = 0
    for x in list(main.find_all(string=lambda t: '\u3010' in t)):
        li = x.find_parent('li'); n += x.count('\u3010'); x.replace_with(NavigableString(re.sub(r'\s*\u3010[^\u3011]*\u3011\s*', '', x)))
        if not re.search(r'[.!?\u2026][\u201d"]?$', T(li)): li.append('.')
    assert n == 14, ('codes', n)
    n = 0
    for x in list(main.find_all(string=lambda t: re.search('Froebel|Fr\u00f5bel', t))):   # owner 25 Dec "always use Fr\u00f6bel, everywhere"
        n += len(re.findall('Froebel|Fr\u00f5bel', x)); x.replace_with(NavigableString(re.sub('Froebel|Fr\u00f5bel', 'Fr\u00f6bel', x)))
    report.append(('settings', 'written Fr\u00f6bel', str(n)))
    # Rousseau's paragraph is a paragraph in Word, with a quotation in it
    q = one('blockquote', 'Rousseau urged'); p = q.find('p'); i = 0
    for t in [t for t in p.find_all(string=True) if '\u201cTeach your scholar' in t]:
        a, b = t.split('\u201cTeach', 1); b, c = b.rsplit('\u201d', 1); e = B('<em></em>'); e.string = '\u201cTeach' + b + '\u201d'
        t.replace_with(e); e.insert_before(a); e.insert_after(c); i += 1
    assert i == 1; q.unwrap()
    # Dewey: / Montessori: - the template's label column, without Word's tabs
    for st in ('Dewey:', 'Montessori:'):
        q = one('blockquote', st)
        for t in q.select('span.mm-t'): t.decompose()
        q.find('p')['class'] = ['mm-hanglab']
        for a in q.find_all('a'): w = s.new_tag('span', attrs={'class': 'mm-wordrun', 'style': 'font-style:normal !important'}); a.wrap(w); [e.unwrap() for e in a.find_all('em')]   # [33] upright, as in Word
    # one sentence broken over two paragraphs in Word
    u, v = one('p', 'Active learning is not a modern invention'), one('p', 'Socrates comes the Socratic Method'); u.append(' ')
    for c in list(v.contents): u.append(c.extract())
    v.decompose()
    for x in list(u.find_all(string=lambda t: '\u00a0' in t)): x.replace_with(NavigableString(x.replace('\u00a0', ' ')))   # Word's fixed spaces broke its lines early
    x = next(t for t in main.find_all('strong') if t.get_text() == 'John Locke ('); sp = x.parent; x.replace_with('John Locke'); sp.insert_after(' (')
    x = next(t for t in main.find_all('strong') if t.get_text().strip() == ','); x.replace_with(', ')
    x = next(t for t in main.find_all(string=True) if 'social ends."' in t); y = x
    if '" "' in x or '." "' in x: x.replace_with(NavigableString(re.sub(r'social ends\."\s*"', 'social ends."', x)))
    else: raise AssertionError(repr(x))
    x = next(t for t in main.find_all(string=True) if t.strip() == 'tabula rasa -'); x.replace_with('tabula rasa ')
    # the table's colours in Word: red headings, blue names
    tb = main.find('table')
    for b in tb.find_all('br'): b.insert_before(' ')
    for th in tb.select('th'):
        if T(th): w = s.new_tag('span', attrs={'class': 'mm-hc-EE0000'}); [w.append(c.extract()) for c in list(th.contents)]; th.append(w)
    for tr in tb.select('tbody tr'):
        td = tr.find('td'); w = s.new_tag('span', attrs={'class': 'mm-hc-0432FF'}); [w.append(c.extract()) for c in list(td.contents)]; td.append(w)
    # Annotated Reading List: one section; each thinker a blue name, a beige line between them where Word has its lines, the entries in Word's two columns
    rl = main.find('section', id='annotated-reading-list'); names = ['Socrates', 'Aristotle', 'Thomas Aquinas', 'Desiderius Erasmus', 'John Amos Comenius', 'John Locke', 'Jean-Jacques Rousseau', 'Johann Heinrich Pestalozzi', 'Friedrich Fr\u00f6bel', 'John Dewey', 'Maria Montessori']
    k = 0; sec = rl.find_next_sibling('section')
    while T(sec.find('h2')) in names:
        nx = sec.find_next_sibling('section'); h = sec.find('h2'); assert T(h) == names[k]
        if k: rl.append(B('<p class="mm-gl"></p>'))
        t = B('<p class="mm-wordline mm-rt"><strong class="mm-hc-0432FF"></strong></p>'); t.strong.string = T(h); h.replace_with(t)
        for c in list(sec.children): rl.append(c.extract())
        sec.decompose(); sec = nx; k += 1
    assert k == 11, k
    n = 0
    for p in rl.find_all('p', recursive=False):
        if not p.find('br'): continue
        h = ''.join(str(c) for c in p.contents).replace('\u2409', '\t')
        a, b = re.split(r'<br\s*/?>', h); f = lambda z: BeautifulSoup(z, 'html.parser')
        if 'Summa Theologiae' in a: key, val = 'Thomas Aquinas, <em>Summa Theologiae</em>', 'Synthesizes Aristotelian philosophy with Christian theology.'; assert 'Synthesi' in a
        elif 'The Philosophy of Thomas Aquinas' in a: key, val = 'Brian Davies, <em>The Philosophy of Thomas Aquinas</em>', T(f(a)).split('The Philosophy of Thomas Aquinas')[1].strip()
        else:
            j = a.rindex('</em>'); key, val = a[:j].rstrip() + '</em>', f(a[j + 5:]).get_text().strip()
        m = f(b).get_text().strip(); assert m.startswith('Active Learning:') and val and m[16:].strip(), (a, b)
        p['class'] = ['mm-rl']; p.clear()
        for c in list(f('<span class="mm-rk">%s</span> <span class="mm-rv">%s</span><br/><span class="mm-rk">Active Learning:</span> <span class="mm-rv">%s</span>' % (key, val, m[16:].strip())).contents): p.append(c)
        n += 1
    assert n == 44, ('entries', n)
    # References: one list, as in Word (the notes under 13 and 22 belong to their numbers)
    rf = main.find('section', id='references'); ls = rf.find_all('ol', recursive=False); ol = ls[0]; cur = None
    for c in list(ol.find_next_siblings()):
        last = ol.find_all('li', recursive=False)[-1]
        if c.name == 'ol' and c.get('start'):
            for li in c.find_all('li', recursive=False): ol.append(li.extract())
            c.decompose()
        else: last.append(c.extract())
    assert len(ol.find_all('li', recursive=False)) == 34, len(ol.find_all('li', recursive=False))
    x = next(t for t in rf.find_all('p') if T(t) == 'https://www.pestalozzi.international/pestalozzi/jh-pestalozzi')
    prev = x.find_previous_sibling('p'); assert T(prev).startswith('Head:'); prev.append(B('<br/>')); prev.append(B('<a href="https://www.pestalozzi.international/pestalozzi/jh-pestalozzi" rel="noopener" target="_blank">https://www.pestalozzi.international/pestalozzi/jh-pestalozzi</a>')); x.decompose()
    # owner 25 Dec 15:17 "increase the spacing between each of those lines": Head, Heart, Hands and the address, each a line of its own
    parts = [[]]
    for c in list(prev.contents):
        if getattr(c, 'name', None) == 'br': parts.append([]); c.extract()
        else: parts[-1].append(c.extract())
    at = prev; prev.extend(parts[0])
    for q_ in parts[1:]:
        n_ = s.new_tag('p', attrs={'class': 'mm-hl'}); n_.extend(q_); at.insert_after(n_); at = n_
    assert len(parts) == 4, len(parts)
    for li in ol.find_all('li', recursive=False):
        if T(li).startswith('The quote is a concise'): li.append('.')
    # Articles: the blue title is the article's name, not a section
    h = one('h2', 'Why Kids Need'); sec = h.find_parent('section'); ar = main.find('section', id='articles')
    t = B('<p class="mm-wordline mm-rt"><span class="mm-hc-0432FF"></span></p>'); t.span.string = T(h); h.replace_with(t)
    for c in list(sec.children): ar.append(c.extract())
    sec.decompose()
    # Word's lines above the reading list and above References
    for i_ in ('summary', 'annotated-reading-list'): main.find('section', id=i_).append(B('<p class="mm-gl"></p>'))
    for x in main.select('span.mm-wcol'):   # Word's near-black grey takes the template's text colour (his rule of 21 Oct), so a paragraph is one colour
        if '#0F1115' in x.get('style', ''): x.unwrap()
    main.smooth()
    n = 0
    for a in main.find_all('a', href=True):
        for o, w in LINKS.items():
            if a['href'].startswith(o): a['href'] = w; n += 1
    assert n == 4, n


CSS = ('/* Annotated Reading List: Word\'s two columns, 24 between them (the template\'s gap between columns of a table); on phones the description goes under the name */'
       '@media (min-width:641px){html body main p.mm-rl{display:grid;grid-template-columns:37% minmax(0,1fr);column-gap:24px;text-align:left !important}html body main p.mm-rl br{display:none}}'
       '@media (max-width:640px){html body main p.mm-rl .mm-rk:first-child{display:block}}'
       '/* Word\'s line breaks inside the table only where the columns have Word\'s width */@media (max-width:830px){html body main table.mm-table td br{display:none}}'
       '/* reference 26: its long address left wide gaps between the words of the line above */html body main #references li:has(> a[href*="creed.htm"]){text-align:left !important}'
       '/* owner 25 Dec 15:14: "make the educators beside the text also 150" */html:not(#mm-q):not(#mm-r) body main .mm-float .pim{height:150px !important;width:auto !important}'
       '/* owner 25 Dec 15:14 "double the gaps between those images": twice the gap the page gives the row of five (38.4 at full width); on narrower computers as much of it as fits */@media (min-width:831px){html:not(#mm-q) body main .mm-row{column-gap:min(76.8px,calc((100% - 574px) / 4)) !important}}'
       '/* owner 25 Dec 15:16: regular small black dots, in line with the text above */html:not(#mm-q):not(#mm-r) body main #references ul.mm-inner{padding-left:24px !important}html:not(#mm-q):not(#mm-r) body main #references ul.mm-inner>li{padding-left:0 !important}html:not(#mm-q):not(#mm-r) body main #references ul.mm-inner>li::before{content:"\\2022" !important;left:-24px !important}'
       '/* owner 25 Dec 15:17: Head, Heart, Hands and the address as far apart as the references */html:not(#mm-q) body main #references li p.mm-hl{margin-top:12.3px !important}'
       '/* Dewey: and Montessori: the template\'s label column, inside a quotation */'
       '@media (min-width:641px){html:not(#mm-q):not(#mm-r) body main blockquote.pullquote p.mm-hanglab{padding-left:8em !important;text-indent:-8em !important}html:not(#mm-q):not(#mm-r) body main blockquote.pullquote p.mm-hanglab .mm-lab{display:inline-block;min-width:8em;text-indent:0 !important}}')
_JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'active-learning-spacing.js'), encoding='utf-8').read().strip()
_STY = ('<style id="mm-essay-look-12nov">'
 '/* red line under red headings, 16 below the letters (8 Nov) */html body main section > h2.mm-hc-EE0000{border-bottom:1px solid currentColor !important}'
 '/* 12 Nov: gap between lines of quotations 20 */' + ','.join('html:not(#mm-q):not(#mm-r) body main blockquote' + x for x in ('', ' p', ' cite', '.pullquote', '.pullquote p', '.pullquote cite')) + '{line-height:32px !important}'
 '/* 12 Nov: no line under a Table of contents entry */html:not(#mm-q) body .toc a,html:not(#mm-q) body .toc a:hover{border-bottom:0 !important}'
 '</style>')
_TURN = '<script id="mm-hero-turn">(function(){var s=[].slice.call(document.querySelectorAll(\'.hero>.mm-hs\'));if(!s.length||(window.matchMedia&&matchMedia(\'(prefers-reduced-motion: reduce)\').matches))return;var i=-1;setInterval(function(){if(document.hidden)return;if(i>=0)s[i].classList.remove(\'on\');i++;if(i>=s.length){i=-1;return;}s[i].classList.add(\'on\');},6000);})();</script>'   # the script that turns the hero's images every 6 seconds, from The History of Education (live)
_H = '<div class="hero" style="background-image:url(\'images/hero.jpg\');background-position:center 50%">'
PAGE_CODE_REPLACE = [
 (_H, _H + ''.join("<div class=\"mm-hs\" style=\"background-image:url('images/hero-%d.jpg')\"></div>" % k for k in range(2, 7))),   # the Education section's rotating hero, as on The History of Education
 ('</body>', _TURN + _STY + '<script id="mm-one-spacing">\n' + _JS + '\n</script></body>'),
]
