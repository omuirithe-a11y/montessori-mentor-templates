# 2.2.1 The Prepared Environment Resources - page settings (24 Dec 2026), made from English Resources 7's (the same Resources-template entry style)
# Word: Drive 1CbREEfJOFbGdBiYdluuwPOP_uQplh5Kh (40177091...); PDF 13mIzN0MuJiDIXTl5YvwVn6gKR7I78Arw (9541d3b1...)
# Images: none blurred (owner 24 Dec 15:46, pages/the-prepared-environment-resources-noblur.json).
import re, os, sys, runpy

_H = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'books-by-montessori.py'))
_runs, _pieces_html, _esc, _res_item = _H['_runs'], _H['_pieces_html'], _H['_esc'], _H['_res_item']
BLUES, REDS = _H['BLUES'], _H['REDS']
GREENS = ('00B050',)

# Word and the PDF have a contents list (Word paragraphs 0-11, ending with a line picture): the template's own contents box
# ("Table of contents", owner preference) lists the green headings; Word's copy of the list is not repeated in the text.
TOC_END = 4   # Word paragraphs 0-4: the title (the hero's), Word's contents list of three green headings, a blank line; the template's contents box lists the headings
# typos corrected (owner 27 Oct: correct all typos; listed for him)
TEXT_EDITS = [('End of Her Lifet', 'End of Her Life'), ('Montessori\u2019 created', 'Montessori created'), ('Part II was about', 'Part II about'),
              ('PDF\u2019s', 'PDFs'), ('education -as described', 'education - as described'), ('of her life- in', 'of her life - in'), ('free - dom', 'freedom'), ('selfcontrol', 'self-control'), ('building at was designed', 'building was designed'),
              ('Achitecture', 'Architecture'), ('Selda Ala,', 'Selda Al,'), ('bythe University', 'by the University'), ('\u00abMontessori Architecture', '\u201cMontessori Architecture'),
              ('Provides a detailed rubric', 'NCMPS also provide a detailed rubric'),   # owner 24 Dec 18:14
              ('for Schools.\u2019', 'for Schools\u201d.\u2019'), ('child-centered environments', 'child-centred environments'), ('cozy corners', 'cosy corners')]
KEEP_SPELLING = ['is organized intentionally', 'diploma programs', 'firm specializing', 'and Organizing the']   # quoted words and a published title
LINKS = {'Free%20Tools%20for%20Montessori%20Practitioners': 'https://montessori-action.org/free-tools',   # Word's link is not an address; PMAI's own page of that name
         'pdf.sciencedirectassets.com': 'https://www.sciencedirect.com/science/article/pii/S1877042812015224',   # Word's link is a five-minute download address, expired; the same article's page (its number S1877042812015224 is in Word's link)
         'researchgate.net/profile/Benjamin-Staehli': 'https://www.researchgate.net/publication/327605241_Montessori_Architectural_Patterns'}   # without the expired visitor code


def _share(pcs, cols):
    tot = sum(len(t.strip()) for t, c, it, h, s in pcs if t not in ('\t', '\n'))
    hit = sum(len(t.strip()) for t, c, it, h, s in pcs if t not in ('\t', '\n') and c in cols)
    return hit / tot if tot else 0


def _word():
    import docx
    from docx.oxml.ns import qn
    a = sys.argv; f = a[a.index('--docx') + 1]
    return docx.Document(f), qn


from bs4 import NavigableString
def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    D, qn = _word()
    import io
    W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'
    rel = {r.rId: r for r in D.part.rels.values() if 'image' in r.reltype}

    def kind_of_images(p):
        ids = [x for x in re.findall(r'r:(?:embed|id)="(rId\d+)"', p._p.xml) if x in rel]
        lines = photos = 0
        for x in ids:
            from PIL import Image
            Image.MAX_IMAGE_PIXELS = None
            try:
                w, h = Image.open(io.BytesIO(rel[x].target_part.blob)).size
            except Exception:
                w, h = 1000, 1000
            if h <= 4 and w >= 300: lines += 1
            else: photos += 1
        return lines, photos

    # the two plant charts beside the list (the converter's pdf-set, which has no Resources style): one float of two, as on English Resources 3
    for _ps in main.select('div.pdf-set'):
        _fl = BeautifulSoup('<div class="mm-float"><div class="mm-imgs"></div></div>', 'html.parser').div
        for _f in _ps.find_all('figure'): _fl.select_one('.mm-imgs').append(_f.extract())
        _ps.replace_with(_fl); report.append(('settings', 'two images beside text made one float', ''))
    floats = [x.extract() for x in main.select('div.mm-float')]
    rows = [x.extract() for x in main.select('div.mm-row')]
    for f in floats:
        for e in [f] + f.find_all(True):
            if e.has_attr('data-side'): del e['data-side']   # the template does not read it (code check)
    for f in floats + rows:
        for fig in f.find_all('figure', style=True):   # --h is not read by the template (--hp is)
            fig['style'] = ';'.join(x for x in fig['style'].split(';') if x.strip() and not x.strip().startswith('--h:'))
    report.append(('settings', 'images from the converter kept: %d beside text, %d rows' % (len(floats), len(rows)), ''))
    fi = ri = 0

    out = []; entry = None   # entry: list of html parts of the open res-entry

    def close():
        nonlocal entry
        if entry is not None: out.append('<div class="res-entry">%s</div>' % ''.join(entry)); entry = None

    def add(h):
        (entry if entry is not None else out).append(h)

    paras = D.paragraphs
    in_list = []
    pending_rule = False
    pend_badges = None
    blank = False   # an empty Word paragraph just before (2 Nov review: Word's blank line between entries starts a new entry)
    for i, p in enumerate(paras):
        if i <= TOC_END: continue   # Word's contents list and its line (the template's contents box lists the headings)
        if pending_rule:   # a line picture inside the text paragraph before (Word 92, after "The Little List"): the line after that paragraph
            close(); out.append('<div class="beige-rule mm-org-rule"></div>'); pending_rule = False
        pcs = _runs(p, qn)
        raw_txt = ''.join(x[0] for x in pcs); txt = raw_txt.strip()
        lines, photos = kind_of_images(p)
        num = p._p.find('.//' + qn('w:numPr')) is not None
        if in_list and not num:
            add('<ol>%s</ol>' % ''.join('<li>%s</li>' % x for x in in_list)); in_list = []
        # 24 Dec: Word's own places for the images: the book cover beside its paragraph (84), the two plant charts beside the list (126),
        # the schools in rows of four under their two names (134, 141, 148) and Fuji's five (151; Word splits its images over 151 and 152)
        if i == 84 or i == 126:
            add(str(floats[fi])); fi += 1; report.append(('settings', 'image(s) beside text placed at Word paragraph %d' % i, ''))
        if i in (134, 141, 148, 151):
            close(); caps = [[]]
            for x in pcs:
                if x[0] == '\t' or (x[0].startswith('\t') and not x[0].strip()):
                    if caps[-1]: caps.append([])
                elif x[0].strip() or caps[-1]: caps[-1].append(x)
            caps = [c for c in caps if ''.join(y[0] for y in c).strip()]
            def cap(c):
                t = re.sub(r'\s+', ' ', ''.join(y[0] for y in c)).strip(); k = t.index(',')
                return '<b class="mm-blue">%s</b>%s' % (_esc(t[:k + 1]), _esc(t[k + 1:]))   # the school's name blue, its place in the text colour, as Word
            assert len(caps) == (1 if i == 151 else 2), (i, caps)
            h = '<p class="mm-twocap">%s</p>' % ' '.join('<span>%s</span>' % cap(c) for c in caps) if len(caps) == 2 else '<p class="centred">%s</p>' % cap(caps[0])
            rows[ri]['data-above'] = '20'   # owner 12 Nov, The Prepared Environment: 20 under the names over a row (Before/After)
            if i != 134: h = h.replace('<p class', '<p class', 1)   # owner 11 Nov: 40 below image rows, every page
            out.append(h + str(rows[ri])); ri += 1; blank = True; continue
        if photos and not txt: continue
        if lines and not txt:
            close(); out.append('<div class="beige-rule mm-org-rule"></div>'); blank = False; continue
        if not txt:
            blank = True; continue
        was_blank, blank = blank, False
        pb, pend_badges = pend_badges, None   # a name line's badge waiting for the line straight below (owner 2 Nov 16:06)
        if lines and not photos: pending_rule = True
        if num:
            in_list.append(_pieces_html(pcs).replace('<span class="mm-blue">', '').replace('</span>', '')); continue
        green, red, blue = _share(pcs, GREENS), _share(pcs, REDS), _share(pcs, BLUES)
        first = next((x for x in pcs if x[0].strip()), None)
        if green > 0.6:
            close()
            if out and 'beige-rule' in out[-1]:   # owner 2 Nov 15:54 (queued 15:53): "Remove all dividers above these headings" (green headings)
                out.pop(); report.append(('settings', 'beige line above a green heading left out (owner 2 Nov 15:54)', txt))
            out.append('<h2 class="mm-hc-00B050">%s</h2>' % _strip_col(_pieces_html(pcs))); continue   # spacing above: the template (owner 2 Nov 16:08 "On all pages and in the template")
        if red > 0.5 or (first is not None and first[1] in REDS and red > 0.3):
            close(); entry = []
            body, badges = _split_badges(pcs)
            entry.append('<h3 class="material-name res-src">%s%s</h3>' % (_src_html(body), ''.join(' ' + b for b in badges)))
            # owner 2 Nov 16:06 (queued): "Place the PDF on the same line as the title it refers to, not on the line with the author" - a badge on
            # the name line moves to the blue title straight below it (if the next line is not a blue title, it stays on the name line)
            pend_badges = (len(entry) - 1, _src_html(body), badges) if badges else None
            continue
        if '\t' in txt and first is not None and first[1] in BLUES and not first[3] and _plain(pcs).split('\t')[0].strip() and 'PDF' not in _plain(pcs).split('\t', 1)[1]:
            lab, rest = _split_tab(pcs)   # a blue label, a tab, then its text (Learning to Read ...)
            add('<p class="mm-hanglab"><span class="mm-lab"><span class="mm-blue">%s</span> </span>%s</p>' % (_strip_col(_pieces_html(lab)), _pieces_html(rest)))
            continue
        if pb is not None:
            k, nm, bd = pb
            if blue > 0.5 and 'PDF' not in _plain(pcs):
                entry[k] = '<h3 class="material-name res-src">%s</h3>' % nm
                item = re.sub(r'<span class="res-title"><em>(.*?)</em></span>', r'<span class="res-title">\1</span>', _res_item(pcs), count=1)
                assert item.endswith('</div>'), item[-40:]
                add(item[:-6] + ''.join(' ' + x for x in bd) + '</div>'); report.append(('settings', 'PDF badge moved to the title below its name (owner 2 Nov 16:06)', txt[:40])); continue
        if raw_txt.startswith('\n'):   # Word 101 opens with a line break, its blank line before the title
            was_blank = True
            while pcs and not pcs[0][0].strip(): pcs = pcs[1:]
            pcs = [(pcs[0][0].lstrip(),) + tuple(pcs[0][1:])] + list(pcs[1:])
        if entry is None and first is not None and first[1] in BLUES: entry = []   # a line that opens with a blue title opens an entry
        _only = {x[3] for x in pcs if x[0].strip()}
        if i == 153:   # a line that is only a link, after the schools' images: a title line, as under a red name (owner 2 Nov 18:07)
            assert len(_only) == 1 and None not in _only
            close(); entry = ['<div class="res-item"><span class="res-title">%s</span></div>' % _pieces_html(pcs)]; continue
        _rest = ''.join(x[0] for x in pcs if x[1] not in BLUES and x[0].strip() != 'PDF' and not (x[3] and x[0].strip() in 'PDF'))
        if blue > 0.5 and re.search(r'[A-Za-z]{2}', _rest):   # "Top 10 Houseplants, from ...": a sentence line, its title blue, as Word (a title line would set ", from" 24 off)
            if was_blank: close(); entry = []
            blue = 0
        if blue > 0.5 and (was_blank or entry is None):
            close(); entry = []
        if blue > 0.5:
            add(re.sub(r'<span class="res-title"><em>(.*?)</em></span>', r'<span class="res-title">\1</span>', _res_item(pcs), count=1)); continue   # titles upright, as Word (8.1's were italic)
        if p.runs and all((r.font.underline or not r.text.strip()) for r in p.runs) and not any(x[3] for x in pcs):
            add('<p class="mm-ul"><u>%s</u></p>' % _pieces_html(pcs)); continue   # the <u> as the converter writes it (build_page.py 20 Oct rule); the template underlines nothing by class
        if was_blank and entry is not None:
            # a plain line after Word's blank line inside an open entry ("Montessori Education", "Society of Antiquaries of London",
            # "They also have a selection ..."): an entry of its own, as Word and the PDF space it (2 Nov build 6 review, items 19 and NEW 3)
            close(); entry = []; report.append(('settings', 'a new entry after Word\'s blank line', txt[:40]))
        cls = ' class="res-desc"' if entry is not None else ''
        add('<p%s>%s</p>' % (cls, _tabbed(pcs)))
    if in_list: add('<ol>%s</ol>' % ''.join('<li>%s</li>' % x for x in in_list))
    close()
    if pending_rule: out.append('<div class="beige-rule mm-org-rule"></div>')
    assert fi == len(floats) and ri == len(rows), (fi, len(floats), ri, len(rows))
    main.clear()
    main.append(BeautifulSoup('<section class="section">%s</section>' % ''.join(out), 'html.parser'))

    # 8.4 build 9 review A1: each green heading opens a section of its own (as the converter's pages and 8.1), so the template's
    # heading rules (first entry 25 px below the heading; 51 px above a heading with no beige line above) apply to every heading alike
    _sec = main.find('section', class_='section'); _cur = _sec
    for _h in list(_sec.find_all('h2', recursive=False)):
        if _h.previous_sibling is None: continue
        _new = BeautifulSoup('<section class="section"></section>', 'html.parser').section
        _cur.insert_after(_new); _cur = _new
        _x = _h
        while _x is not None:
            _n = _x.next_sibling
            if _x is not _h and getattr(_x, 'name', None) == 'h2': break
            _new.append(_x.extract()); _x = _n
    for a in main.find_all('a'):
        if re.sub(r'\s+', ' ', a.get_text()).strip() == 'PDF' and 'pdf' not in (a.get('class') or []): a['class'] = (a.get('class') or []) + ['pdf']
    from bs4 import NavigableString
    # blue words inside a line (span.mm-blue, inline-block in the template): a space at either end of the span is lost on screen, so
    # it stands outside the span ("Albums (teacher's guides)", 8.4 first-build fault 6); Word's "theDevelopmental" gets its space (typo)
    for sp in main.select('span.mm-blue'):
        t = sp.string
        if t is None: continue
        if t != t.lstrip():
            sp.string = t.lstrip(); sp.insert_before(NavigableString(' '))
        if sp.string != sp.string.rstrip():
            sp.string = sp.string.rstrip(); sp.insert_after(NavigableString(' '))
        pv = sp.previous_sibling
        if isinstance(pv, NavigableString) and pv.endswith('the') and sp.get_text().startswith('Developmental'):
            pv.replace_with(NavigableString(pv + ' '))
    for a in main.select('p a.pdf'):   # a badge in running text keeps to the word before it (2 Nov build 6 review, NEW 5: "Lower Elementary" / PDF at 390;
        pv = a.previous_sibling       # no space character holds an inline-block badge: the Resources template's span.mm-keep, owner's agreement 2 Nov)
        if isinstance(pv, NavigableString) and pv.strip():
            lsp = pv.previous_sibling
            tab_unit = getattr(lsp, 'name', None) == 'span' and 'mm-lsp' in (lsp.get('class') or [])
            txt = str(pv).rstrip(); k = 0 if tab_unit else txt.rfind(' ') + 1   # a label after a tab ("Lower Elementary PDF") is kept whole (8.3 build 12 review, fault 7)
            keep = BeautifulSoup('<span class="mm-keep"></span>', 'html.parser').span
            pv.replace_with(NavigableString(txt[:k])); a.insert_before(keep); keep.append(NavigableString(txt[k:] + ' ')); keep.append(a.extract())
    # the green headings get ids, so the template's contents box lists them (8.4 build 2 review N1: the box was empty and hidden)
    seen = set()
    for h in main.select('h2'):
        sl = re.sub(r'[^a-z0-9]+', '-', h.get_text().lower()).strip('-')
        while sl in seen: sl += '-2'
        seen.add(sl); h['id'] = sl
    # "Scale": Word colours "Scal" blue and "e" black (a colour slip); the whole word blue, so it cannot break between the two (N2)
    for sp in main.select('span.mm-blue'):
        nx = sp.next_sibling
        if sp.string and sp.string.endswith('Scal') and isinstance(nx, NavigableString) and nx.startswith('e'):
            sp.string = sp.string + 'e'; nx.replace_with(NavigableString(nx[1:]))
    # 8.4 build 7 review 3, 4: a lone punctuation mark Word colours red or blue inside black text (the comma after "Montessori Glossary
    # Community Project", the opening quote mark of the Greenspring quotation) is a colour slip: shown in the text colour, as "Scale" (N2)
    for sp in main.select('p span.mm-blue, p span[class^="mm-hc-"]'):
        if re.fullmatch(r'[\s,.;:‘’“”\'"()!?-]+', sp.get_text() or ''): sp.unwrap()
    # 8.4 build 7 review 5: a blue phrase of several words (span.mm-blue, inline-block in the template) cannot break, so the line
    # before it is stretched or left short ("Developmental Environment Rating Scale"): each word its own blue span, the spaces between them
    for sp in main.select('p span.mm-blue'):
        w = (sp.string or '').split(' ')
        if sp.string is None or len(w) < 2: continue
        for k_, x in enumerate(w):
            if k_: sp.insert_before(NavigableString(' '))
            n = BeautifulSoup('<span class="mm-blue"></span>', 'html.parser').span; n.string = x; sp.insert_before(n)
        sp.decompose()
    # 24 Dec looked at (390): a comma after a blue word stood at the start of the next line ("... Indoor Air / , by"): kept with its word (span.mm-keep)
    for sp in main.select('p span.mm-blue'):
        nx = sp.next_sibling
        if isinstance(nx, NavigableString) and nx[:1] in (',', '.', ';', ':'):
            n = BeautifulSoup('<span class="mm-keep"></span>', 'html.parser').span; sp.insert_before(n)
            n.append(sp.extract()); n.append(NavigableString(nx[0])); nx.replace_with(NavigableString(nx[1:]))
    # 8.4 build 7 review 7: an age range ("6 - 12") is not split across two lines: the template's span.mm-keep (nowrap)
    for tn in list(main.find_all(string=re.compile(r'\d+ - \d+'))):
        if tn.find_parent(['a', 'h2', 'h3']) is not None or tn.find_parent('span', class_='mm-keep') is not None: continue
        parts = re.split(r'(\d+ - \d+)', str(tn)); new_ = []
        for k_, x in enumerate(parts):
            if k_ % 2: n = BeautifulSoup('<span class="mm-keep"></span>', 'html.parser').span; n.string = x; new_.append(n)
            elif x: new_.append(NavigableString(x))
        for x in new_: tn.insert_before(x)
        tn.extract()
    report.append(('settings', 'contents box: the green headings, with ids', str(len(seen))))

    # owner 2 Nov 18:07 (question 1 of 4, her screenshot of "Building Effective Teacher Mentoring Communities"): a line that is only a link,
    # straight under a red name, is a blue title line (div.res-item > span.res-title), spaced as every other title
    for _h in main.select('h3.res-src'):
        _p = _h.find_next_sibling()
        if _p is None or _p.name != 'p': continue
        _k = [c for c in _p.contents if not (isinstance(c, str) and not c.strip())]
        if not _k or getattr(_k[0], 'name', None) != 'a' or 'pdf' in (_k[0].get('class') or []): continue
        if not all(getattr(c, 'name', None) == 'span' and 'mm-blue' in (c.get('class') or []) for c in _k[1:]): continue
        _it = BeautifulSoup('<div class="res-item"><span class="res-title"></span></div>', 'html.parser').div
        _t = _it.span
        for c in list(_p.contents): _t.append(c.extract())
        _p.replace_with(_it); report.append(('settings', 'link line under a red name as a title line (owner 2 Nov 18:07)', _t.get_text()[:40]))
    # 4 Nov 11:16 (owner "Yes change the template now and in GitHub"): now a Resources template rule (mm-kind-gaps-js); no page setting
    # 4 Nov 11:16 (owner "Yes change the template now and in GitHub"): now a Resources template rule (mm-kind-gaps-js); no page setting
    _nl = 0
    for _a in main.find_all('a', href=True):
        for _k, _v in LINKS.items():
            if _k in _a['href']: _a['href'] = _v; _nl += 1
    assert _nl == 3, ('links', _nl)
    # agent review 24 Dec: at 641-719 the second badge under "Center for Guided Montessori Studies" was pushed to an empty line by the shared
    # column; Word sets each PDF straight after its own title: the last word and its badge kept together, 24 apart (as English Resources 1)
    _h = [h for h in main.find_all('h3') if 'Center for Guided' in h.get_text()]; assert len(_h) == 1
    _n = 0
    for _it in _h[0].parent.select('div.res-item'):
        _t = _it.find('span', class_='res-title'); _a = _it.find('a', class_='pdf')
        if _t is None or _a is None: continue
        _x = _t.get_text().strip(); _j = _x.rfind(' '); _t.string = _x[:_j + 1]
        _k = BeautifulSoup('<span class="mm-keep">%s<span class="mm-tsp"> </span></span>' % _x[_j + 1:], 'html.parser').span
        _t.append(_k); _k.append(_a.extract()); _n += 1
        for _w in list(_t.next_siblings): _w.extract()
    assert _n == 2, _n
    # Maria Montessori's words, indented and italic in Word: the template's quotation, with its source line
    _q = [p for p in main.find_all('p') if 'It is the tendency of the child' in p.get_text()]; assert len(_q) == 1
    _q = _q[0]; _c = _q.find_next_sibling('p'); assert 'Spontaneous Activity' in _c.get_text()
    _b = BeautifulSoup('<blockquote class="pullquote"><p></p><cite></cite></blockquote>', 'html.parser').blockquote
    _b.p.string = _q.get_text().strip(); _b.cite.string = _c.get_text().strip()
    _e = _q.find_parent('div', class_='res-entry'); _c.extract(); _q.extract()
    if _e.get_text().strip(): _e.insert_after(_b)
    else: _e.replace_with(_b)
    report.append(('settings', 'text area rebuilt from Word in the template\'s entry style (as 8.1 and Culture Resources): %d entries' % len(main.select('div.res-entry')), ''))


def _plain(pcs): return ''.join(x[0] for x in pcs)


def _tabbed(pcs):
    # Word tabs in an ordinary paragraph: the template's 24 px spacer (span.mm-lsp), so linked words on either side of a tab
    # do not run together ("2 to 4 4 to 6") and the groups after "lists for:" stay apart (fault list 22, 23, 37)
    parts = []; cur = []
    for x in pcs:
        if x[0] == '\t':
            parts.append(cur); cur = []
        else: cur.append(x)
    parts.append(cur)
    # 2 Nov build 6 review (NEW 5, NEW 6): a PDF link after a tab is the badge of the words before it - joined to them by a narrow
    # no-break space (U+202F: the build turns U+00A0 into a plain space), as a title and its badge are (the badge's own 24 px margin is the gap), so the badge never starts a line
    # away from its words at 390 and is not 48 px from them on computers
    hs = []
    for c in parts:
        h = _pieces_html(c)
        if not h.strip(): continue
        if hs and ''.join(x[0] for x in c).strip() == 'PDF' and all(x[3] for x in c if x[0].strip()):
            hs[-1] = hs[-1].rstrip() + '\u202f' + h; continue
        hs.append(h)
    return '<span class="mm-lsp"> </span>'.join(hs) if len(parts) > 1 else _pieces_html(parts[0])


def _strip_col(h): return re.sub(r'<span class="(mm-blue|mm-hc-EE0000)">(.*?)</span>', r'\2', h)


def _split_badges(pcs):
    body = []; badges = []; i = 0
    while i < len(pcs):
        t, c, it, href, sup = pcs[i]
        if href:
            j = i; acc = ''
            while j < len(pcs) and pcs[j][3] == href: acc += pcs[j][0]; j += 1
            if acc.strip() == 'PDF':
                badges.append('<a class="pdf" href="%s" rel="noopener" target="_blank">PDF</a>' % _esc(href)); i = j; continue
        if t == '\t':
            if body and body[-1][0] != '\t' and body[-1][0].strip() == '' : body.pop()   # 8.4 build 7 review 1: a space before the tab (NAMTA, MPPI) gives way to it
            if body and body[-1][0][-1:] == ' ': body[-1] = (body[-1][0].rstrip(),) + tuple(body[-1][1:])   # "Action " (PMAI): no space as well as the spacer
            if body and body[-1][0] != '\t': body.append(('\t',) + tuple(pcs[i][1:]))   # kept as a tab: the 24 px spacer before the short name (owner 2 Nov 16:24)
            i += 1; continue
        body.append(pcs[i]); i += 1
    while body and body[-1][0] in ('\t', ' '): body.pop()   # no spacer at the end of a name line
    return body, badges


def _split_tab(pcs):
    lab = []; rest = []; seen = False
    for x in pcs:
        if x[0] == '\t': seen = True; continue
        (rest if seen else lab).append(x)
    return lab, rest


def _src_html(pcs):
    # a red source line in Word's own colours (2 Nov reviews: 8.3 NEW 4 the TES/NATE "/", 8.4 N5 the abbreviation links, N6 "(AMI)"):
    # red words and red links are red (the template's source-line colour); a link Word leaves in its link colour is a link
    # (a.mm-link); words Word sets black are black (span.mm-ink) - classes of the Resources Code Template (owner's agreement 2 Nov)
    html = []; i = 0
    while i < len(pcs):
        t, col, it, href, sup = pcs[i]
        if href:
            txt = ''; j = i; cols = set()
            while j < len(pcs) and pcs[j][3] == href:
                txt += pcs[j][0]
                if pcs[j][0].strip(): cols.add(pcs[j][1])
                j += 1
            core = txt.strip(); lead = ' ' if txt[:1].isspace() else ''; tail = ' ' if txt[-1:].isspace() and len(txt) > 1 else ''
            cls = ' class="pdf"' if core == 'PDF' else ('' if cols & set(REDS) else ' class="mm-link"')
            html.append('%s<a%s href="%s" rel="noopener" target="_blank">%s</a>%s' % (lead, cls, _esc(href), _esc(core), tail)); i = j; continue
        if t == '\t':   # 8.4 build 9 review A2: the spacer kept with the word before it (span.mm-keep), so a short name that wraps starts at the margin
            prev = html[-1] if html else ''
            mt = re.search(r'(\S+)$', prev)
            if mt and not prev.endswith('>'):
                html[-1] = prev[:mt.start()] + '<span class="mm-keep">' + mt.group(1) + '<span class="mm-lsp"> </span></span>'
            else: html.append('<span class="mm-lsp"> </span>')
            i += 1; continue   # owner 2 Nov 16:24 (queued): "a clear separation between the organisations and their acronym" - the template's 24 px space
        if t == '\n': html.append(' '); i += 1; continue
        txt = t; j = i + 1
        while j < len(pcs) and not pcs[j][3] and pcs[j][0] not in ('\t', '\n') and pcs[j][1] == col: txt += pcs[j][0]; j += 1
        core = txt.strip(); lead = txt[:len(txt) - len(txt.lstrip())]; tail = txt[len(txt.rstrip()):]
        if not core: html.append(' ' if txt else ''); i = j; continue
        h = _esc(core)
        if col == '000000': h = '<span class="mm-ink">%s</span>' % h
        html.append((' ' if lead else '') + h + (' ' if tail else '')); i = j
    return re.sub(r' {2,}', ' ', ''.join(html)).strip()



# 21 Dec 2026, preview b3 measured: the Resources template spaces entries only where an entry opens with a red name (h3: 29.55 after a
# paragraph, as English Resources 1 shows - 29 from the text above to the name). Here every entry opens with a blue title, which got no gap
# (9), and the second entry's quotation was pushed 44 below its title. The same 29.55 before a title that opens an entry, and its
# quotation straight under the title as under a name (the template's 3.3 after a name; -0.7 as the other entries here measured).
CSS = ('main .res-entry + .res-entry > .res-item:first-child{margin-top:29.55px !important}'
       'main .res-entry > .res-item:first-child + .res-desc{margin-top:-0.7px !important}'
       'main .mm-twocap b,main p.centred b{font-weight:400 !important}'
       '@media (min-width:641px){html body main p.centred{text-align:center !important}}'
       'main .mm-float .mm-imgs:has(figure + figure){display:flex;gap:12px;justify-content:center}@media (max-width:640px){main .mm-float .mm-imgs:has(figure + figure){flex-direction:column}}'
       '@media (min-width:641px){html body main .mm-float .pim{height:120px !important;width:auto !important}}'
       # owner 24 Dec 17:36 "make it 50": the space under each school before the next school's name (33 of the template + 17)
       '@media (min-width:641px){main .mm-row ~ .mm-twocap,main .mm-row ~ p.centred{padding-top:17px !important}main .mm-row ~ .res-entry > .res-item:first-child{padding-top:11px !important}}'
       '@media (max-width:640px){main .mm-row ~ .res-entry > .res-item:first-child{padding-top:13px !important}}'
       'html body main .res-title .mm-keep > .mm-tsp{font-size:0 !important}html body main .res-title .mm-keep > a.pdf{margin-left:24px !important}main .mm-twocap span{text-align:center}@media (min-width:641px) and (max-width:1023px){html body main .mm-twocap b{display:block !important}}'
       'main section:first-of-type > .mm-org-rule:first-child + .res-entry > .res-item + .res-desc{text-indent:48px !important}'
       # owner 24 Dec 18:40 "align the pairs of photos on the left and right margins, so the gap in the middle will be different"; 18:41 "double the space between the pairs of photos": 12 to 24
       '@media (min-width:641px){html body main .mm-twocap + .mm-row{display:flex !important;justify-content:flex-start !important;gap:24px !important}html body main .mm-twocap + .mm-row > .mm-imgs{display:contents !important}html body main .mm-twocap + .mm-row figure:nth-of-type(n){margin:0 !important}html body main .mm-twocap + .mm-row figure:nth-of-type(3){margin-left:auto !important}}'
       # owner 24 Dec 18:39 "put the smaller image above the bigger one, centred on each other": the two plant images
       'html body main .mm-float .mm-imgs:has(figure + figure){flex-direction:column !important;align-items:center !important;width:fit-content}'
       '@media (max-width:640px){html body main .mm-float .mm-imgs:has(figure + figure) .pim{height:150px !important;width:auto !important}html body main .mm-float .mm-imgs:has(figure + figure) figure:last-child .pim{height:min(150px,calc((100vw - 48px) / 2.204)) !important}}'   # phones: the two plant images have their height before they load (150, the size they already show at), so the page does not jump
       '@media (min-width:641px){html body main .mm-float:has(figure + figure){margin-bottom:35px !important}}'   # 40 from the image to the heading under it (owner 11 Nov: 40 below images): 17 with the template's 12, so 12 + 23
       # owner 24 Dec 18:55 "centre those images on that space", 18:56 "equal distance above below and between the images": across, between the longest line beside them (560 wide, ending "The Old Farmer's Almanac") and the right margin;
       # down, the same space from the long plant line above to the small image, between the images, and from the big image to the foot of the last plant line (19:04 "top - homeschooling blog", "18 Houseplants ... - bottom")
       '@media (min-width:641px){html body main .mm-float:has(figure + figure){padding-top:29.8px !important}}'
       '@media (min-width:1024px){html body main .mm-float:has(figure + figure){margin-right:calc((100% - 824px) / 2) !important;position:relative;top:-144px;margin-bottom:-60px !important}html body main .mm-float .mm-imgs:has(figure + figure){gap:62px !important}}'
       '@media (min-width:641px) and (max-width:664px),(min-width:1024px) and (max-width:1044px){html body main .mm-twocap:first-of-type > span:first-child{position:relative;left:5px}}'   # the longest name line stays inside the left margin at these widths
       '@media (max-width:640px){html body main .mm-twocap > span{display:block;text-align:left}}'   # phones: each school's name on its own line
       '@media (min-width:641px){html body .toc .toc-grid.mm-toc3{grid-template-columns:1fr !important;row-gap:0 !important}}'   # owner 24 Dec 18:38 "put the three items in one column, under the table of contents"
       # owner 24 Dec 17:27 "he's the author, so space from the left margin accordingly": the template's 48 for the author of a quotation
       'html body main section:first-of-type > .mm-org-rule:first-child + .res-entry > p.res-desc:nth-of-type(5){padding-left:48px !important}')   # tablets: the name over its place, so two long names do not run into each other


# his edits of 24 Dec from 17:26: "Increase the space before: ..." - 40, the template's own space between entries (3 Nov 19:32), set the template's way (data-gap)
SPACE_BEFORE = ['\u201cThe building must not be too beautiful', 'How do we create places and spaces', 'The House of Children - Lecture', 'Part I: The Environment',
                'Essential Elements for Public Montessori', 'Essential Elements Implementation Rubric', 'Early Childhood Environment Inventory', 'Observing in the Prepared Environment',   # 17:29
                'The book: ', 'The website: ', 'Montessori Architectural Patterns',   # 17:30
                # 17:31 "increase the spacing between each of those blue lines/titles" (the plant lines); the black line among them the same, so all stand evenly
                'Top 10 Houseplants', 'Nontoxic Indoor Plants', '10 Best Plants', '10 Best House Plants', 'Easy Indoor Plants', 'Plants that clear and/or purify',
                'Houseplants That Clean the Air', 'The 10 Best Houseplants', 'Plants to Improve Air Quality', '18 Houseplants That Clean',
                'Elementary Classes', 'How a Montessori Prepared Environment Builds',   # his Word file sets these two apart as the others (24 Dec 19:10, told him)
                'Architectural Innovation and Educational Philosophy', 'Fuji Kindergarten: How Tezuka']   # 17:37
_PM = POST_MAIN
def POST_MAIN(main, s, report):
    _PM(main, s, report)
    for t in SPACE_BEFORE:
        h = [e for e in main.select('.res-item,.res-desc') if e.get_text().strip().startswith(t)]
        assert len(h) == 1, (t, len(h)); h[0]['data-gap'] = '40'; report.append(('settings', 'space before set to 40 (owner 24 Dec)', t))
    q = [b for b in main.select('blockquote') if 'It is the tendency of the child' in b.get_text()]
    assert len(q) == 1; q[0]['data-gap'] = '24'   # owner 24 Dec 17:29 "reduce the space by half before the quotation": 48 measured, now 24
    # owner 24 Dec 17:51 "Part I: The Environment - make this blue": the template's blue title inside a line (mm-blue)
    from bs4 import BeautifulSoup, NavigableString
    e = [x for x in main.select('.res-desc') if x.get_text().strip().startswith('Part I: The Environment')]
    assert len(e) == 1
    for n in [n for n in e[0].find_all(string=True) if n.strip() and n.find_parent('a') is None]:
        b = BeautifulSoup('<span class="mm-blue"></span>', 'html.parser').span; b.string = n.rstrip()
        r = str(n)[len(n.rstrip()):]; n.replace_with(b)
        if r: b.insert_after(NavigableString(r))
    # owner 24 Dec 17:56: "the first six schools are in no particular order ... the three schools with the longest photos could be in the first row, and the other three
    # schools could be placed beside them": the longest pairs in the left column, the others beside them, longest first
    caps = [c for c in main.select('.mm-twocap') if c.find_next_sibling() is not None and 'mm-row' in (c.find_next_sibling().get('class') or [])]
    assert len(caps) == 3
    sch = {}
    for c in caps:
        im = c.find_next_sibling().select_one('.mm-imgs'); f = im.find_all('figure', recursive=False); sp = c.find_all('span', recursive=False)
        assert len(f) == 4 and len(sp) == 2
        for k in (0, 1): sch[sp[k].get_text().split(',')[0].strip()] = (sp[k], f[2 * k:2 * k + 2])
    # owner 24 Dec 19:06 "photos need to be organised in terms of size, so 1 + 6, 2 + 5, 3 + 4": biggest pair first, by the width of the two images together
    order = [('My Montessori Garden', 'Imagine Montessori School'), ('Nanshan Kindergarten', 'Simba Vision Montessori School'), ('Marin Montessori School', 'Montessori School')]
    assert sorted(x for o in order for x in o) == sorted(sch), sorted(sch)
    for s_, f_ in sch.values():
        s_.extract(); [g.extract() for g in f_]
    for c, (l, r) in zip(caps, order):
        im = c.find_next_sibling().select_one('.mm-imgs'); c.clear(); im.clear()
        c.append(sch[l][0]); c.append(NavigableString(' ')); c.append(sch[r][0])
        for g in sch[l][1] + sch[r][1]: im.append(g)
    e = [x for x in main.select('.res-desc') if x.get_text().strip().startswith('Plants that clear and/or purify')]
    assert len(e) == 1; e[0]['data-gap'] = '50'   # owner 24 Dec 18:39 "increase the space above": 40 to 50, the template's larger space
    # owner 24 Dec 18:50 (screenshot): the two plant images hung below the list with an empty space under it: they start beside the sentence they belong to
    fl = [f for f in main.select('.mm-float') if len(f.find_all('figure')) == 2]
    assert len(fl) == 1; fl[0]['class'] = ['mm-float', 'mm-fitlines']; e[0].insert_before(fl[0].extract())   # mm-fitlines: the template's own mark for images whose place is set here, not by its script
    # owner 24 Dec 19:01 "add a divider above How Co-Creating Learning Spaces Develops a Connection to Place"; 19:02 "design process for those involved in creating Montessori schools
    # and classrooms. - add a divider after this": the template's own beige line
    def _rule(): return BeautifulSoup('<div class="beige-rule mm-org-rule"></div>', 'html.parser').div
    a = [x for x in main.select('.res-entry') if x.get_text().strip().startswith('How Co-Creating Learning Spaces')]; assert len(a) == 1; a[0].insert_before(_rule())
    a = [x for x in main.select('.res-entry') if x.get_text().strip().endswith('creating Montessori schools and classrooms.\u2019')]; assert len(a) == 1, len(a); a[0].insert_after(_rule())
    a = [x for x in main.select('.res-desc') if x.get_text().strip().startswith('\u201cThe building must not')]; assert len(a) == 1
    a[0]['data-gap'] = '30'   # owner 24 Dec 19:01 "the gap between those lines is too big": 40 to 30
