# 7.3 Comenius - page settings (25 Dec 2026), Essay template, as the other Education essays
# Word: Drive 1A0i6TqWqagziizz9tKSt897EX2U7A1Rg (de4e58f6...); PDF 10tYkqSKeGK8lpivPGKaAfQ3PYD_rooYF (338dd37c...)
import os, re
NO_TOC = True   # owner 25 Dec 15:21 "no page in the education section is to have a table of contents"
CAPTIONS_FROM_WORD = True

# typos corrected (owner 27 Oct: correct all typos; listed for him)
TEXT_EDITS = [
 ('In 1654, he was offered', 'In 1642, he was offered'),   # owner 25 Dec 21:25 "change to 1642"
 ('teacher-centered', 'teacher-centred'), ('was inextricable intertwined', 'was inextricably intertwined'),
 ('in Germany, when he was exposed', 'in Germany, where he was exposed'),
 ('\u201cDidactic\u2019 signifies the art of teaching.\u201d', '\u2018Didactic\u2019 signifies the art of teaching.'),
 ('educational context. i.e., the', 'educational context, i.e., the'),
 ('universal system of education and detailed his ideas', 'universal system of education and details his ideas'), ('teaching methods, that are systematic', 'teaching methods that are systematic'),
 ('a love of learning,', 'a love of learning.'), ('It influenceed', 'It influenced'), ('learner-cantered', 'learner-centred'), ('the 1630\u2019s', 'the 1630s'), ('after the bible', 'after the Bible'),
 ('This innovative approach of this book', 'The innovative approach of this book'), ('"the whole person."', '\u201cthe whole person\u201d.'),
 ('was a criticic of', 'was a critic of'), ('Fr\u00f6ebel', 'Fr\u00f6bel'),
 ('instruction -progressing from simple to complex concepts- shaped', 'instruction - progressing from simple to complex concepts - shaped'),
 ('Teachers Day', 'Teachers\u2019 Day'), ('Exhibens -- The', 'Exhibens - The'), ('from burning -- even', 'from burning - even'), ("Keating's", "Keatinge's"),
]
_R = 'https://ursecure.roehampton.ac.uk/digital-collection/froebel-archive/'
LINKS = {   # Word's address -> the same thing at an address that lasts (all tested 25 Dec 2026)
 'https://web.archive.org/web/20141010092911/http:/studentzone.roehampton.ac.uk/library/digital-collection/froebel-archive/index.html': _R,   # the University's own live pages, in place of the archived copies of them
 'https://web.archive.org/web/20141010092911/http:/studentzone.roehampton.ac.uk/library/digital-collection/froebel-archive/great-didactic/index.html': _R + 'great-didactic/index.html',
 'https://web.archive.org/web/20151008183723/http:/studentzone.roehampton.ac.uk/library/digital-collection/froebel-archive/cormenius-education-reform/index.html': _R + 'cormenius-education-reform/index.html',
 'https://webhost.bridgew.edu/rsylvester/inted/unesco/com.pdf': 'https://monoskop.org/images/1/12/Piaget_Jean_1993_Jan_Amos_Comenius_1592-1670.pdf',   # Piaget's profile, the UNESCO PDF; the old server no longer answers
 'https://www.fh-augsburg.de/~harsch/corb_0.html': 'https://www.tha.de/~harsch/corb_0.html',   # the same library at its new address
 'https://dn790007.ca.archive.org/0/items/': 'https://archive.org/download/cu31924031053709/cu31924031053709.pdf',   # Word's addresses name one of the Internet Archive's machines
 'https://ia903109.us.archive.org/23/items/': 'https://archive.org/download/janualinguarumreseratathegateoflan/Janua_Linguarum_reserata_The_Gate_of_Lan.pdf',
 'https://dn720403.ca.archive.org/0/items/': 'https://archive.org/download/bim_early-english-books-1475-1640_porta-linguarum-trilingu_komensk-jan-amos_1631/bim_early-english-books-1475-1640_porta-linguarum-trilingu_komensk-jan-amos_1631.pdf',
 'https://dn720809.ca.archive.org/0/items/': 'https://archive.org/download/bim_early-english-books-1641-1700_janua-linguarum-reserata_comenius-johann-amos_1650/bim_early-english-books-1641-1700_janua-linguarum-reserata_comenius-johann-amos_1650_itemimage.png',
}


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    F = lambda h: list(BeautifulSoup(h, 'html.parser').contents)
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ')).strip()
    def one(sel, start, root=main):
        x = [p for p in root.select(sel) if T(p).startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    def fill(e, h):
        e.clear()
        for c in F(h): e.append(c)
    def A(u, t, blue=False): return '<a href="%s" rel="noopener" target="_blank">%s</a>' % (u.replace('&', '&amp;'), '<span class="mm-hc-0432FF">%s</span>' % t if blue else t)
    n = {}
    for a in main.find_all('a', href=True):
        for o, w in LINKS.items():
            if a['href'].startswith(o): a['href'] = w; n[o] = n.get(o, 0) + 1
    assert len(n) == len(LINKS), n
    href = lambda e, t: next(a['href'] for a in e.find_all('a') if T(a).startswith(t))
    # the caption is a link in Word
    c = one('figcaption', 'Keating'); fill(c, A('https://en.wikisource.org/wiki/The_Great_Didactic_of_John_Amos_Comenius', '<em>%s</em>' % T(c)))   # italic, as in Word
    # the three books: Latin title, English title, year - the English titles in one column (the template's own tab stops of 48)
    TAB = lambda k: '<span class="mm-t">%s</span>' % ('\u2409' * k)
    h = one('h2', '\u2018Didactica Magna'); fill(h, '<em>\u2018Didactica Magna\u2019</em>' + TAB(3) + '\u2018The Great Didactic\u2019 or \u2018The Whole Art of Teaching\u2019' + TAB(1) + '1628')
    h = one('h2', '\u2018Janua'); fill(h, '\u2018Janua Linguarum Reserata\u2019' + TAB(1) + '\u2018The Gate of Languages Unlocked\u2019' + TAB(1) + '1631')
    h = one('h2', '\u2018Orbis'); u = h.find('a')['href']; fill(h, '\u2018Orbis Sensualium Pictus\u2019' + TAB(2) + '\u2018' + A(u, 'The Visible World in Pictures') + '\u2019' + TAB(1) + '1658')
    # the fifth of the Key Ideas is a line of the list in Word, with a quotation in it
    q = one('blockquote', 'Education should be accessible'); ul = q.find_previous_sibling(); assert ul.name == 'ul'
    a, b = T(q).split(': \u201c ... ', 1); li = s.new_tag('li'); fill(li, a + ': <em>\u201c... ' + b + '</em>'); ul.append(li); q.decompose()
    q = one('blockquote', '\u201c ... not the children'); p = q.find('p'); p.string = T(p).replace('\u201c ... ', '\u201c... ')
    ct = q.find('cite'); fill(ct, '- \u2018The Great Didactic of John Amos Comenius\u2019, p. 66. (1896)')
    # two entries are paragraphs in Word, with a quotation in each
    for st, k in (('Jean Piaget on', ': \u201cComenius is thus'), ('The Comenius Foundation', ': \u201cComenius owned')):
        q = one('blockquote', st); p = q.find('p'); q.unwrap(); done = 0
        for t in list(p.find_all(string=True)):
            if '\u201cComenius ' in t:
                i = t.index('\u201c'); e = s.new_tag('em'); e.string = t[i:].strip(); t.replace_with(e); e.insert_before(t[:i]); done += 1
        assert done == 1, st
    # links cut into pieces by Word made whole
    p = one('p', 'Comenius (1592-1670)'); u1, u2 = href(p, 'Comenius'), href(p, 'Key'); fill(p, A(u1, 'Comenius (1592-1670)', 1) + ' by Donald Clark, an article in his series on ' + A(u2, 'Key Educational Thinkers') + '.')
    # Resources - Books: a title and its description are one entry, as in Word
    p = one('p', '\u2018The Great Didactic of John Amos Comenius PDF'); us = [a['href'] for a in p.find_all('a')]; assert len(us) == 4
    q = one('blockquote', '\u201cTranslated into'); u = href(q, 'Here')
    p['class'] = ['mm-pdfline']; bd = lambda x: '<a class="pdf" href="%s" rel="noopener" target="_blank">PDF</a>' % x
    fill(p, A(us[0], '\u2018The Great Didactic of John Amos ', 1) + '<span class="mm-bj" style="white-space:nowrap">' + A(us[0], 'Comenius\u2019', 1) + ''.join(bd(x) for x in us[1:]) + '</span>')   # three badges: the last word and the badges in the template's own unbreakable span
    d = s.new_tag('p'); fill(d, '<em>\u201cTranslated into English and Edited with Biographical, Historical and Critical Introductions by M. W. Keatinge\u201d</em>. (1967) ' + A(u, 'Here')); q.replace_with(d)
    p, q = one('#resources-books p', 'Orbis Sensualium Pictus'), one('p', 'Digiti'); u, u1, u2 = href(p, 'Orbis'), href(q, 'Digiti'), href(q, 'here')
    fill(p, A(u, 'Orbis Sensualium Pictus', 1) + '/<em class="mm-hc-0432FF">The Visible World Depicted</em>. (1887 version).<br/>' + A(u1, 'Digitised') + ' by the Library of Congress. Original in Latin, ' + A(u2, 'here') + '.'); q.decompose()
    p, q = one('p', 'Didactica Magna, at'), one('p', '\u2018Samuel Hartlib'); u, u1 = href(p, 'Didactica'), href(p, 'The')
    fill(p, A(u, 'Didactica Magna', 1) + ', at ' + A(u1, 'The Hartlib Papers') + '<br/>' + T(q)); q.decompose()
    p = one('#resources-books p', 'Janua Linguarum Reserata'); u, u1 = href(p, 'Janua'), href(p, 'The Gate'); p.attrs.pop('style', None)
    fill(p, A(u, 'Janua Linguarum Reserata', 1) + '/<span class="mm-hc-0432FF">\u2018</span>' + A(u1, 'The Gate of Tongues Unlocked', 1) + '<span class="mm-hc-0432FF">\u2019</span>. (1631)')
    p = one('p', "Comenius' School of Infancy"); u = href(p, 'Comenius')
    fill(p, A(u, "Comenius' School of Infancy: An Essay on the Education of Youth During the First Six Years", 1) + ', edited with an Introduction and Notes by Will S. Monroe. (1896)')
    p = one('p', '\u2018Comenius and The'); u = href(p, 'Comenius'); fill(p, A(u, '\u2018Comenius and The Beginnings of Educational Reform\u2019', 1) + ' by Will S. Monroe. (1900)')
    # red in Word like the other red headings
    h = one('h2', 'Photo Credits'); h['class'] = ['mm-hc-EE0000']
    # owner 25 Dec 21:53 "place the bottom of this image in line with the bottom of Wisdom. Farewell!": the alphabet image goes beside the closing quotation; the spacing script sets its height on the page
    e = one('p', 'The book ends with'); fl = [f for f in e.find_parent('section').select('.mm-float')]; assert len(fl) == 1; e.insert_before(fl[0].extract())
    q = one('blockquote', '\u2018Thus thou'); q['class'] = ['pullquote', 'beside-photo']   # the template's own class for a quotation that stands beside an image
    # owner 25 Dec 21:28 "dividers before: Janua Linguarum Reserata, Orbis Sensualium Pictus": the template's beige line, 30 above and below
    for t in ('\u2018Janua', '\u2018Orbis'):
        s_ = one('h2', t).find_parent('section').find_previous_sibling('section'); s_.append(F('<p class="mm-gl"></p>')[0])
    main.smooth()


CSS = ('/* these two images stand by the last line beside them (owner 25 Dec 21:53, 21:55), so the space the template puts above an image to level its top is not used */html body main .mm-fspacer:has(+ .mm-float img:is([data-full="images/018.jpg"],[data-full="images/025.jpg"])){height:0 !important}'
       '/* owner 25 Dec 21:55 "make this image 200" */html:not(#mm-q):not(#mm-r):not(#mm-s) body main .mm-float .pim:has(> img[data-full="images/025.jpg"]){height:200px !important;width:auto !important}'
       '/* owner 25 Dec 21:54 "increase the space between these images by 50%": 57.6, was 38.4 (5.05% of the row, was 3.37%); on narrower computers as much of it as fits (the four images are 774 wide) */@media (min-width:960px){html:not(#mm-q) body main #death-of-comenius .mm-row,html:not(#mm-q) body main #death-of-comenius .mm-row .mm-imgs{column-gap:min(5.05%,calc((100% - 774px)/3)) !important}}'
       '/* owner 25 Dec 21:50 "Line 1 full name, Line 2 Sub-title": each line stays one line; the usual size (28 on phones, 40 above), less where the screen is too narrow for the sub-title, which is 14.25 times as wide as its size */@media (max-width:640px){html:not(#mm-q):not(#mm-r) body .hero h1{font-size:min(28px,calc((100vw - 48px)/14.25)) !important}}@media (min-width:641px) and (max-width:720px){html:not(#mm-q):not(#mm-r) body .hero h1{font-size:min(40px,calc((100vw - 140px)/14.25)) !important}}'
       '/* owner 25 Dec 21:27 "make this 150", 21:30 "also have photos beside text @150" */html:not(#mm-q):not(#mm-r) body main .mm-float .pim{height:150px !important;width:auto !important}'
       '/* three PDF badges on one line: each 24 after what stands before it, the template\'s own space before a badge */html body main p.mm-pdfline .mm-bj > a.pdf{margin-left:24px !important}'
       '/* the image beside the list opens on a click: the lines of the list lay over it */html body main .mm-float{position:relative;z-index:1}'
       '/* phones and tablets: the tabs in the three book titles are one space, so the titles wrap as ordinary lines */@media (max-width:830px){html body main h2 .mm-t{white-space:normal !important;word-spacing:.25em}}'
       '/* the four images of the mausoleum row share one height on phones: the template\'s 180, less where the screen is too narrow for the banknote (600 x 285) */@media (max-width:640px){html body main #death-of-comenius .mm-row .pim{height:min(180px,calc((100vw - 48px)*285/600)) !important;width:auto !important}}')
_JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'comenius-spacing.js'), encoding='utf-8').read().strip()
_STY = ('<style id="mm-essay-look-12nov">'
 '/* red line under red headings, 16 below the letters (8 Nov) */html body main section > h2.mm-hc-EE0000{border-bottom:1px solid currentColor !important}/* owner 25 Dec 21:29: green lines under the green headings, the same line */html body main section > h2.mm-hc-00B050{border-bottom:1px solid currentColor !important}'
 '/* 12 Nov: gap between lines of quotations 20 */' + ','.join('html:not(#mm-q):not(#mm-r) body main blockquote' + x for x in ('', ' p', ' cite', '.pullquote', '.pullquote p', '.pullquote cite')) + '{line-height:32px !important}'
 '/* 12 Nov: no line under a Table of contents entry */html:not(#mm-q) body .toc a,html:not(#mm-q) body .toc a:hover{border-bottom:0 !important}'
 '</style>')
_TURN = '<script id="mm-hero-turn">(function(){var s=[].slice.call(document.querySelectorAll(\'.hero>.mm-hs\'));if(!s.length||(window.matchMedia&&matchMedia(\'(prefers-reduced-motion: reduce)\').matches))return;var i=-1;setInterval(function(){if(document.hidden)return;if(i>=0)s[i].classList.remove(\'on\');i++;if(i>=s.length){i=-1;return;}s[i].classList.add(\'on\');},6000);})();</script>'   # the script that turns the hero's images every 6 seconds, from The History of Education (live)
_H = '<div class="hero" style="background-image:url(\'images/hero.jpg\');background-position:center 50%">'
PAGE_CODE_REPLACE = [
 (_H, _H + ''.join("<div class=\"mm-hs\" style=\"background-image:url('images/hero-%d.jpg')\"></div>" % k for k in range(2, 7))),   # the Education section's rotating hero, as on The History of Education
 ('</body>', _TURN + _STY + '<script id="mm-one-spacing">\n' + _JS + '\n</script></body>'),
]
