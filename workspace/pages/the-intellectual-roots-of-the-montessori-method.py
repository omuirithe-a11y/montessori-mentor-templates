# 7.1.1 The Intellectual Roots of the Montessori Method - page settings (25 Dec 2026), Essay template (owner 25 Dec 10:11 "yes")
# Word: Drive 1QcAjYmpGccgExDh3qQ4hZQrbVMiwGhnd (a47115df...); PDF 1ceskO0ax5ZdfEt5qIwWZcInED_Utek5r (10725623...)
import os
MASK_WHITE = ['image5.jpeg', 'image7.tif']   # the engraving of Froebel and the portrait of Seguin stand on white: the white takes the page colour (his rule)

# typos corrected (owner 27 Oct: correct all typos; listed for him)
NO_TOC = True   # owner 25 Dec 15:21 "no page in the education section is to have a table of contents"
TEXT_EDITS = [
 ('the extend of his knowledge', 'the extent of his knowledge'),
 ('insight -that the child', 'insight - that the child'), ('needs and capacities- marked', 'needs and capacities - marked'),
 ('as someone who whose role', 'as someone whose role'),
 ('march of developments.\u2019', 'march of developments.\u201d'),
 ('[mere] words! \u2018Life', '[mere] words!\u2019 \u2018Life'),
 ('in a childs soul', 'in a child\u2019s soul'),
 ('presented -as the gifts were- in an strict', 'presented - as the gifts were - in a strict'),
 ('language acquisition- had', 'language acquisition - had'),
 ('who demonstarted that', 'who demonstrated that'),
 ('child-centered education', 'child-centred education'), ('eclectic synthesizer', 'eclectic synthesiser'),
 ('an awaness and', 'an awareness and'),
 ('Method -like all', 'Method - like all'), ('preceded it- did', 'preceded it - did'),
 ('Oringianlly', 'Originally'), ('after she open her', 'after she opened her'),
 ('childhood development,.', 'childhood development.'),
 ('(eft to right)', '(left to right)'), ('Fr\u00f4bel', 'Fr\u00f6bel'),
]
LINKS = {'https://ses.library.usyd.edu.au/handle/2123/1859': 'https://core.ac.uk/download/41230723.pdf',   # the University of Sydney's repository is offline until 5 Jan 2027 and is being replaced (its own notice, 16 Dec 2026); the same thesis, whole, on CORE
         'http://ornamentalpassions.blogspot.com/2008/11/2-bloomsbury-square-wc1.html?google_abuse=': 'http://ornamentalpassions.blogspot.com/2008/11/2-bloomsbury-square-wc1.html'}   # the address without Google's temporary code


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    def one(sel, start):
        x = [p for p in main.select(sel) if p.get_text().strip().startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    # the two lines that name Emile belong to the quotation above them (in Word: a line of their own under it), like the other two
    n = 0
    for p in main.find_all('p'):
        if p.get_text().replace('\u2409', '').strip().startswith('-\u2018\u00c9mile'):
            q = p.find_previous_sibling(); assert q.name == 'blockquote' and not q.find('cite')
            c = s.new_tag('cite') if hasattr(s, 'new_tag') else BeautifulSoup('<cite></cite>', 'html.parser').cite
            c.string = '- ' + p.get_text().replace('\u2409', '').strip()[1:].strip(); q.append(c); p.decompose(); n += 1
    assert n == 2, (n, [str(x)[:300] for x in main.find_all(['p','cite','blockquote']) if 'mile, or On Education,' in x.get_text()])
    for t in main.select('blockquote cite span.mm-t'): t.decompose()   # attributions start alike (The Prepared Environment, 25 Oct)
    # Resources: the blue title of the film is a title like the six above it, not a section of its own
    h = one('h2', 'Froebel, Steiner'); sec = h.find_parent('section'); res = main.find('section', id='resources')
    t = BeautifulSoup('<p class="mm-wordline"><span class="mm-blue"></span></p>', 'html.parser').p; t.span.string = h.get_text().strip(); h.replace_with(t)
    for c in list(sec.children): res.append(c.extract())
    sec.decompose()
    n = 0
    for p in res.find_all('p', recursive=False):
        k = next(c for c in p.contents if not (isinstance(c, NavigableString) and not c.strip()))
        if getattr(k, 'name', None) == 'a' or (getattr(k, 'name', None) == 'span' and {'mm-blue', 'mm-wcol'} & set(k.get('class', []))): p['class'] = p.get('class', []) + ['mm-rt']; n += 1
    assert n == 8, ('titles', n)
    n = 0
    for a in main.find_all('a', href=True):
        for o, w in LINKS.items():
            if a['href'].startswith(o): a['href'] = w; n += 1
    assert n == 2, n
    # owner 25 Dec 11:01 "always use Fr\u00f6bel, everywhere"; the film's published title and the Froebel Trust's own quoted description keep their spelling (his rule: names of organisations, published titles and quoted words stay)
    film = one('p', 'Froebel, Steiner'); keep = (film, film.find_next_sibling('p')); n = 0
    for x in list(main.find_all(string=lambda t: 'Froebel' in t)):
        if any(k in x.parents for k in keep): continue
        n += x.count('Froebel'); x.replace_with(NavigableString(x.replace('Froebel', 'Fr\u00f6bel')))
    report.append(('settings', 'Froebel written Fr\u00f6bel (owner 25 Dec 11:01)', str(n)))
    # owner 25 Dec 11:02 "place all dates of books in brackets": the four source lines and the five books in Resources, written alike, with no full stop after the bracket
    import re; n = 0
    for e in main.select('blockquote cite, p.mm-rt'):
        x = [t for t in e.find_all(string=True) if t.strip()][-1]; m = re.search(r'(\d{4})\.?\s*$', x)
        if m: x.replace_with(NavigableString(x[:m.start()] + '(' + m.group(1) + ')')); n += 1
    assert n == 9, ('dates', n)
    # owner 25 Dec 11:02 "add a divider after the table of contents": the template's beige line, 30 above and below
    # (25 Dec 15:21: the table of contents is gone, and the line under it with it)
    # owner 25 Dec 11:06 "make one paragraph": This innovation ... + Comenius's extensive ...
    u, v = one('p', 'This innovation reflected'), one('p', "Comenius's extensive"); assert u.find_next_sibling() is v
    u.append(NavigableString(' '))
    for c in list(v.contents): u.append(c.extract())
    v.decompose()
    # owner 25 Dec 11:06-11:07 "increase the space above Friedrich Froebel", "and also above Itard's student and collaborator": 50, his figure for the space above a new section
    for t in ('Friedrich Fr\u00f6bel', "Itard's student"): q = one('p', t); q['class'] = q.get('class', []) + ['mm-sp50']
    report.append(('settings', 'two attributions joined to their quotations; 8 resource titles marked; blog address cleaned', ''))


CSS = ('/* the three busts share one height on phones: his 150 for images in a row, less where the screen is too narrow for the widest (1600 x 714) */'
       '@media (max-width:640px){html body main .mm-row .pim{height:min(150px,calc((100vw - 48px)*714/1600)) !important;width:auto !important}}'
       # owner 25 Dec 15:52 "place the left image on the left margin and the right image on the right margin"
       '@media (min-width:831px){html:not(#mm-q):not(#mm-r) body main .mm-row{justify-content:space-between !important}}'
       # the wide Newton image left no room for a line of text beside it at 641: his 120 for images beside text there too
       '@media (min-width:641px) and (max-width:830px){html body main .mm-float .pim:has(> img[data-full="images/009.jpg"]){height:120px !important;width:auto !important}}'
       # the space kept under the portrait of Itard pushed the portrait of Seguin 1 px below its first line: no extra space there, the two portraits stand level with their own first lines
       '@media (min-width:831px){html body main .mm-float:has(img[data-full="images/006.jpg"]){margin-bottom:0 !important}}'
       # owner 25 Dec 11:08 "make all the photos of the 8 educators 3.5cm high"; 15:50 "make those images 150 as well"
       'html:not(#mm-q):not(#mm-r) body main .mm-float .pim:has(> img:is(' + ','.join('[data-full="images/%03d.jpg"]' % k for k in range(1, 9)) + ')){height:150px !important;width:auto !important}')
_JS = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'the-intellectual-roots-of-the-montessori-method-spacing.js'), encoding='utf-8').read().strip()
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
