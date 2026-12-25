# 2.2.4 Anji Play - page settings (25 Dec 2026), Resources template, in the entry style of The Prepared Environment Resources and The Outdoor Environment
# Word: Drive 1nvn2nEU93b8RQ4GRPR-2pZhCcbZZIqCc (53263b1d...); PDF 10FYJSImAFN1pz0jLYqVFQ1lloCNlbX4S (e0cdf67d...)
import re, os, sys, runpy
_H = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'books-by-montessori.py'))
_runs, _pieces_html, _esc, _res_item = _H['_runs'], _H['_pieces_html'], _H['_esc'], _H['_res_item']
BLUES, REDS = _H['BLUES'], _H['REDS']
MASK_WHITE = ['image2.png']   # the drawing of Cheng Xueqin stands on white: the white takes the page colour (his rule)

# typos corrected (owner 27 Oct: correct all typos; listed for him)
TEXT_EDITS = [('kindergartens -and despite initial parental protests- the', 'kindergartens - and despite initial parental protests - the'),
              ('is centered on', 'is centred on'), ('China. Centered on', 'China. Centred on'), ('Children\u2019s Aide Society', 'Children\u2019s Aid Society'), ('[ \u2026]', '[\u2026]'), ('barrels, and tires', 'barrels, and tyres'), ('Chen traveled', 'Chen travelled'),
              ('True Play\u2014play', 'True Play - play'), ('of love\u2014is', 'of love - is'), ('True Play-play', 'True Play - play'), ('of love-is', 'of love - is')]
LINKS = {'https://www.careforkids.com.au/child-care-provider-articles/article/254/anji-play-radical-joy-in-early-childhood-education': 'https://www.careforkids.co.nz/child-care-provider-articles/article/263/anji-play-radical-joy-in-early-childhood-education',   # gone: the address now opens the site's general articles page (25 Dec, built-in browser); the same article on Care For Kids' New Zealand site
         'v': 'https://www.erikson.edu/early-math-collaborative/idea/the-five-principles-of-anji-play/'}   # Word's link is the letter "v"; the article itself, by Jie-Qi Chen, on the Erikson Institute's site

HEADS = {28, 56, 71}                      # Word's red headings
QUOTES = {3: None, 33: 34, 37: 38, 42: 43, 46: 47, 50: 51}   # quotation: the paragraph that names its author (3: in the same paragraph)
BOLDS = {62, 64, 66, 68}                  # bold black titles, each with its PDF
LONE = {8, 16, 21, 23, 25, 27, 75, 85, 87, 88, 89, 90, 91, 92}      # lines that stand on their own in Word


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    import docx
    from docx.oxml.ns import qn
    a = sys.argv; P = docx.Document(a[a.index('--docx') + 1]).paragraphs
    fl = [x.extract() for x in main.select('div.mm-float')]; assert len(fl) == 1, len(fl)
    for e in [fl[0]] + fl[0].find_all(True):
        if e.has_attr('data-side'): del e['data-side']
    for f in fl[0].find_all('figure', style=True):
        f['style'] = ';'.join(x for x in f['style'].split(';') if x.strip() and not x.strip().startswith('--h:'))
    secs = [[]]; entry = None
    def close():
        nonlocal entry
        if entry: secs[-1].append('<div class="res-entry">%s</div>' % ''.join(entry))
        entry = None
    def text(p): return re.sub(r'\s+', ' ', ''.join(x[0] for x in _runs(p, qn))).strip()
    def badge(pcs):
        h = {x[3] for x in pcs if x[3]}; assert len(h) == 1
        return '<a class="pdf" href="%s" rel="noopener" target="_blank">PDF</a>' % _esc(h.pop())
    skip = {0} | {v for v in QUOTES.values() if v}
    for i, p in enumerate(P):
        if i in skip: continue
        pcs = _runs(p, qn); txt = ''.join(x[0] for x in pcs).strip()
        if not txt: continue
        if i in HEADS:
            close(); t = text(p); sl = re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-')
            h = {x[3] for x in pcs if x[3]}
            inner = '<a href="%s" rel="noopener" target="_blank"><span class="mm-hc-EE0000">%s</span></a>' % (_esc(h.pop()), _esc(t)) if h else _esc(t)
            secs.append(['<h2 class="mm-hc-EE0000" id="%s">%s</h2>' % (sl, inner)]); continue
        if i in QUOTES:
            close(); j = QUOTES[i]
            if j is None: q, c = text(p).rsplit(' - ', 1)
            else: q, c = text(p), text(P[j]).lstrip('- ').strip()
            secs[-1].append('<blockquote class="pullquote"><p>%s</p><cite>- %s</cite></blockquote>' % (_esc(q), _esc(c))); continue
        if i in BOLDS:
            close(); t = re.sub(r'\s*PDF$', '', text(p)); w = t.rsplit(' ', 1)
            entry = ['<p class="res-desc"><strong>%s</strong> <span class="mm-keep"><strong>%s</strong><span class="mm-tsp"> </span>%s</span></p>' % (_esc(w[0]), _esc(w[1]), badge(pcs))]; continue
        first = next(x for x in pcs if x[0].strip())
        if 76 <= i <= 84:   # a presentation: its title (a link), a line break, its speaker
            close(); k = next(n for n, x in enumerate(pcs) if '\n' in x[0]); hd = [x for x in pcs if x[3]]
            t = re.sub(r'\s+', ' ', ''.join(x[0] for x in hd)).strip(); sp = re.sub(r'\s+', ' ', ''.join(x[0] for x in pcs if not x[3])).strip()
            entry = ['<div class="res-item"><span class="res-title"><a href="%s" rel="noopener" target="_blank">%s</a></span></div>' % (_esc(hd[0][3]), _esc(t)), '<p class="res-desc">%s</p>' % _esc(sp)]; continue
        title = i == 13 or (i not in LONE and first[1] in BLUES)
        if title:
            close()
            h = {x[3] for x in pcs if x[3]}; t = text(p)
            if t.endswith('PDF'):
                t = re.sub(r'\s*PDF$', '', t); entry = ['<div class="res-item"><span class="res-title">%s</span> %s</div>' % (_esc(t), badge(pcs))]
            elif h: entry = ['<div class="res-item"><span class="res-title"><a href="%s" rel="noopener" target="_blank">%s</a></span></div>' % (_esc(h.pop()), _esc(t))]
            else: entry = ['<div class="res-item"><span class="res-title">%s</span></div>' % _esc(t)]
            continue
        if i in (1, 2): secs[-1].append('<p>%s</p>' % _pieces_html(pcs).strip()); continue   # the introduction: paragraphs, as in Word
        if i in LONE: close()
        if entry is None: entry = []
        if i == 30: entry.append(str(fl[0]))   # Word and the PDF: the drawing beside the first lines of "Overview"
        h = _pieces_html([x for x in pcs if x[0] != '\t'])
        if i == 73:   # owner 25 Dec 09:29 "yes" to linking the word "bibliography" to the Anji Play website's Research page
            assert h.count('bibliography') == 1; h = h.replace('bibliography', '<a href="https://www.anjiplay.co/research" rel="noopener" target="_blank">bibliography</a>')
        if i == 14: h = re.sub(r'blog,\s*$', 'blog.', h.rstrip()); assert h.endswith('blog.')   # typo: the sentence ends in a comma
        h = h.replace('\u2019</a>', '</a>\u2019')   # the closing quotation mark stands outside the link, like the opening one
        entry.append('<p class="res-desc">%s</p>' % h.strip())
    close(); main.clear()
    main.append(BeautifulSoup(''.join('<section class="section">%s</section>' % ''.join(x) for x in secs), 'html.parser'))
    # a blue title inside a line: a word at a time, so the line can break between them; its comma stays with its last word (as on The Prepared Environment Resources)
    for sp in main.select('p span.mm-blue'):
        w = sp.get_text().split(' '); nx = sp.next_sibling
        from bs4 import NavigableString
        while nx is not None and not isinstance(nx, NavigableString) and nx.get_text().strip() == ',': nx.replace_with(NavigableString(',')); nx = sp.next_sibling
        for k, x in enumerate(w):
            if k: sp.insert_before(NavigableString(' '))
            n = BeautifulSoup('<span class="mm-blue"></span>', 'html.parser').span; n.string = x
            if k == len(w) - 1 and isinstance(nx, NavigableString) and nx[:1] == ',':
                kp = BeautifulSoup('<span class="mm-keep"></span>', 'html.parser').span; kp.append(n); kp.append(NavigableString(',')); nx.replace_with(NavigableString(nx[1:])); n = kp
            sp.insert_before(n)
        sp.decompose()
    n = 0
    for l in main.find_all('a', href=True):
        if l['href'] in LINKS: l['href'] = LINKS[l['href']]; n += 1
    assert n == 2, ('links', n)
    # his spacing (letters to letters): 40 above every blue title but the first under a red heading; quotations 40 above and below; lines of one entry 25
    for e in main.select('.res-entry'):
        k = next(c for c in e.children if getattr(c, 'name', None)); pv = e.find_previous_sibling()
        if pv is not None and pv.name != 'h2' : k['data-gap'] = '40'
    for q in main.select('blockquote'): q['data-gap'] = '40'
    x = [p for p in main.select('p.res-desc') if p.get_text().strip() == 'Source']; assert len(x) == 1; x[0]['data-gap'] = '25'
    # owner 25 Dec 09:31 "add a divider after the table of contents", "and add one above Anji Play - The Child's Right to Play": the template's beige line
    def _rule(): return BeautifulSoup('<div class="beige-rule mm-org-rule"></div>', 'html.parser').div
    main.find('section').insert(0, _rule())
    x = [e for e in main.select('.res-entry') if e.get_text().strip().startswith('Anji Play - The Child')]; assert len(x) == 1
    del x[0].find('div', class_='res-item')['data-gap']; x[0].insert_before(_rule())
    report.append(('settings', 'beige line above "About Anji Play" left out', 'owner 12 Nov: no beige lines directly above red headings'))
    report.append(('settings', 'text area rebuilt from Word in the template\'s entry style: %d entries, %d quotations' % (len(main.select('.res-entry')), len(main.select('blockquote'))), ''))


CSS = ('@media (min-width:641px){html body main .mm-float .pim{height:120px !important;width:auto !important}}'   # owner 7 Nov: images beside text 120 high, every page
       '@media (min-width:641px){html body .toc .toc-grid.mm-toc3{grid-template-columns:1fr !important;row-gap:0 !important}}'
       'html body main .mm-keep > .mm-tsp{font-size:0 !important}'
       # owner 25 Dec 09:31-09:32 "add a red line here", "and here", "and here": About Anji Play, Additional Resources, Research - the template's 2 px section line in the red of the heading, 16 below the letters (his figure for red lines)
       'html body main .section h2.mm-hc-EE0000{border-bottom:2px solid currentColor !important;padding-bottom:11.4px !important}')   # three contents entries in one column, as he asked on The Prepared Environment Resources (24 Dec 18:38)
