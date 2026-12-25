# 2.2.3 The Outdoor Environment - page settings (24 Dec 2026), made from The Prepared Environment Resources' (owner 24 Dec 22:19: "use the resources remplate")
# Word: Drive 1XG_--XY0DnzvxG2r82UCOiRqLWRwSsN3; PDF 16HxyZBH8uBL3EofG0b3LcTS7yz0R4GDE
import re, os, sys, runpy

_H = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'books-by-montessori.py'))
_runs, _pieces_html, _esc, _res_item = _H['_runs'], _H['_pieces_html'], _H['_esc'], _H['_res_item']
BLUES, REDS = _H['BLUES'], _H['REDS']
GREENS = ('00B050',)

# Word and the PDF have a contents list (Word paragraphs 0-11, ending with a line picture): the template's own contents box
# ("Table of contents", owner preference) lists the green headings; Word's copy of the list is not repeated in the text.
TOC_END = 172   # Word paragraphs 0-172: the contents list and the essay with its image rows (kept as the converter makes them)
# typos corrected (owner 27 Oct: correct all typos; listed for him)
TEXT_EDITS = [('19thcentury', '19th-century'), ('Xiang , Alice', 'Xiang, Alice'), ('accessible -hands-on yet protected- along', 'accessible - hands-on yet protected - along'), ('settings -fixed and loose, natural and manufactured- necessary', 'settings - fixed and loose, natural and manufactured - necessary'), ('assess risk -and how to include children in that process- in', 'assess risk - and how to include children in that process - in'),
              ('play, of do some', 'play, or do some'), ('they\u2019d sewn', 'they\u2019d sown'), ('had less restrictions', 'had fewer restrictions'), ('andargues', 'and argues'), ('-and if it wasn\u2019t wet or too hot-', '- and if it wasn\u2019t wet or too hot -'), ('weather -and on which area the sun was shining- the', 'weather - and on which area the sun was shining - the')]
KEEP_SPELLING = ['scrutinizes', 'specializing in child', 'recognized as an', 'Naturalized', 'naturalization', 'naturalized', 'maximize learning', '73 organizations', 'Conceptualization']   # words inside quotations and published titles keep their spelling (his rule, 26 Oct)
LINKS = {'researchgate.net/profile/Alice-Ismail-2': 'https://journals.iium.edu.my/kaed/index.php/japcm/article/download/876/644/2904',   # ResearchGate asks visitors to sign in; the same article from the journal itself
         'pdfs/ReconnectingChildren.pdf': 'https://www.coeo.org/s/Reconnecting_Children.pdf',   # moved on COEO's own site; the same document
         'schoolspider.co.uk': 'https://www.campcuriosity.co.uk/_files/ugd/277183_7890214cc35948968bc73bf6856b4581.pdf',   # access denied; the same 70-page document on Camp Curiosity's own site
         '2014/04/Nature-in-Education.pdf': 'https://naturalearning.org/download/29059/',   # gone from The Montessori Place's site; the same lecture is in this issue of The NAMTA Journal, page 21
         'Download%20the%20About%20NLI%20Two-Pager': 'https://naturalearning.org/download/50899/',   # Word's link is a file on his Mac; the same two-pager on NLI's own page
         'silverchair.com/jhppl333_11_lopez': 'https://activelivingresearch.org/sites/activelivingresearch.org/files/10_JHPPL_Lopez.pdf',   # Word's link is a download address that has expired; the same article
         'greenheartsinc.org/uploads/25_Easy': 'https://cecpd.ou.edu/Portals/1400/Assets/Documents/QRIS/25-easy-nature-ideas.pdf',   # gone; the same brochure
         'bringing-learning-outdoors.ashx': 'https://www.communityplaythings.com/-/media/files/cpus/library/literature/booklets/bringing-learning-outdoors.ashx?rev=3cd8e96a421c49d794c25fefda72932a&sc_lang=en&hash=E831891CAA6EB48B36633FBF8018A701',   # moved; the same booklet
         'pdf.sciencedirectassets.com': 'https://www.sciencedirect.com/science/article/pii/S1747938X19305561'}   # expired download address; the same article's page

FLOAT_AT = (190, 203, 406, 410, 415)
ROW_AT = (323, 349)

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

    # the essay: everything before the green heading "Montessori Resources" stays as the converter makes it
    _o = [h for h in main.find_all('h2') if h.get_text().strip() == 'The Outdoor Environment']; _m = [h for h in main.find_all('h2') if h.get_text().strip() == 'Montessori Resources']
    assert len(_o) == 2 and len(_m) == 2, (len(_o), len(_m))   # each once in Word's contents list, once as the heading
    def _sec_of(h):
        while h.parent is not main: h = h.parent
        return h
    _start, _top = _sec_of(_o[1]), _sec_of(_m[1]); essay = []; _in = False
    for _e in list(main.children):
        if _e is _top: break
        if _e is _start: _in = True
        _e.extract()
        if _in: essay.append(_e)
    _p = [p for p in _start.find_all('p') if p.get_text().startswith('The first school I worked at in Beijing')]; assert len(_p) == 1
    _r = [x for x in _start.find_all('div', class_='mm-row') if x.sourceline is None or True]
    _r[1].insert_after(_p[0].extract())   # Word and the PDF: two rows of historical images, then this line, then its two rows
    for _q in _start.select('blockquote span.mm-t'): _q.extract()   # Word's tabs at the start of the quotation: the template indents it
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
        # images at Word's own places: beside the text (floats) or in rows of four
        if i in FLOAT_AT: add(str(floats[fi])); fi += 1; report.append(('settings', 'image beside text placed at Word paragraph %d' % i, ''))
        if i in ROW_AT:
            close(); out.append(str(rows[ri])); ri += 1; blank = True; continue
        if photos and not txt:
            if lines: close(); out.append('<div class="beige-rule mm-org-rule"></div>'); blank = False   # Word 201: the line above Sharon Caldwell stands in the same paragraph as her image
            continue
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
    for _k, _e in enumerate(essay): main.insert(_k, _e)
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
    assert _nl == len(LINKS), ('links', _nl)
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
       'main .res-entry > .res-item:first-child + .res-desc{margin-top:-0.7px !important}')


_PM = POST_MAIN
def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    _PM(main, s, report)
    B = lambda h: BeautifulSoup(h, 'html.parser')
    def h3(t):
        x = [h for h in main.select('h3.res-src') if h.get_text().strip().startswith(t)]; assert len(x) == 1, (t, len(x)); return x[0]
    h = h3('Maria Montessori - Nature'); a = h.find('a', class_='pdf').extract(); h.clear(); h.append('Maria Montessori')
    i = B('<div class="res-item"><span class="res-title">Nature in Education</span> </div>').div; i.append(a); h.insert_after(i)   # 25 Dec 07:38: the name on its own line, the title and PDF on the next
    # Word's tab before the PDF is not a space inside the name
    h = h3('The Natural Learning'); a = h.find('a', class_='pdf').extract(); h.clear(); h.append('The Natural Learning Initiative '); h.append(a)
    # Word: the name, then its title on the next line, blue
    h = h3('Learning Through Landscapes') if False else [x for x in main.select('h3.res-src') if 'Good School Playground' in x.get_text()][0]
    a = h.find('a', class_='pdf').extract(); h.clear(); h.append('Learning Through Landscapes')
    i = B('<div class="res-item"><span class="res-title">The Good School Playground Guide</span> </div>').div; i.append(a); h.insert_after(i)
    # the three conference lines, indented in the PDF
    n = 0
    for p in main.select('p.res-desc'):
        if p.get_text().strip().lstrip('"\u201c').startswith(('The Child and the Environment: Natural', 'All-Day Montessori:', 'Montessori Awareness:')): p['class'] = ['res-desc', 'mm-tab1']; n += 1
    assert n == 3, n
    # a second title inside an entry stands clear of the text above it: 30 (his edits on The Prepared Environment Resources, 24 Dec 17:29-17:31, asked for this space before such titles)
    n = 0
    for e in main.select('.res-entry'):
        k = [c for c in e.children if getattr(c, 'name', None)]
        for p, c in zip(k, k[1:]):
            cl = c.get('class') or []; only = c.name == 'p' and c.find('a') is not None and c.get_text().strip() == c.find('a').get_text().strip()
            blue1 = c.name == 'p' and next((x for x in c.children if str(x).strip()), None) is not None and 'mm-blue' in ((getattr(next(x for x in c.children if str(x).strip()), 'get', lambda *_: [])('class')) or [])
            if 'res-desc' in (p.get('class') or []) and ('res-item' in cl or only or blue1): n += 1
    for f in main.select('.mm-float'):   # an image beside an entry stands inside it, level with its first line
        x = f.find_next_sibling()
        if x is not None and 'res-entry' in (x.get('class') or []): next(c for c in x.children if getattr(c, 'name', None)).insert_after(f.extract())   # under its title line, beside its text, as the other images here
    # phones: the template puts its row of dots after an image row; at the end of a section it then took the dots for text and drew the next heading up over the images.
    # The last row of a section stands in a plain box, so the dots stay with their row
    for x in main.find_all('section', recursive=False):
        k = [c for c in x.children if getattr(c, 'name', None)]
        if k and 'mm-row' in (k[-1].get('class') or []): k[-1].wrap(B('<div></div>').div)
    # "Book One: Practical Life is available as a free download: PDF" ran past the right edge on phones: only its last word is kept with the badge
    for x in main.select('span.mm-keep'):
        t = x.contents[0]
        if isinstance(t, str) and len(t) > 30:
            j = t.rstrip().rfind(' ') + 1; x.insert_before(t[:j]); t.replace_with(t[j:])
    # "A not-quite-completed resource": a tab of Word's as well as the badge's own space made the gap double
    for a in main.select('p a.pdf'):
        pv = a.previous_sibling
        while isinstance(pv, str) and not pv.strip(): pv = pv.previous_sibling
        if getattr(pv, 'name', None) == 'span' and 'mm-lsp' in (pv.get('class') or []): pv.replace_with(' ')
    for p in main.select('p.mm-form'): del p['class']   # a class of the converter the template does not use
    for f in main.select('figure[style]'):
        f['style'] = ';'.join(x for x in f['style'].split(';') if x.strip() and not x.strip().startswith('--h:'))
    # "Inspirational Projects": in Word its text follows after a line break in the same paragraph; the same 40 before it as the other blue titles
    x = [p for p in main.select('p.res-desc') if p.get_text().strip().startswith('Inspirational Projects')]; assert len(x) == 1; x[0]['data-gap'] = '40'; n += 1
    report.append(('settings', 'titles that follow text inside an entry (40 above, the template rule of 25 Dec)', str(n)))
CSS += '@media (min-width:641px){html body main .mm-float .pim{height:120px !important;width:auto !important}}'   # owner 7 Nov: images beside text 120 high, every page

# 25 Dec 07:34-07:35 (his words: "the photos are sets, for example this is a set of 8 linked photos", "also 8"): image rows that follow
# each other with no text between are one set: opened large, the arrows (and the swipe on phones) go through the whole set
PAGE_CODE_REPLACE = list(globals().get('PAGE_CODE_REPLACE', [])) + [("    var c = img.closest('.mm-imgs, .mm-pfig, .mm-trio');", "    var st = img.closest('[data-set]'); if (st) return Array.prototype.slice.call(document.querySelectorAll('[data-set=\"' + st.getAttribute('data-set') + '\"] img.doc-img'));\n    var c = img.closest('.mm-imgs, .mm-pfig, .mm-trio');")]
_PM2 = POST_MAIN
def POST_MAIN(main, s, report):
    _PM2(main, s, report)
    rows = main.select('.mm-row'); runs = [[rows[0]]]
    for a, b in zip(rows, rows[1:]):
        e = a.next_element; ins = True
        while e is not None and e is not b:
            if isinstance(e, str) and e.strip() and a not in e.parents: ins = False; break
            e = e.next_element
        (runs[-1].append(b) if ins else runs.append([b]))
    n = 0
    for r in runs:
        if len(r) < 2: continue
        n += 1
        for x in r: x['data-set'] = str(n)
        print('SET', n, sum(len(x.find_all('img')) for x in r))
    assert n == 6, n
    report.append(('settings', 'image rows that follow each other linked as one set', '%d sets' % n))

# "emphasized" stands inside the quotation 'Montessori school communities ...': its spelling is kept (his rule, 26 Oct)
TEXT_EDITS = list(globals().get('TEXT_EDITS', [])) + [('beginning, Maria Montessori emphasised', 'beginning, Maria Montessori emphasized')]

# 25 Dec 07:37 (his words: "add this photo to this set. place it #3"): his image IMG_5682.jpeg stands third in the row of four after "Each class had their own garden"
_PM3 = POST_MAIN
def POST_MAIN(main, s, report):
    import copy, base64
    from PIL import Image
    f = '/home/claude/oe/add/media/image201.jpg'
    r = main.select('.mm-row[data-level="8"]')[-1]
    im = r.find_all('img'); assert len(im) == 4, len(im)
    box = im[1].find_parent('figure')
    n = copy.copy(box); x = n if n.name == 'img' else n.find('img')
    W, H = Image.open(f).size
    x['src'] = 'data:image/jpeg;base64,' + base64.b64encode(open(f, 'rb').read()).decode(); x['data-name'] = 'image201.jpg'
    ar = '%.5g' % (W / H) if W / H < 1 else '%.5f' % (W / H); p = n.find('div', class_='pim'); p['style'] = 'aspect-ratio:' + ar
    n['class'] = ['ph']; n['style'] = '--hp:180'
    box.insert_after(n)
    report.append(('settings', 'image added by him as the third in its row', 'IMG_5682.jpeg'))
    _PM3(main, s, report)

# 25 Dec 07:44 (his words: "photos 1 and 2 are in the wrong order, they're supposed to be an illustrations of before and after"): Outdoor-Classrooms row
_PM4 = POST_MAIN
def POST_MAIN(main, s, report):
    _PM4(main, s, report)
    p = [x for x in main.select('p') if 'Victoria Hackett' in x.get_text()]; assert len(p) == 1
    r = p[0].find_next('div', class_='mm-row'); f = r.find_all('figure'); assert len(f) == 4, len(f)
    f[0].insert_before(f[1].extract())
    report.append(('settings', 'Outdoor-Classrooms row: images 1 and 2 changed places (before, after)', ''))

# 25 Dec 07:48 (his words: CHILD "appears twice. Delete the first reference, but move the thirds line ... so the reference to CHILD in the architecture section has three lines"); his Word file of 25 Dec has this change, "Seven Cs", "neighbourhood" and "education centres"
_PM5 = POST_MAIN
def POST_MAIN(main, s, report):
    _PM5(main, s, report)
    e = [x for x in main.select('.res-entry') if x.get_text().strip().startswith('Consortium for Health')]; assert len(e) == 2, len(e)
    p = e[0].find('p', class_='res-desc'); assert p.get_text().strip().startswith('An informational guide'); e[1].append(p.extract()); e[0].decompose()
    report.append(('settings', 'CHILD: first entry deleted, its description moved to the second', ''))
TEXT_EDITS += [('Seven C’s', 'Seven Cs')]
