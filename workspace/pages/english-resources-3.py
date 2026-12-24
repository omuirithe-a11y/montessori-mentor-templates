# 3.5.3 English Resources 3 - Keys to Literacy - page settings (22 Dec 2026), made from English Resources 1's settings (the same
# Resources-template entry style), with Resources 1's page-only edits left out.
# Word: /home/claude/r3/src/3.5.3.docx (Drive); images with children: faces by the agreed method (blur2 m_english-resources-3).
import re, os, sys, runpy

_H = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'books-by-montessori.py'))
_runs, _pieces_html, _esc, _res_item = _H['_runs'], _H['_pieces_html'], _H['_esc'], _H['_res_item']
BLUES, REDS = _H['BLUES'], _H['REDS']
GREENS = ('00B050',)

# Word and the PDF have a contents list (Word paragraphs 0-11, ending with a line picture): the template's own contents box
# ("Table of contents", owner preference) lists the green headings; Word's copy of the list is not repeated in the text.
TOC_SPLIT = [3, 3]   # owner 23 Dec 21:31: "Table of contents ... two columns" (three entries each, as his Word file)
TOC_END = 12   # 23 Dec: Word paragraphs 0-12 (the title, Word's contents list with the Moveable Alphabet lines, blank lines); the template's contents box lists the green headings
# typos corrected (owner 27 Oct: correct all typos; listed for her)
# Word's own contents list (paragraphs 3-6) opens with "The Sound Game", the first of its four sections; the heading itself (paragraph 8,
# "The Sound Game / I-Spy") is red in Word. It is shown as the first green section heading, so the contents box lists all four.
GREEN_PARAS = {13}   # 23 Dec: "The Sound Game / I-Spy" is Word paragraph 13 in the new file (was 8)
MASK_WHITE = ['image24.jpg', 'image27.jpg']   # 23 Dec: the Moveable Alphabet's two objects on white (its images 4 and 7), as on that page
TEXT_EDITS = [('some of them, Like Munari', 'some of them, like Munari'),
              # 23 Dec: the Moveable Alphabet article moved in (its typos, as on the Moveable Alphabet page)
              ('From this ear we can trace', 'From this era we can trace'), ('language, Tard\u2019s systematic', 'language, Itard\u2019s systematic'),
              ('following Duma\u2019s model', 'following Dumas\u2019 model'), ('was static piece of furniture', 'was a static piece of furniture'), ('doesn\u2019t Arnita just', 'doesn\u2019t Anitra just'), ('Julia Vokman', 'Julia Volkman')]   # typo (owner: correct all typos): the quoted teacher is Anitra   # owner 22 Dec 09:27-09:28: "some of them, Like Munari’s, are works of art" should read "some of them, like Munari’s, are works of art"
KEEP_SPELLING = ['She customizes which', 'subtly individualize the', 'a way to organize and', 'are organized by', 'typically organized']   # quoted words keep their spelling (review 22 Dec, fault 1)


def _share(pcs, cols):
    tot = sum(len(t.strip()) for t, c, it, h, s in pcs if t not in ('\t', '\n'))
    hit = sum(len(t.strip()) for t, c, it, h, s in pcs if t not in ('\t', '\n') and c in cols)
    return hit / tot if tot else 0


def _word():
    import docx
    from docx.oxml.ns import qn
    a = sys.argv; f = a[a.index('--docx') + 1]
    return docx.Document(f), qn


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

    # 23 Dec 2026: the Moveable Alphabet's two sets of photos beside text (the converter's pdf-set, which has no Resources style): the Origin pair
    # (Word 133, two photos in one paragraph) becomes one float of two, as on the approved page; the Thollois case and the tray (Word 166 and 169)
    # one float each. All floats are then taken in Word order, so each lands at its own paragraph.
    _wpara = {}
    for _i, _p in enumerate(D.paragraphs):
        for _x in re.findall(r'r:(?:embed|id)="(rId\d+)"', _p._p.xml):
            if _x in rel: _wpara.setdefault(rel[_x].target_ref.split('/')[-1], _i)
    def _wp(el):
        _im = el.find('img'); return _wpara.get(_im.get('data-name', '') if _im else '', 10**6)
    for _ps in main.select('div.pdf-set'):
        _figs = sorted(_ps.find_all('figure'), key=_wp)
        _n = {}
        for _f in _figs: _n[_wp(_f)] = _n.get(_wp(_f), 0) + 1
        _groups = [[f for f in _figs if _wp(f) == k] for k in sorted(_n)]
        for _g in _groups:
            _fl = BeautifulSoup('<div class="mm-float%s"><div class="mm-imgs"></div></div>' % (' mm-pair2' if len(_g) > 1 else ''), 'html.parser').div
            for _f in _g: _fl.select_one('.mm-imgs').append(_f.extract())
            _ps.insert_before(_fl)
        report.append(('settings', 'photo set beside text made %d float(s) at Word paragraphs %s' % (len(_groups), sorted(_n)), ''))
        _ps.decompose()
    for _r in main.select('div.mm-row'):   # a "row" of one image (the Ogham chart, Word 228) is an image beside text, as on the approved page
        if len(_r.find_all('figure')) == 1:
            _fl = BeautifulSoup('<div class="mm-float"><div class="mm-imgs"></div></div>', 'html.parser').div; _fl.select_one('.mm-imgs').append(_r.find('figure').extract())
            _r.replace_with(_fl); report.append(('settings', 'a row of one image made an image beside text', ''))
    floats = sorted([x.extract() for x in main.select('div.mm-float')], key=_wp)
    rows = [x.extract() for x in main.select('div.mm-row')]
    if len(floats) > 1: floats[1]['class'] = floats[1].get('class', []) + ['mm-left']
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
    last_photos = 0
    blank = False   # an empty Word paragraph just before (2 Nov review: Word's blank line between entries starts a new entry)
    for i, p in enumerate(paras):
        if i <= TOC_END: continue   # Word's contents list and its line (the template's contents box lists the headings)
        if pending_rule:   # a line picture inside the text paragraph before (Word 92, after "The Little List"): the line after that paragraph
            close(); out.append('<div class="beige-rule mm-org-rule"></div>'); pending_rule = False
        pcs = _runs(p, qn)
        txt = ''.join(x[0] for x in pcs).strip()
        lines, photos = kind_of_images(p)
        prev_row, last_photos = (last_photos > 1), photos
        num = p._p.find('.//' + qn('w:numPr')) is not None
        if in_list and not num:
            add('<ol>%s</ol>' % ''.join('<li>%s</li>' % x for x in in_list)); in_list = []
        if photos:
            if txt and photos == 1 and fi < len(floats):   # an image beside its paragraph (Word anchors it there)
                add(str(floats[fi])); report.append(('settings', 'image beside text %d placed at Word paragraph %d' % (fi + 1, i), '')); fi += 1
            elif photos > 1 and txt and fi < len(floats) and 'mm-pair2' in floats[fi].get('class', []):   # the Origin pair, beside its heading's text
                add(str(floats[fi])); report.append(('settings', 'pair of images beside text %d placed at Word paragraph %d' % (fi + 1, i), '')); fi += 1
            elif photos > 1 and not txt and prev_row:   # 23 Dec 2026: his Word file splits the row of objects over two paragraphs (3, then 2); the converter keeps them as one row
                report.append(('settings', 'Word paragraph %d: rest of the row before' % i, ''))
            elif photos > 1 and ri < len(rows):
                # a row of covers between Word's two lines: the row in an entry of its own (on the live Resources pages a row is
                # always inside a res-entry; a line straight after a bare row is pulled up over it by the template's spacing)
                close()
                if lines: out.append('<div class="beige-rule mm-org-rule"></div>')
                out.append('<div class="res-entry">%s</div>' % str(rows[ri])); report.append(('settings', 'row %d of images placed at Word paragraph %d' % (ri + 1, i), '')); ri += 1
            elif photos == 1 and fi < len(floats):
                add(str(floats[fi])); fi += 1
            if not txt: continue
        elif lines and not txt:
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
        if green > 0.6 or i in GREEN_PARAS:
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
            if not tab_unit and a.parent.name == 'p' and a.find_next_sibling() is None and any(
                    q is not None and q.name == 'p' and q.find_all(True, recursive=False) and (q.find_all(True, recursive=False)[-1].name == 'a' and 'pdf' in (q.find_all(True, recursive=False)[-1].get('class') or [])
                        or q.find_all(True, recursive=False)[-1].select_one(':scope > a.pdf:last-child') is not None)
                    for q in (a.parent.find_previous_sibling(), a.parent.find_next_sibling())):
                continue   # 8.3 build 12 review, fault 5: a badge ending a line whose neighbouring line also ends in a badge is left to the template's 20 Oct badge column (one column; phones: 24 after the text, or the margin)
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
    # b3 looked at: a beige line straight under the green Moveable Alphabet heading ran through the next line (Word draws a line shape
    # in that paragraph); her rule: no beige lines next to headings - removed
    for _h in main.find_all('h2'):
        _n = _h.find_next_sibling()
        if _n is not None and 'beige-rule' in (_n.get('class') or []): _n.extract(); report.append(('settings', 'beige line under a green heading removed', _h.get_text()))
    # b3 looked at: Word's opening quotation mark before "Here's the order suggested in ..." stood alone as a title; the line as text
    for _it in main.select('div.res-item'):
        _t = _it.find('span', class_='res-title')
        if _t is not None and _t.get_text().strip() == '\u201c':
            _m = _it.find('span', class_='meta'); _p = BeautifulSoup('<p class="res-desc"></p>', 'html.parser').p
            _p.append(NavigableString('\u201c'))
            for _c in list(_m.contents): _p.append(_c.extract())
            _it.replace_with(_p); report.append(('settings', 'opening quotation mark joined to its line', _p.get_text()[:40]))
    # b4 looked at (390): two images Word anchors at the end of the entry before their own (the alphabet chart, the Ogham sheet) ran over the
    # next entry's name on phones; each goes into the entry it illustrates, after its title (or name), as the page's other side images
    # 23 Dec 2026: in his new Word file the Ogham chart comes after "The Language of the Woods" text (it came before it): beside that entry's name, as approved
    for _fl in main.select('div.res-entry > div.mm-float'):
        if _fl.find_next_sibling() is None and _fl.parent.h3 is not None and 'Language of the Woods' in _fl.parent.h3.get_text():
            _at = _fl.parent.find('div', class_='res-item', recursive=False) or _fl.parent.find('h3', recursive=False)
            _at.insert_after(_fl.extract()); _fl['id'] = 'mm-ogham'; _fl['class'] = _fl.get('class', []) + ['mm-fitlines']
            report.append(('settings', 'Ogham chart beside "The Language of the Woods" (Word 23 Dec puts it after the text)', ''))
    # the Moveable Alphabet resources (Histoire de l'education, the typographic office): the next heading clears the image, as on the approved
    # Moveable Alphabet page (its hidden mark, mm-fmark, styled by that page's settings)
    # b11 looked at (390): an image Word anchors in a heading's own paragraph (the Origin, Merigot, Evolution 1, the two resources) stood above
    # its heading on phones - it goes after the heading, beside the text, as on the approved Moveable Alphabet page
    for _fl in main.select('div.mm-float'):
        if _fl.get('id'): continue
        _it = _fl.find_next_sibling()
        if _it is not None and _it.name == 'div' and 'res-item' in (_it.get('class') or []):
            _it.insert_after(_fl.extract()); report.append(('settings', 'image after its heading', _it.get_text(strip=True)[:40]))
    # 23 Dec 21:1x (Word check): as in Word, the next entry stands beside the journal cover and the pigeonholes (no hidden clearing mark)
    for _fl in main.select('div.res-entry > div.mm-float'):
        if _fl.find_next_sibling() is not None: continue
        _nx = _fl.parent.find_next_sibling('div', class_='res-entry')
        if _nx is None: continue
        if _nx.find('p', recursive=False) is None:
            # an entry with a title and no text (North American Montessori Center): the image between name and title, kept out of the
            # template's first-text-line rule (which would align it to the next entry's text) and level with the title, as on Resources 2
            _nx.h3.insert_before(_fl.extract()); _fl['class'] = _fl.get('class', []) + ['mm-fitlines']; _fl['id'] = 'mm-namc'   # owner 11:32: top level with the name, centred between the entry's text and the right margin (mm-namc-js)
            pass   # owner 11:30 "fix this large empty space": the next entry is not pushed below the image
        else:
            _at = _nx.find('div', class_='res-item', recursive=False) or _nx.find('h3', recursive=False)
            _at.insert_after(_fl.extract())
            if 'Language of the Woods' in _nx.h3.get_text(): _fl['id'] = 'mm-ogham'; _fl['class'] = _fl.get('class', []) + ['mm-fitlines']   # owner 11:33 (mm-ogham-js)
        report.append(('settings', 'image moved into the entry it illustrates', _nx.h3.get_text()))
    # b4 looked at (390): blue words inside a description line are inline-blocks; a long italic title then stood on a line of its own
    for _p in main.select('p.res-desc'):
        if _p.get_text().startswith('\u201cHere\u2019s the order'): _p['id'] = 'mm-seldin'
    # owner 22 Dec 11:18: "leave it as plain text until that page exists" (the Moveable Alphabet article; Drive folder 1HgytrImKjv9EprqIg8jkU8sK7K_lBqaa) -
    # "here" plain, and Word's placeholder note "WEB LINK" left out (told to her)
    for _p in main.find_all('p'):
        if _p.get_text().startswith('My article on the history of The Moveable Alphabet'):
            for _sp in _p.select('span.mm-blue'): _sp.unwrap()
            _t = _p.get_text()   # 23 Dec: the line is gone from his Word file (the article moved into this page)
            _p.clear(); _p.append(NavigableString(_t.replace('WEB LINK', '').strip())); report.append(('settings', 'Moveable Alphabet line plain, WEB LINK left out (owner 11:18)', _p.get_text()))
    # --- 22 Dec review (agent) and her edits of 11:26-11:30 -------------------------------------------------------------
    def _find_p(start):
        r = [e for e in main.find_all(['p', 'div']) if (e.get_text(' ', strip=True).startswith(start) or e.get_text().strip().startswith(start)) and (e.name == 'p' or 'res-item' in (e.get('class') or []))]
        assert len(r) == 1, (start, len(r)); return r[0]
    def _wrap(el, text, tag):
        for t in el.find_all(string=lambda x: x and text in x):
            a, b = str(t).split(text, 1); w = BeautifulSoup('<%s></%s>' % (tag, tag), 'html.parser').find(tag); w.string = text
            t.replace_with(w); w.insert_before(NavigableString(a)); w.insert_after(NavigableString(b)); return w
        raise AssertionError(text)
    _wrap(_find_p('The Montessori Materials are a key element'), 'Except the Sound Game', 'u')   # review fault 2: Word's underline
    _pp = _find_p('Also, as someone who clearly'); _wrap(_pp, '/s/', 'strong'); _wrap(_pp, '/k/', 'strong')   # Word's bold
    for _mm in _find_p('Here\u2019s the order (introducing').select('span.mm-blue'):   # Word's italic on "Montessori Matters"
        if _mm.get_text().strip() in ('Montessori', 'Matters') and _mm.find('em') is None:
            _e = BeautifulSoup('<em></em>', 'html.parser').em; _e.string = _mm.get_text(); _mm.clear(); _mm.append(_e)
    # review fault 7: the Language Nerds list is a bullet list in Word
    for _ol in main.find_all('ol'):
        if _ol.get_text().strip().startswith('Languages differ'): _ol.name = 'ul'
    # review fault 3: "The Montessori Room" is the last shop line, before the row of images (Word and the PDF)
    _mr = _find_p('The Montessori Room'); _shops = _find_p('Montessori Enterprises'); _shops.insert_after(_mr.extract()); _mr['class'] = ['res-desc']
    # her edit 11:26 + review: the shop lines - prices in one column, the same space between every line
    for _p in main.find_all('p', class_='res-desc'):
        _a = _p.find('a', recursive=False); _ls = _p.find('span', class_='mm-lsp', recursive=False)
        _first = next((c for c in _p.contents if not (isinstance(c, NavigableString) and not c.strip()) and not (getattr(c, 'name', None) == 'span' and 'mm-lsp' in (c.get('class') or []) and c is not _ls)), None)
        if _a is not None and _ls is not None and _first is _a and '$' in _p.get_text():
            _rest = BeautifulSoup('<span class="mm-price"></span>', 'html.parser').span
            for _c in list(_ls.next_siblings): _rest.append(_c.extract())
            _ls.extract(); _p.append(_rest); _p['class'] = ['res-desc', 'mm-shop']
            for _c in list(_p.contents):
                if _c is _a or _c is _rest: continue
                _c.extract()
    # owner 23 Dec 21:43 (Word compare): Word has a blank line before "What Order to Introduce Letters." - it starts an entry of its own, with
    # the template's own space between entries (it stood tight under "By an AMI 3-6 Trainer.")
    _wo = next((x for x in main.select('div.res-item') if x.get_text().strip().startswith('What Order to Introduce Letters')), None)
    if _wo is not None and _wo.find_previous_sibling() is not None:
        _ent = _wo.find_parent('div', class_='res-entry'); _new = BeautifulSoup('<div class="res-entry"></div>', 'html.parser').div
        for _c in [_wo] + list(_wo.find_next_siblings()): _new.append(_c.extract())
        _ent.insert_after(_new); report.append(('settings', 'What Order to Introduce Letters as its own entry (Word blank line)', ''))
    # owner 23 Dec 21:46: "The Evolution of the Moveable Alphabet - the spacing above/below the blue titles ... use the spacing that is used in
    # the essay template": the Essay template's own numbers, letters to letters - 42 above a heading, 23 below (data-space-head-before/after)
    _ev = next(h for h in main.find_all('h2') if h.get_text().strip().startswith('The Evolution of the Moveable'))
    _end = next(h for h in main.find_all('h2') if h.get_text().strip().startswith('Moveable Alphabet Resources'))
    # b19 measured: the Resources template measures these gaps another way (42 / 23 gave 28 / 12 between the lines' boxes, the Essay page
    # 29-37 / 18-19), so each title takes the gap measured on the approved Moveable Alphabet (Essay) page at 1440, + the 14 / 11 difference
    # review 2 (agent, Word): the space above must be the same for every title - one value, the essay page's 37 between the lines' boxes (+14)
    _EVG = [(k, 51) for k in ('The Origin', '18th-Century', 'The Missing', 'Democratic', 'Industrial', 'Evolution 1', 'Evolution 2', 'Evolution 4')]
    _nev = 0
    for _it in main.select('div.res-item'):
        if (_ev.sourceline or 0) and False: pass
        if not (_it in _ev.find_all_next('div', class_='res-item') and _it in _end.find_all_previous('div', class_='res-item')): continue
        _t = _it.get_text().strip(); _v = next((v for k, v in _EVG if _t.startswith(k)), None)
        _it['class'] = _it.get('class', []) + ['mm-ev']
        if _v is not None: _it['data-gap'] = str(_v); _nev += 1   # Evolution 3 stands under the image row: the template keeps its own space there (b21: a gap set on it pulled it up under the images)
        _nx = _it.find_next_sibling(lambda t: t.name == 'p' or (t.name == 'div' and 'mm-float' not in (t.get('class') or [])))
        if _nx is not None and _nx.name == 'p': _nx['data-gap'] = '30'
    report.append(('settings', 'Evolution blue titles: Essay template spacing 42 / 23', str(_nev)))
    # 23 Dec review (agent, site consistency): the Evolution row and the French class row stood alone in an entry with no text, so the template
    # measured round them from the text (35 above, 23-27 below instead of his 40 / 40) - as for this page's own rows (b19, 22 Dec), each row goes
    # into one entry with the text it follows
    for _r in main.select('div.mm-row'):
        _e = _r.parent
        if 'res-entry' in (_e.get('class') or []) and _r.find_previous_sibling() is None and _r.find_next_sibling() is None:
            _pv = _e.find_previous_sibling()
            if _pv is not None and _pv.name == 'p':
                _e.insert(0, _pv.extract()); _e.insert_after(BeautifulSoup('<p class="mm-gl"> </p>', 'html.parser').p); report.append(('settings', 'row put in one entry with the text above it', _r.find('img')['src'][-11:]))
    # review 2: "What Order to Introduce Letters." as an entry of its own takes the template's 40 above a blue title (template rule)
    if _wo is not None: _wo.parent['class'] = ['res-entry', 'mm-wo']   # spaced by the template's entry rule below (29.55, as Resources 7)
    # review 7: the Moveable Alphabet resources are titles with text, as on Resources 7 - their text takes the template's description style
    _mar = next(h for h in main.find_all('h2') if h.get_text().strip().startswith('Moveable Alphabet Resources'))
    for _it in _mar.find_all_next('div', class_='res-item'):
        _q = _it.find_next_sibling()
        while _q is not None and _q.name == 'div' and 'mm-float' in (_q.get('class') or []): _q = _q.find_next_sibling()
        if _q is not None and _q.name == 'p' and not _q.get('class'): _q['class'] = ['res-desc']
    # b24 measured: still 11 above each title - each title and its text go into an entry of their own, as on Resources 7 (39.8 above, 14 below)
    for _it in [x for x in _mar.find_all_next('div', class_='res-item') if x.parent.name == 'section']:
        _en = BeautifulSoup('<div class="res-entry mm-mar"></div>', 'html.parser').div; _it.insert_before(_en)
        _grp = [_it] + [c for c in _it.find_next_siblings() if True]
        for _c in _grp:
            if _c is not _it and _c.name == 'div' and 'res-item' in (_c.get('class') or []): break
            if _c is not _it and _c.name == 'div' and 'res-entry' in (_c.get('class') or []):
                if _c.find(recursive=False) is not None and _c.find(recursive=False).name == 'p' and _c.find('div', class_='mm-row') is not None:   # the French class text and its row
                    for _k in list(_c.children): _en.append(_k.extract())
                    _c.decompose()
                break
            _en.append(_c.extract())
    # owner 24 Dec 08:29 "delete photo #3" (the six-photo row after Montessori's Open-Floor Environment: the two girls at the striped mat)
    _r6 = [r for r in main.select('div.mm-row') if len(r.find_all('figure')) == 6]
    assert len(_r6) == 1, len(_r6)
    _r6[0].find_all('figure')[2].decompose(); report.append(('settings', 'third image of the Evolution row deleted (owner 24 Dec 08:29)', ''))
    # owner 24 Dec 08:31 "reduce the space under this heading" (Hypotheses, Magasin des Enfants): the space every resource title has (14)
    _hy = next(q for q in main.find_all('p') if q.get_text().strip().startswith('Hypotheses, Magasin des Enfants'))
    _hn = _hy.find_next_sibling('p'); _hn['class'] = _hn.get('class', []) + ['mm-hyp']
    # owner 24 Dec 08:33 "write The Language of the Woods in blue, not red": the template's blue (#0432FF)
    _lw = next(h for h in main.find_all('h3') if 'Language of the Woods' in h.get_text()); _lw['class'] = _lw.get('class', []) + ['mm-lwb']
    # 24 Dec 2026, link check: the NAMC PDF's host (wdcmta.littleclarion.com) no longer exists (no DNS, nothing archived) - owner 23 Dec 14:54
    # "If a link doesn't work find one that does": NAMC's own article on the movable alphabets, linked on the title like the page's other web pages
    _na = main.find('a', href=lambda h: h and 'littleclarion.com' in h)
    if _na is not None:
        _ti = _na.find_parent('div', class_='res-item').find('span', class_='res-title'); _t = _ti.get_text()
        _ti.clear(); _nl = BeautifulSoup('<a href="https://montessoritraining.blogspot.com/2020/11/how-do-children-learn-with-large.html" rel="noopener" target="_blank"></a>', 'html.parser').a; _nl.string = _t; _ti.append(_nl)
        _sp = _na.previous_sibling
        if isinstance(_sp, NavigableString) and not _sp.strip(): _sp.extract()
        _na.decompose(); report.append(('settings', 'dead NAMC PDF replaced by the NAMC article (link check 24 Dec)', ''))
    _sh = main.select('p.mm-shop'); assert len(_sh) == 7, len(_sh)
    # owner 23 Dec 21:33-21:36: the 14 had no source - each shop line keeps the page's own line spacing (as Word)
    # her edit 11:27: the sixth image of the row of objects deleted (008, objects on white)
    _row1 = main.select('div.mm-row')[0]
    _figs = _row1.select('figure.ph'); assert len(_figs) in (5, 6), len(_figs)
    if len(_figs) == 6: _figs[5].extract()   # the sixth, objects on white (her screenshot); from 23 Dec his Word file no longer has it
    # her edit 11:26: the objects image beside "The objects should reflect..." on the right, as the page's other side images
    for _fl in main.select('div.mm-float.mm-left'): _fl['class'] = [c for c in _fl['class'] if c != 'mm-left']
    # her edits 11:28-11:29 + review fault 4: classroom images, divider, "ABC books..." sentence, the Munari images, divider
    _abc = _find_p('ABC books serve a similar purpose')
    _rw = main.select('div.mm-row')[:3]; assert len(_rw) == 3, len(_rw)   # in page order: objects, classroom, ABC books (23 Dec: the Moveable Alphabet's rows follow)
    _ro, _rc, _rm = [r.find_parent('div', class_='res-entry') for r in _rw]
    # b19 looked at: a row alone in an entry with no text is measured by the template's spacing from the text above it, so the next
    # line was pulled up under the images - each row goes inside the entry of the text it follows (as the template's own rows)
    _po = _ro.find_previous_sibling('div', class_='res-entry'); _po.append(_rw[0].extract()); _ro.decompose()
    _pc = _rc.find_previous_sibling('div', class_='res-entry'); _pc.append(_rw[1].extract()); _rc.decompose()
    _abc.extract(); _abc['class'] = ['res-desc']; _rm.insert(0, _abc)   # her 11:28: the ABC sentence before the Munari images, in their entry
    # the entry after the row of objects (Mama Megan Allysa) was pulled up under the images: the template measures a name's space from the
    # text above, not images; its own rule places a beige line after images 30 below them - the template's beige line before a name line
    _po.insert_after(BeautifulSoup('<p class="mm-gl"> </p>', 'html.parser').p)
    _pc.insert_after(BeautifulSoup('<div class="mm-org-rule"></div>', 'html.parser').div)   # her 11:28: divider between the two rows
    _rm.insert_after(BeautifulSoup('<div class="mm-org-rule"></div>', 'html.parser').div)   # her 11:29: divider below the Munari images
    # her edit 11:30: 40 above the three "order suggested" lines
    for _st in ('\u201cHere\u2019s the order suggested', 'Here\u2019s the order (introducing', 'This order was suggested in the post'): _find_p(_st)['data-gap'] = '40'
    # review fault 11: the letter groups never split on phones
    for _p in main.find_all('p', class_='res-desc'):
        if _p.find('span', class_='mm-lsp') is not None and re.fullmatch(r'[a-z ]+', ''.join(x for x in _p.strings)) is not None:
            _groups = ''.join(_p.strings).split('\u00a0') if False else None
    for _p in main.find_all('p', class_='res-desc'):
        _txt = [x for x in _p.contents if isinstance(x, NavigableString)]
        if _txt and all(re.fullmatch(r'[a-z \u00a0]+', str(x)) for x in _txt) and _p.find('span', class_='mm-lsp') is not None:
            for x in _txt:
                sp = BeautifulSoup('<span class="mm-nw"></span>', 'html.parser').span; sp.string = str(x); x.replace_with(sp)
    # owner 23 Dec 21:44 (Word compare): the three letter lines - each group starts on Word's tab grid (two default tabs of 36 pt = 72 pt
    # of the 540 pt text width, the same columns on all three lines) and the letters keep Word's own spacing (no-break space + space)
    _wl = [x.text for x in D.paragraphs if '\t' in x.text and re.fullmatch(r'[a-z \u00a0\t]+', x.text.strip()) and len(x.text.replace(' ', '').replace('\u00a0', '').replace('\t', '')) > 20]
    _pl = [q for q in main.find_all('p', class_='res-desc') if q.find('span', class_='mm-nw') is not None and re.fullmatch(r'[a-z \u00a0]+', q.get_text().strip())]
    assert len(_wl) == 3 and len(_pl) == 3, (len(_wl), len(_pl))
    for _q, _w in zip(_pl, _wl):
        _gs = [g.strip(' \u00a0').replace('   ', '\u00a0\u00a0 ').replace('  ', '\u00a0 ').replace('\u00a0 \u00a0', '\u00a0 ') for g in _w.split('\t') if g.strip(' \u00a0')]
        _q.clear(); _q['class'] = ['res-desc', 'mm-tabs']
        for _g in _gs:
            _sp = BeautifulSoup('<span class="mm-tab"></span>', 'html.parser').span; _sp.string = _g; _q.append(_sp); _q.append(BeautifulSoup('<span class="mm-lsp"> </span>', 'html.parser').span)   # between groups: the template's own letter-group space (it was there before)   # a group longer than its tab space still ends with Word's letter gap before the next
    report.append(('settings', 'letter groups on Word\'s tab grid with Word\'s letter spacing', ''))
    # review fault 5: each row at her 150 (rows of one height made the three-image and ABC rows shrink with the widest row)
    for _fg in main.select('div.mm-row figure.ph'): _fg['style'] = re.sub(r'--hp:\s*\d+', '--hp:150', _fg.get('style', ''))   # rows 150 (her rule), not the converter's 180
    # (the template's main carries data-rows="one"; this page's own script takes it off before the rows are sized, so each row keeps her 150)
    # owner 23 Dec 21:40 "double the gap between those photos" (the three classroom images): the template's gap for that row doubled, the
    # row kept inside the text column - the same method as his Resources 4 edit of 22 Dec 19:38
    main.append(BeautifulSoup("""<script id="mm-24dec-gap-js">(function(){/* owner 24 Dec 08:30 "increase the gap between each photo by 50%" (the French class row, the page's last row) */
function gap(){if(innerWidth<=640)return;var rs=document.querySelectorAll('main .mm-row');var row=rs[rs.length-1];if(!row||!row.style.gap)return;if(!row.__mo&&window.MutationObserver){row.__mo=new MutationObserver(function(){gap()});row.__mo.observe(row,{attributes:true,attributeFilter:['style']});}
var g=parseFloat(row.style.gap);if(row.getAttribute('data-mmg')!==String(g)){var fs=row.querySelectorAll('figure'),wf=0;[].forEach.call(fs,function(x){wf+=x.getBoundingClientRect().width});var av=row.parentElement.clientWidth,mx=fs.length>1?(av-wf)/(fs.length-1):g;var n=+Math.max(g,Math.min(g*1.5,mx-0.5)).toFixed(2);row.style.gap=n+'px';row.setAttribute('data-mmg',String(n));}}
document.addEventListener('DOMContentLoaded',gap);addEventListener('load',gap);addEventListener('resize',function(){setTimeout(gap,300)});[500,1500,3000].forEach(function(t){setTimeout(gap,t)});})();</script>""", 'html.parser').script)
    main.append(BeautifulSoup("""<script id="mm-23dec-gap-js">(function(){
function gap(){if(innerWidth<=640)return;var r=document.querySelector('main img[src="images/008-480.jpg"]');if(!r)return;var row=r.closest('.mm-row');if(!row||!row.style.gap)return;if(!row.__mo&&window.MutationObserver){row.__mo=new MutationObserver(function(){gap()});row.__mo.observe(row,{attributes:true,attributeFilter:['style']});}
var g=parseFloat(row.style.gap);if(row.getAttribute('data-mmg')!==String(g)){var fs=row.querySelectorAll('figure'),wf=0;[].forEach.call(fs,function(x){wf+=x.getBoundingClientRect().width});var av=row.parentElement.clientWidth,mx=fs.length>1?(av-wf)/(fs.length-1):g;var n=+Math.max(g,Math.min(g*2,mx-0.5)).toFixed(2);row.style.gap=n+'px';row.setAttribute('data-mmg',String(n));}}
document.addEventListener('DOMContentLoaded',gap);addEventListener('load',gap);addEventListener('resize',function(){setTimeout(gap,300)});[500,1500,3000].forEach(function(t){setTimeout(gap,t)});})();</script>""", 'html.parser').script)
    main.append(BeautifulSoup('<script id="mm-rows-js">(function(){var m=document.querySelector("main");if(m)m.removeAttribute("data-rows")})();</script>', 'html.parser').script)
    main.append(BeautifulSoup("""<script id="mm-namc-js">(function(){var cv=document.createElement('canvas').getContext('2d');
function capTop(el){var s=getComputedStyle(el);cv.font=s.fontStyle+' '+s.fontWeight+' '+s.fontSize+' '+s.fontFamily;var k=cv.measureText('H'),r=document.createRange();r.selectNodeContents(el);var q=[].filter.call(r.getClientRects(),function(x){return x.width>1})[0];return q.top+(q.height-(k.fontBoundingBoxAscent+k.fontBoundingBoxDescent))/2+k.fontBoundingBoxAscent-k.actualBoundingBoxAscent}
function textRight(el){var r=document.createRange(),w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),n,m=-1e9;while((n=w.nextNode())){if(!n.nodeValue.trim())continue;r.selectNodeContents(n);[].forEach.call(r.getClientRects(),function(q){if(q.width)m=Math.max(m,q.right)})}[].forEach.call(el.querySelectorAll('a.pdf'),function(a){m=Math.max(m,a.getBoundingClientRect().right)});return m}
function go(){var f=document.getElementById('mm-namc');if(!f)return;if(innerWidth<=640){f.style.removeProperty('margin-top');f.style.removeProperty('margin-right');return}
var e=f.parentElement,h=e.querySelector('h3'),im=f.querySelector('.pim');f.style.setProperty('margin-right','0px','important');
for(var k=0;k<2;k++){var cur=parseFloat(f.style.marginTop)||0;f.style.setProperty('margin-top',(cur+capTop(h)-im.getBoundingClientRect().top).toFixed(1)+'px','important')}
var right=e.getBoundingClientRect().right,tr=-1e9;[].forEach.call(e.children,function(c){if(c!==f)tr=Math.max(tr,textRight(c))});
var w=im.getBoundingClientRect().width;f.style.setProperty('margin-right',Math.max(0,(right-tr-w)/2).toFixed(1)+'px','important')}
var T=[];function later(){T.forEach(clearTimeout);T=[300,1000,2500,5000,8000,11000].map(function(ms){return setTimeout(go,ms)})}later();document.addEventListener('DOMContentLoaded',function(){T.push(setTimeout(function(){try{(typeof go2==='function'?go2:go)()}catch(e){}},0))});addEventListener('load',later);addEventListener('resize',later)})();</script>""", 'html.parser').script)
    main.append(BeautifulSoup("""<script id="mm-ogham-js">(function(){var ST=document.createElement('style');ST.id='mm-ogham-css';document.head.appendChild(ST);var MT=0,MR=0;function put(){ST.textContent='@media (min-width:641px){html body main #mm-ogham{margin-top:'+MT.toFixed(1)+'px !important;margin-right:'+MR.toFixed(1)+'px !important}}'}
function textBox(el){var r=document.createRange(),w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),n,R=-1e9,B=-1e9;while((n=w.nextNode())){if(!n.nodeValue.trim())continue;r.selectNodeContents(n);[].forEach.call(r.getClientRects(),function(q){if(q.width){R=Math.max(R,q.right);B=Math.max(B,q.bottom)}})}return [R,B]}
function go(){var f=document.getElementById('mm-ogham');if(!f)return;if(innerWidth<=640){return}
var e=f.parentElement,p=e.querySelector('p.res-desc'),im=f.querySelector('.pim');MR=0;put();
var cv=document.createElement('canvas').getContext('2d'),s=getComputedStyle(p);cv.font=s.fontStyle+' '+s.fontWeight+' '+s.fontSize+' '+s.fontFamily;var k=cv.measureText('Hg');
for(var i=0;i<4;i++){var tb=textBox(p),r=document.createRange();r.selectNodeContents(p);var ls=[].filter.call(r.getClientRects(),function(q){return q.width>1}),q=ls[ls.length-1];
var bot=q.top+(q.height-(k.fontBoundingBoxAscent+k.fontBoundingBoxDescent))/2+k.fontBoundingBoxAscent+k.actualBoundingBoxDescent;MT=MT+bot-im.getBoundingClientRect().bottom;put()}
var right=e.getBoundingClientRect().right,tr=textBox(p)[0],w=im.getBoundingClientRect().width;MR=Math.max(0,(right-tr-w)/2);put()}
function go2(){go();go();var f=document.getElementById('mm-ogham');if(!f||innerWidth<=640)return;/* 23 Dec 2026: the text above (Hypotheses) now runs full width - the chart never rises into it */var pv=f.parentElement.previousElementSibling;while(pv&&!pv.textContent.trim())pv=pv.previousElementSibling;if(pv){var gap=textBox(pv)[1]+30-f.querySelector('.pim').getBoundingClientRect().top;var h0=f.parentElement.querySelector('h3'),cg=parseFloat(h0.getAttribute('data-gap'))||50,ng=Math.max(50,Math.round(cg+gap));if(Math.abs(ng-cg)>1){h0.setAttribute('data-gap',String(ng));setTimeout(function(){dispatchEvent(new Event('resize'))},50)}}var p=f.parentElement.querySelector('p.res-desc'),r=document.createRange();r.selectNodeContents(p);var n=[].filter.call(r.getClientRects(),function(q){return q.width>1}).map(function(q){return Math.round(q.bottom/12)});/* owner 24 Dec 08:32: bottom level with the last line at every width - no reset when the line wraps */var e=f.parentElement;e.style.removeProperty('padding-bottom');var ov=f.getBoundingClientRect().bottom-e.getBoundingClientRect().bottom;if(ov>0)e.style.setProperty('padding-bottom',ov.toFixed(1)+'px','important')}
var T=[];function later(){T.forEach(clearTimeout);T=[300,1000,2500,5000,8000,11000].map(function(ms){return setTimeout(go2,ms)})}later();document.addEventListener('DOMContentLoaded',function(){T.push(setTimeout(function(){try{(typeof go2==='function'?go2:go)()}catch(e){}},0))});addEventListener('load',later);addEventListener('resize',later)})();</script>""", 'html.parser').script)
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

# her rules (7 Nov): images beside text 120 high; rows 150. The six words-and-badges line "What Order to Introduce Letters." with six PDF
# badges is one unbreakable unit and runs 55 past a 390 screen - on phones it may wrap between badges.
CSS = ('html body main p.mm-cl:has(+ div.mm-float){margin-bottom:14px !important}'   # owner 24 Dec 09:10 "increase the space above" the bureau typographique paragraph: the page's normal space between paragraphs (14 margin)
       'html body main p.mm-hyp{margin-top:-14px !important}html body main h3.mm-lwb{color:#0432FF !important}html body main h3.mm-lwb::after{display:none !important}@media (min-width:740px){html body main #mm-ogham ~ p.res-desc{white-space:nowrap}}'   # owner 24 Dec 08:31 / 08:33
       'main .res-entry.mm-mar + .res-entry.mm-mar > .res-item:first-child,main .res-entry + .res-entry.mm-wo > .res-item:first-child{margin-top:29.55px !important}'   # the Moveable Alphabet resources spaced as Resources 7's titles-with-text entries (its own rule)
       '@media (min-width:641px){html body main .mm-float:has(img[src*="021-480"],img[src*="022-480"],img[src*="023-480"],img[src*="024-480"],img[src*="025-480"]) .pim{width:160px !important;height:auto !important}}'   # owner 23 Dec 21:50 "make those five images 160 wide"
       '@media (min-width:641px){html body main p.mm-tabs{display:flex;flex-wrap:wrap}html body main p.mm-tabs{column-gap:24px}html body main p.mm-tabs .mm-tab{min-width:calc(13.333% - 24px);white-space:pre}html body main p.mm-tabs .mm-lsp{display:none}}'   # Word: groups every 72 pt of the 540 pt line
       '@media (max-width:640px){html body main p.mm-tabs{display:flex;flex-wrap:wrap;column-gap:24px}html body main p.mm-tabs .mm-tab{white-space:pre}html body main p.mm-tabs .mm-lsp{display:none}}'   # phones: groups wrap with no indent; 24 = the template's own letter-group space (mm-lsp)
       'main div.res-item.mm-ev + div.mm-float + p{margin-top:14px !important}'   # 23 Dec 2026: text after a heading keeps its 14 when an image stands between them (b12 looked at)
       '@media (min-width:641px){html body main .mm-float .pim{height:120px !important;width:auto !important}}'
       '@media (max-width:640px){html body main .mm-tkeep{white-space:normal !important}}'
       'html body main #mm-seldin .mm-blue{display:inline !important}'
       '@media (min-width:641px){html body main p{text-align:justify}}'   # review fault 6: her rule, justified at 641 and wider
       'html body main .mm-nw{white-space:nowrap}'
       '@media (min-width:641px){html body main .mm-row .pim{height:calc(min(var(--mh,153),150) * 1px) !important}}'   # rows at most 150 (her rule; the template sizes separate rows to 168)
       'html body main p.mm-shop{display:grid;grid-template-columns:12.5em auto;align-items:baseline}html body main p.mm-shop .mm-price{display:block}'
       '@media (max-width:640px){html body main p.mm-shop{grid-template-columns:auto}}')

# 23 Dec 2026 19:52: the Moveable Alphabet article (formerly 3.5.8, its own page) moved into this Word file - its page settings, as approved
# on that page today (concept list, drawn timeline arrows, CARTA link, images beside their text), run after this page's own
_P8 = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'the-moveable-alphabet.py'))
_POST3 = POST_MAIN
def POST_MAIN(main, s, report):
    _POST3(main, s, report)
    _P8['POST_MAIN'](main, s, report)
