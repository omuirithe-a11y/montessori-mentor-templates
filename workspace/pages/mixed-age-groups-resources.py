# 2.4.2 Mixed-Age Groups Resources - page settings (2 Jan 2027), Resources template, in the entry style of The Montessori Materials Resources
# Word: Drive 1w4hdVvlmfhBf48qjUHA-gQ7Ne6dqoDqH (97e86295...); PDF 1CgfSTXTQsI0bBUwh8GmZKpFG-j6e6LY7 (852f73bb...)
# Images: three covers of published books, none blurred (pages/mixed-age-groups-resources-noblur.json)
import re, os, sys, runpy
_D = os.path.dirname(os.path.abspath(__file__))
_H = runpy.run_path(os.path.join(_D, 'books-by-montessori.py')); _P = runpy.run_path(os.path.join(_D, 'the-prepared-environment-resources.py'))
_runs, _pieces_html, _esc = _H['_runs'], _H['_pieces_html'], _H['_esc']
_src_html = _P['_src_html']
REDS = _H['REDS']
NO_TOC = True   # Word has no contents list

# typos corrected (owner 27 Oct: correct all typos; listed for him)
TEXT_EDITS = [('fora large', 'for a large'), ('development -the \u201czone', 'development - the \u201czone'), ('conflict\u201d-imply', 'conflict\u201d - imply'),
              ('Lilian G.Katz', 'Lilian G. Katz'), ('Professor Grey', 'Professor Gray'), ('three-part series come from', 'three-part series comes from'),
              ('on mixed-ages, given', 'on mixed ages, given'), ('Colleen Politano:', 'Colleen Politano.'),
              ('classrooms -where', 'classrooms - where'), ('levels- can', 'levels - can'), ('shared it because, ', 'shared it because '),
              ('Hamline University Saint Paul, Minnesota May 2022', 'Hamline University, Saint Paul, Minnesota, May 2022'),
              ('Harvard Education Newsletter', 'Harvard Education Letter'),   # its name on the PDF he links
              ('The Sun newspaper', 'The Sun magazine'),   # thesunmagazine.org
              ('lessons-learned largely in play-are', 'lessons - learned largely in play - are'),   # short dashes only
              ('"family grouping."', '\u201cfamily grouping.\u201d')]
KEEP_SPELLING = ['socialization and education', 'standardized testing', 'summarizes mainstream', 'Children at the Center', 'Social Behavior', 'prosocial behaviors', 'aggressive behavior', 'organizing learning', 'multiage programs', 'Early Learning Center', 'their own behavior']   # quoted words and published titles
DIG = 'https://files.eric.ed.gov/fulltext/ED382411.pdf'
LINKS = {'https://playvolutionhq.com/lilian-g-katz-the-benefits-of-mixed-age-grouping/': DIG,   # Word: "A 6-page digest ... PDF", its link opens a web page with the digest's text: the digest itself, a PDF of 6 pages
         'https://www.thesunmagazine.org/articles/22413-bitter-lessons': 'https://www.thesunmagazine.org/articles/28082-why-schools-don-t-educate'}   # Word's link opens another article of his (Bitter Lessons, December 1993): the speech itself, June 1990
KATZ = 'https://www.google.com/search?q=Lilian+Katz'   # without the tracking codes, as on 2.4.1
GREENS = {55, 124, 147}
NUMS = {3: 1, 15: 2, 27: 3}   # the three texts
TITLES = {3, 15, 27, 57, 61, 79, 83, 88, 92, 96, 99, 127, 130, 132, 134, 136, 141, 142, 148, 152, 155, 158, 161, 164, 167, 170, 172, 175, 178}   # a work's title on its own line
OPENS = {3, 15, 27, 99, 148, 152, 155, 158, 161, 164, 167, 170, 172, 175, 178}   # titles that open an entry (no red name above them)
FLOATS = {7: 'image1', 153: 'image3', 179: 'image4'}   # beside the first line of text, never the title (20 Oct)
GAP = {129: 40, 67: 40, 72: 40, 5: 30, 183: 30, 191: 30, 196: 30}   # the other two newsletters, and short lines Word sets apart as paragraphs


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    import docx
    from docx.oxml.ns import qn
    a = sys.argv; P = docx.Document(a[a.index('--docx') + 1]).paragraphs
    fl = {}
    for f in main.select('figure'):
        k = os.path.splitext(f.find('img')['data-name'])[0]
        if k in FLOATS.values() and k not in fl:
            f = f.extract()
            if f.has_attr('style'): f['style'] = ';'.join(x for x in f['style'].split(';') if x.strip() and not x.strip().startswith('--h:'))
            fl[k] = '<div class="mm-float"><div class="mm-imgs">%s</div></div>' % f
    assert sorted(fl) == sorted(FLOATS.values()), list(fl)
    secs = [[]]; entry = None; lst = []; kind = None
    def close():
        nonlocal entry
        if entry: secs[-1].append('<div class="res-entry">%s</div>' % ''.join(entry))
        entry = None
    def flush():
        nonlocal lst
        if lst: entry.append('<%s>%s</%s>' % (kind, ''.join('<li>%s</li>' % x for x in lst), kind))
        lst = []
    def U(h): return KATZ if h.startswith('https://www.google.com/search') else LINKS.get(h, h)
    def A(h, t, c=''): return '<a%s href="%s" rel="noopener" target="_blank">%s</a>' % (c, _esc(U(h)), t)
    def ws(t): return re.sub(r'\s+', ' ', t).strip()
    n = nt = 0
    for i, p in enumerate(P):
        if i == 0: continue   # the page's title (the hero's)
        pcs = [[x[0].replace('\u00a0', ' ').replace('\u00ad', '-').replace("'", '\u2019')] + list(x[1:]) for x in _runs(p, qn)]
        if not ''.join(x[0] for x in pcs).strip(): continue
        n += 1
        num = p._p.find('.//' + qn('w:numPr')) is not None and i not in NUMS
        if not num: flush()
        # the badges: runs with a link whose words, put together, are "PDF" (Word splits some into P, D, F)
        byh = {}
        for x in pcs:
            if x[3]: byh[x[3]] = byh.get(x[3], '') + x[0].strip()
        pdf = [h for h, t in byh.items() if t in ('PDF', 'PDFPDF')]; body = [x for x in pcs if x[3] not in pdf and x[0] != '\t']   # Black (170): two badges with one address in Word, one here
        assert len(pdf) <= 1, (i, pdf)
        if i in GREENS:
            close(); t = ws(''.join(x[0] for x in pcs)); secs.append(['<h2 class="mm-hc-00B050" id="%s">%s</h2>' % (t.lower(), t)]); continue
        if num:
            kind = 'ol' if i < 100 else 'ul'; lst.append(_pieces_html(pcs).strip()); continue
        first = next(x for x in pcs if x[0].strip())
        if first[1] in REDS:
            close()
            if i == 138: secs[-1].append('<div class="beige-rule mm-org-rule"></div>')   # Word's line above Dennis M. Mulcahy
            t = _src_html(body)
            entry = ['<h3 class="material-name res-src">%s</h3>' % t]; continue
        if i in TITLES:
            nt += 1
            if i in OPENS: close(); secs[-1] += ['<div class="beige-rule mm-org-rule"></div>'] * (i in (15, 27)); entry = []   # dividers before texts 2 and 3: owner 2 Jan 08:41
            hs = {x[3] for x in body if x[3]}; t = _esc(ws(''.join(x[0] for x in body)).rstrip('.')); assert len(hs) <= 1 and not (pdf and hs), i
            if hs: t = A(hs.pop(), t)
            if i in NUMS: t = '<span class="mm-n">%d.</span>%s' % (NUMS[i], t)
            entry.append('<div class="res-item%s"><span class="res-title">%s</span>%s</div>' % (' mm-numt' if i in NUMS else '', t, ''.join(' ' + A(h, 'PDF', ' class="pdf"') for h in pdf))); continue
        if i in FLOATS: entry.append(fl.pop(FLOATS[i]))
        if i == 6: entry.append('<p class="mm-ul"><u>%s</u></p>' % _pieces_html(pcs).strip()); continue   # underlined in Word
        h = re.sub(r'  +', ' ', _pieces_html(body)).strip()
        for u in byh: h = h.replace('href="%s"' % _esc(u), 'href="%s"' % _esc(U(u)))
        if pdf: w = h.rsplit(' ', 1); h = '%s <span class="mm-keep">%s %s</span>' % (w[0], w[1], A(pdf[0], 'PDF', ' class="pdf mm-stack"' if i == 4 else ' class="pdf"'))   # the badge stays with its last word
        if entry is None: secs[-1].append('<p>%s</p>' % h); continue   # the opening sentence
        if i == 129: entry.append('<div class="mm-brk" hidden></div>')   # owner 2 Jan 08:57: 40 above this paragraph; without the break the template keeps long paragraphs at 30
        if h.startswith('\u201cThe primary focus'): entry[-1] = entry[-1][:-4] + ' ' + h + '</p>'; continue   # owner 2 Jan 08:58: one paragraph with the line above
        entry.append('<p class="res-desc"%s>%s</p>' % (' data-gap="%d"' % GAP[i] if i in GAP else '', h))
    flush(); close(); assert nt == len(TITLES) and not fl, (nt, fl)
    main.clear()
    main.append(BeautifulSoup(''.join('<section class="section">%s</section>' % ''.join(x) for x in secs), 'html.parser'))
    # under the first title 22, as under every other; the template puts 66 after the first element of a page (owner 25 Dec 18:46, the same place on 2.3.1)
    main.append(BeautifulSoup('<script id="mm-first-entry-gap"></script>', 'html.parser').script)
    main.find('script', id='mm-first-entry-gap').string = "document.addEventListener('DOMContentLoaded',function(){var h=document.querySelector('main .res-entry > .res-desc');if(h)h.setAttribute('data-gap','22');});"
    hr = [l['href'] for l in main.find_all('a', href=True)]
    assert not [x for x in hr if 'sca_esv' in x or 'bitter-lessons' in x or 'playvolution' in x], hr
    report.append(('settings', 'text area rebuilt from Word in the template\'s entry style: %d lines, %d entries, %d links' % (n, len(main.select('.res-entry')), len(hr)), ''))


CSS = ('@media (min-width:641px){html body main .mm-float .mm-imgs .pim:has(img[src*="001"]){height:180px !important;width:auto !important;top:8px !important}}'   # owner 2 Jan 08:40 "make it 180 high": Katz's cover
       '@media (min-width:641px){html body main a.pdf.mm-stack{margin-left:50px !important}}'   # owner 2 Jan 08:40 "stack those pdfs": the digest's label under the title's
       '@media (min-width:641px){html body main .mm-float .pim:has(img[src*="001"],img[src*="002"]){position:relative;top:4px}}'   # level with its first line's capitals: the template measured the quotation mark
       '@media (min-width:641px){html body main .mm-float .pim{height:120px !important;width:auto !important}}'   # owner 7 Nov: images beside text 120 high, every page
       'html body main .res-item.mm-numt{position:relative;padding-left:30px !important}html body main .mm-numt .mm-n{position:absolute;left:0}')   # numbers at the margin, text 30 from it (20, 22 Oct)
