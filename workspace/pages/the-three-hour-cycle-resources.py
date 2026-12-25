# 2.3.1 The Three-Hour Cycle Resources - page settings (25 Dec 2026), Resources template, in the entry style of The Prepared Environment Resources
# Word: Drive 1tqr_EPev3ec3_wTm5sGsAiVLsCwIVi4o (ebfaa4cc...); PDF 1ujFbxdbEImjs2EsAbRKLKVPRGcdbooxw (4002d7c0...), both of 25 Dec 18:07
import re, os, sys, runpy
_D = os.path.dirname(os.path.abspath(__file__))
_H = runpy.run_path(os.path.join(_D, 'books-by-montessori.py')); _P = runpy.run_path(os.path.join(_D, 'the-prepared-environment-resources.py'))
_runs, _pieces_html, _esc = _H['_runs'], _H['_pieces_html'], _H['_esc']
_src_html = _P['_src_html']
BLUES, REDS = _H['BLUES'], _H['REDS']
NO_TOC = True   # Word has no contents list and the page has one heading ("Flow")

# typos corrected (owner 27 Oct: correct all typos; listed for him)
TEXT_EDITS = [('Mihaly Cziksentmihalyi', 'Mihaly Csikszentmihalyi'), (', emphasizes the role', ', emphasises the role'),
              ('children -who are not neurodivergent and have no learning disabilities- struggle', 'children - who are not neurodivergent and have no learning disabilities - struggle'),
              ('Primary / 3-6 Classroom', 'Primary/3-6 Classroom'),   # his rule: no spaces around a slash; also as on the rubric itself
              ('effortful activity \u2013 what', 'effortful activity - what')]   # his rule: short dashes only
KEEP_SPELLING = ['Endeavor Schools', 'polarization of attention', 'teacher training center']   # quoted words
RR = 'https://www.rhymeandreasonacademy.com/schedule-%d/'
LINKS = {'https://www.gutenberg.org/files/24727/24727-h/24727-h.htm': 'https://www.gutenberg.org/files/24727/24727-h/24727-h.htm#Page_97',   # Word's link goes to page 97 (its anchor, which the helper does not read)
         RR % 1: 'https://homeacademia.blog/?p=442', RR % 2: 'https://homeacademia.blog/?p=447', RR % 3: 'https://homeacademia.blog/?p=453',   # gone (404); the same three articles on the author's new blog, linked from her old site
         'https://www.researchgate.net/profile/Mihaly-Csikszentmihalyi/publication/224927532_Flow_The_Psychology_of_Optimal_Experience/links/55ad6c2f08aed614b097b39e/Flow-The-Psychology-of-Optimal-Experience.pdf?_tp=eyJjb250ZXh0Ijp7ImZpcnN0UGFnZSI6InB1YmxpY2F0aW9uIiwicGFnZSI6InB1YmxpY2F0aW9uIn19':
         'https://www.researchgate.net/profile/Mihaly-Csikszentmihalyi/publication/224927532_Flow_The_Psychology_of_Optimal_Experience/links/55ad6c2f08aed614b097b39e/Flow-The-Psychology-of-Optimal-Experience.pdf'}   # without the visitor code
TITLE_LINK = {45: 'https://www.montessori.org.au/publications/ami-uk-direction/ami-uk-direction-issue-03-spring-2009',   # Word's PDF is gone (404) and no free copy was found: Montessori Australia's page for the issue, which lists the article; no PDF badge, the PDF there is for members
              53: 'https://medium.com/a-teachers-hat/the-state-of-flow-while-learning-d1d15f332fa0'}   # Word has no link: the article itself
HEAD = 42
TITLES = {3, 6, 13, 17, 21, 28, 31, 34, 38, 39, 45, 49, 53, 57}   # a work's title on its own line (blue, or a link, in Word)


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    import docx
    from docx.oxml.ns import qn
    a = sys.argv; P = docx.Document(a[a.index('--docx') + 1]).paragraphs
    secs = [[]]; entry = None
    def close():
        nonlocal entry
        if entry: secs[-1].append('<div class="res-entry">%s</div>' % ''.join(entry))
        entry = None
    def A(h, t, c=''): return '<a%s href="%s" rel="noopener" target="_blank">%s</a>' % (c, _esc(LINKS.get(h, h)), t)
    n = nt = 0
    for i, p in enumerate(P):
        if i == 0: continue   # the page's title (the hero's)
        pcs = [[x[0].replace('\u00a0', ' ')] + list(x[1:]) for x in _runs(p, qn)]; txt = ''.join(x[0] for x in pcs).strip()
        if not txt: continue
        n += 1
        if i == HEAD:   # green in Word. Word's line above it is left out (owner 2 Nov 15:54: no dividers above green headings)
            close(); assert txt == 'Flow'; secs.append(['<h2 class="mm-hc-00B050" id="flow">Flow</h2>']); continue
        first = next(x for x in pcs if x[0].strip())
        if first[1] in REDS:
            close(); entry = ['<h3 class="material-name res-src">%s</h3>' % _src_html(pcs).replace('</span></span>(<a', '</span></span><span class="mm-ink">(</span><a')]; continue   # Word colours one bracket blue, its pair black: both black
        assert entry is not None, (i, txt)
        if i in TITLES:
            nt += 1
            pdf = {x[3] for x in pcs if x[3] and x[0].strip() == 'PDF'}; body = [x for x in pcs if x[0] != '\t' and not (x[3] and x[0].strip() == 'PDF')]
            hs = {x[3] for x in body if x[3]}; whole = i != 3 and bool(hs)
            if i in TITLE_LINK: assert not hs; t = A(TITLE_LINK[i], _esc(re.sub(r'\s+', ' ', ''.join(x[0] for x in body)).strip())); pdf = set()
            elif whole:
                assert len(hs) == 1
                t = A(hs.pop(), _esc(re.sub(r'\s+', ' ', ''.join(x[0] for x in body if x[3])).strip()))
            elif hs:   # the book: title, page (a link), year
                t = _esc(''.join(x[0] for x in body[:1]).strip()) + ' ' + A(hs.pop(), 'Pp. 97+')
            else: t = _esc(re.sub(r'\s+', ' ', ''.join(x[0] for x in body)).strip())
            rest = re.sub(r'\s+', ' ', ''.join(x[0] for x in body if not x[3])).strip() if whole else ('(1917)' if i == 3 else '')
            assert i in (3, 34) or not rest, (i, rest)
            if rest:   # words after the title: a sentence line, so they follow it with one space, as Word
                if i == 3:   # the book: a title line, as every other entry, its page link and year in the same line
                    entry.append('<div class="res-item"><span class="res-title">%s <span class="mm-ink">(1917)</span></span></div>' % t); continue
                entry.append('<p class="res-desc">%s %s</p>' % (t, _esc(rest))); continue
            assert len(pdf) <= 1
            entry.append('<div class="res-item"><span class="res-title">%s</span>%s</div>' % (t, ''.join(' ' + A(h, 'PDF', ' class="pdf"') for h in pdf))); continue
        h = _pieces_html([x for x in pcs if not (x[0] == '\t' and x is pcs[-1])]).replace('\u2019</a>', '</a>\u2019')   # a closing quotation mark stands outside the link, like the opening one
        for u, v in LINKS.items(): h = h.replace('href="%s"' % _esc(u), 'href="%s"' % _esc(v)).replace('href="%s"' % u, 'href="%s"' % v)
        if i == 58: h = re.sub(r'unknown\s*<a', '<span class="mm-keep">unknown<span class="mm-tsp"> </span><a', h) + '</span>'; assert 'mm-keep' in h   # the badge stays with its last word
        entry.append('<p class="res-desc">%s</p>' % h.strip())
    close(); assert nt == len(TITLES), nt
    main.clear()
    main.append(BeautifulSoup(''.join('<section class="section">%s</section>' % ''.join(x) for x in secs), 'html.parser'))
    # owner 25 Dec 18:47 "place the Lori Woellhaf article last instead of first", "Mihaly Csikszentmihalyi place first in that section" (Flow)
    fl = main.find('h2', id='flow').parent; en = fl.select('.res-entry')
    assert len(en) == 4 and 'Woellhaf' in en[0].h3.get_text() and 'Mihaly' in en[3].h3.get_text()
    fl.h2.insert_after(en[3].extract()); fl.append(en[0].extract())
    # owner 25 Dec 18:46 "the space here looks too large" (under the first entry): the template puts 66 after the first element of a page; here 50, as between the other entries
    main.append(BeautifulSoup('<script id="mm-second-entry-gap"></script>', 'html.parser').script)
    main.find('script', id='mm-second-entry-gap').string = "document.addEventListener('DOMContentLoaded',function(){var h=document.querySelectorAll('main h3.res-src')[1];if(h)h.setAttribute('data-gap','50');});"
    hr = [l['href'] for l in main.find_all('a', href=True)]
    assert not [x for x in hr if 'rhymeandreasonacademy' in x or '_tp=' in x or 'montessoridigital' in x], hr
    # his spacing: blue titles inside an entry 40 below the line above, the first one under a red name keeps the template's 25 (owner 25 Dec 07:40-07:42) - set by the template
    report.append(('settings', 'text area rebuilt from Word in the template\'s entry style: %d lines, %d entries, %d links' % (n, len(main.select('.res-entry')), len(hr)), ''))


CSS = 'html body .hero{background-size:contain !important;background-repeat:no-repeat !important;background-color:#E9E0CE !important}html body main .mm-keep > .mm-tsp{font-size:0 !important}'   # the hero as decided 18 Oct 2026 and as The Three-Hour Cycle (live)
