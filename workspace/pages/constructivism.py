# 7.2 Constructivism - page settings (25 Dec 2026), Essay template (owner 25 Dec 10:11 "yes")
# Word: Drive 1iVWCgxiwuONoFDsMHnejh4AxNmBXH3l8 (a925ff18..., his update of 25 Dec 12:03, eight portraits added); PDF 1qg_NMfFgMk7q_A0Cvdm-6hrxEaRO0yEd (553cae32...)
import os, re
MASK_WHITE = ['image5.jpeg']   # the oval portrait of Vygotsky stands on white: the white takes the page colour (his rule)
LABEL_COL = '10em'   # one column for names and labels, as in Word: the longest is Ernst von Glasersfeld
NO_TOC = True   # owner 25 Dec 15:21 "no page in the education section is to have a table of contents"
TEXT_EDITS = [
 ('by Jacqueline Grennon & Martin Brooks.', 'by Jacqueline Grennon Brooks & Martin G. Brooks.'),   # owner 25 Dec 13:25 "Change the second reference tho"
 ('By Dr. Avi Abner and Prof. Dr. Assen Zlatarov, Burgas State University, Republic', 'By Dr. Avi Abner, Burgas State University \u201cProf. Dr. Assen Zlatarov\u201d, Republic'),   # the article's own first page: one author; Prof. Dr. Assen Zlatarov is the university's name
]


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    B = lambda h: BeautifulSoup(h, 'html.parser').find()
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ')).strip()
    def one(sel, start):
        x = [p for p in main.select(sel) if T(p).startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    # name lines: the blue name and its dates, in Word's two columns
    n = 0
    for p in main.find_all('p'):
        m = re.fullmatch(r"([A-Z][A-Za-z' ]+?) ?(\(\d{4}[\u2013-]\d{4}\))", T(p))
        if m and p.find('span'):
            p.clear(); p['class'] = ['mm-wordline', 'mm-rt']; p.append(B('<span class="mm-lab"><span class="mm-hc-0432FF">%s</span> </span>' % m.group(1))); p.append(m.group(2)); n += 1
    assert n == 8, n
    for x in main.select('span.mm-wcol'):
        if '#4472C4' in x.get('style', ''): x.unwrap()   # the colour of a link in Word
    h = one('h2', 'Inquiry-Based and Student-Cantered'); h.string = 'Inquiry-Based and Student-Centred Learning'; h.find_parent('section')['id'] = 'inquiry-based-and-student-centred-learning'
    q = one('blockquote', '\u201cI\'ve always been'); a = q.find('a')   # Source upright, as in Word
    a.wrap(s.new_tag('span', attrs={'class': 'mm-wordrun', 'style': 'font-style:normal !important'})); [e.unwrap() for e in a.find_all('em')]
    for w in q.select('span.mm-wordrun'):   # the full stop inside the quotation is italic in Word, the one after Source is not
        if T(w) == '.': w.unwrap()
    t = a.parent.next_sibling; assert t.strip() == '.', repr(t); a.parent.append('.'); t.extract()
    for o, w, i_ in (('Key Principles of Constructivism', 'Key Principles', 'key-principles'), ('Early Psychological Foundations', 'Psychological Foundations - Early 20th Century', 'psychological-foundations-early-20th-century')):   # owner 25 Dec 15:22
        h = one('h2', o); h.string = w; h.find_parent('section')['id'] = i_
    # an entry's description stands under its title, like the others
    u, v = one('p', '\u2018Why Minimal Guidance'), one('p', 'This article critiques'); u.append(s.new_tag('br'))
    for c in list(v.contents): u.append(c.extract())
    v.decompose()
    u, v = one('p', '\u2018The historical development'), one('p', 'By Dr. Avi Abner'); u.append(s.new_tag('br'))
    for c in list(v.contents): u.append(c.extract())
    v.decompose()
    p = one('p', 'Ernst von Glasersfeld \u2018Radical'); p.find('br').decompose()


CSS = ''
_JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'constructivism-spacing.js'), encoding='utf-8').read().strip()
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
