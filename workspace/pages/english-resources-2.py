# 3.5.2 English Resources 2 - Oral Language - page settings (21 Dec 2026), made from English Resources 1's (pages/english-resources-1.py, from 8.4 Websites)
# Word: sent by the owner in the chat 21 Dec 2026 16:24 (2044645 bytes, sha256 bf134800...; not yet in Drive); PDF Drive 1vgMz7PGrsvC7ZDiUKO73gD7DRGIyFNLJ (24 Oct)
# Images: a language chart, a phonemes chart and divider lines - no children, so no faces step.
import re, os, sys, runpy

_H = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'books-by-montessori.py'))
_runs, _pieces_html, _esc, _res_item = _H['_runs'], _H['_pieces_html'], _H['_esc'], _H['_res_item']
BLUES, REDS = _H['BLUES'], _H['REDS']
GREENS = ('00B050',)

# Word and the PDF have a contents list (Word paragraphs 0-11, ending with a line picture): the template's own contents box
# ("Table of contents", owner preference) lists the green headings; Word's copy of the list is not repeated in the text.
TOC_END = 10   # Word paragraphs 0-10: the title (the hero's), Word's contents list and a blank line
TEXT_EDITS = [('Cherles Stuart University', 'Charles Sturt University'), ('University or Northern Iowa', 'University of Northern Iowa'), ('Erica Cartmill et al', 'Erica Cartmill et al.')]   # typos (owner 27 Oct), listed for her
KEEP_SPELLING = ['guarantee the rigor', 'other Organizing Ideas', 'as she emphasizes']   # inside quotations and a published title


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
            if h <= 10 and w >= 300: lines += 1   # this Word file's dividers are 1129 x 8 (8.4's were 4 high)
            else: photos += 1
        return lines, photos

    floats = [x.extract() for x in main.select('div.mm-float')]
    rows = [x.extract() for x in main.select('div.mm-row')]
    tables = [x.extract() for x in main.select('table')]   # Word's one table (after Word paragraph 112), put back at its place below
    report.append(('settings', 'tables from the converter kept', str(len(tables))))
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
        if i <= TOC_END: continue
        if i == 113 and tables:   # Word's table stands between paragraphs 112 and 113
            _tb = BeautifulSoup(str(tables.pop(0)), 'html.parser').table
            _hd = [th.get_text(' ', strip=True) for th in _tb.select('thead th')]
            for _tr in _tb.select('tbody tr'):
                for _k, _td in enumerate(_tr.find_all('td')):
                    if 0 < _k < len(_hd): _td['data-l'] = _hd[_k]
            close(); out.append(str(_tb)); report.append(('settings', 'table placed after Word paragraph 112', ''))   # Word's contents list and its line (the template's contents box lists the headings)
        if pending_rule:   # a line picture inside the text paragraph before (Word 92, after "The Little List"): the line after that paragraph
            close(); out.append('<div class="beige-rule mm-org-rule"></div>'); pending_rule = False
        pcs = _runs(p, qn)
        txt = ''.join(x[0] for x in pcs).strip()
        lines, photos = kind_of_images(p)
        if i == 30: photos = 0   # the language chart Word anchors on the red name line: it goes beside the quotation at 32 (else it lands in the entry above and covers text on phones, b7 at 390)
        if i == 31 and fi < len(floats):   # agent review 21 Dec, fault 11: straight after the red name line, as Word anchors it and live /websites/ places it
            add(str(floats[fi])); report.append(('settings', 'image beside text %d placed after the Wasik name line' % (fi + 1), '')); fi += 1
        if i == 160: lines = photos = 0   # Word anchors the phonemes image and the divider under Summary here; the PDF draws the divider above Resources (a beige line above a green heading is left out, owner 2 Nov 15:54) and the image beside the quotation at 162
        if i == 159 and fi < len(floats):   # owner 22 Dec 09:18: "align the top with the top of the line Phonological Awareness, Phonemic Awareness, Phonemes and Phoenicians"
            add(str(floats[fi])); report.append(('settings', 'image beside text %d placed at Word paragraph 159 (owner 09:18)' % (fi + 1), '')); fi += 1
        num = p._p.find('.//' + qn('w:numPr')) is not None
        if in_list and not num:
            add('<ol>%s</ol>' % ''.join('<li>%s</li>' % x for x in in_list)); in_list = []
        if photos:
            if txt and photos == 1 and fi < len(floats):   # an image beside its paragraph (Word anchors it there)
                add(str(floats[fi])); report.append(('settings', 'image beside text %d placed at Word paragraph %d' % (fi + 1, i), '')); fi += 1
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
        if txt.startswith('A chapter from their book'):   # black words with a blue book title inside: an ordinary line, not a title line (b1: 'A chapter f' / 'rom')
            add('<p class="res-desc">%s</p>' % _pieces_html(pcs)); continue
        if i in BLUE_HEADS:   # agent review fault 7: Word's blue sub-headings (an empty paragraph before each) are the template's blue headings
            close(); out.append('<h2>%s</h2>' % _strip_col(_pieces_html(pcs))); continue
        if i in LAB_LINES:   # agent review faults 2, 3, 6: Word's tab column - the label, then the rest in one column (the template's p.mm-hanglab / span.mm-lab)
            add(_lab_line(pcs, LAB_LINES[i])); continue
        if blue > 0.5:
            add(re.sub(r'<span class="res-title"><em>(.*?)</em></span>', r'<span class="res-title">\1</span>', _res_item(pcs), count=1)); continue   # titles upright, as Word (8.1's were italic)
        if p.runs and all((r.font.underline or not r.text.strip()) for r in p.runs) and not any(x[3] for x in pcs):
            add('<p class="mm-ul"><u>%s</u></p>' % _pieces_html(pcs)); continue   # the <u> as the converter writes it (build_page.py 20 Oct rule); the template underlines nothing by class
        if was_blank and entry is not None:
            # a plain line after Word's blank line inside an open entry ("Montessori Education", "Society of Antiquaries of London",
            # "They also have a selection ..."): an entry of its own, as Word and the PDF space it (2 Nov build 6 review, items 19 and NEW 3)
            close(); entry = []; report.append(('settings', 'a new entry after Word\'s blank line', txt[:40]))
        cls = ' class="res-desc"' if entry is not None else ''
        if any(r.text.strip() for r in p.runs) and all(r.bold for r in p.runs if r.text.strip()) and all(r.text.strip() == '' or r.bold for r in p.iter_inner_content() if hasattr(r, 'bold')):   # bold throughout in Word (Sample ... tasks, Rime, Rhyme, the APLC part lines): bold on the page
            add('<p%s><strong>%s</strong></p>' % (cls, _tabbed(pcs))); continue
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
    for _h in list(_sec.find_all('h2', class_='mm-hc-00B050', recursive=False)):
        if _h.previous_sibling is None: continue
        _new = BeautifulSoup('<section class="section"></section>', 'html.parser').section
        _cur.insert_after(_new); _cur = _new
        _x = _h
        while _x is not None:
            _n = _x.next_sibling
            if _x is not _h and getattr(_x, 'name', None) == 'h2' and 'mm-hc-00B050' in (_x.get('class') or []): break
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
    for h in main.select('h2.mm-hc-00B050'):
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
    # format check against Word (21 Dec b11): the book title in the Antonacci line is italic in Word; "rhyme" and "rime" in the
    # Rhyme paragraph are underlined in Word
    _bt = [sp for sp in main.select('p.res-desc span.mm-blue') if sp.find_parent('p') is not None and 'A chapter from their book' in sp.find_parent('p').get_text()]
    assert _bt, 'book title spans'
    for sp in _bt:
        _em = BeautifulSoup('<em></em>', 'html.parser').em; _em.string = sp.get_text(); sp.clear(); sp.append(_em)
    _k = 0
    for _p in main.find_all('p'):
        if 'all rhyme but do not contain the same rime' not in _p.get_text(): continue
        for _t in list(_p.find_all(string=True)):
            if 'all rhyme but do not contain the same rime' in _t:
                _h = str(_t).replace('&', '&amp;').replace('<', '&lt;').replace('all rhyme but do not contain the same rime', 'all <u>rhyme</u> but do not contain the same <u>rime</u>')
                _f = BeautifulSoup(_h, 'html.parser'); _nodes = list(_f.contents)
                for _n in _nodes: _t.insert_before(_n)
                _t.extract(); _k += 1
    assert _k == 1, ('rhyme/rime underline', _k)
    # the Yopp line's 'PDF' stays plain blue text, as Word (it has no link there; review 2: a badge that goes nowhere is a fault)
    # agent review fault 8: two PDF links in Word point to files on the owner's Mac (file:///Users/mac/...); the same documents on their
    # publishers' sites (found 21 Dec 2026 - owner 19:03: "find them yourself")
    _fx = {'A Froebelian Approach - Singing with Young Children': 'https://files.froebel.org.uk/production/documents/pamphlets/FT_Singing-with-young-children_pamphlet_Nov25.pdf',
           'The Alphabetic Principle: Linking Sounds to Letters': 'https://improvingliteracy.org/wp-content/uploads/2025/08/ncil-the-alphabetic-principle_-linking-sounds-to-letters.pdf'}
    _n = 0
    for _a in main.select('a[href^="file:"]'):
        _ln = _a.find_parent(['div', 'p']).get_text(' ', strip=True)
        for _k, _u in _fx.items():
            if _k in _ln: _a['href'] = _u; _n += 1
    assert _n == 2 and not main.select('a[href^="file:"]'), ('file links', _n)
    # review 2, fault 7: the heading under the table stood 12.8 below the table's bottom line - the template's gap script counts its 40 from
    # the last text in the table (b18, measured at 1440 and 768: 12.8, 12.7). 40 from the line: the gap the script keeps, 40 + 27.2
    _tb = main.find('table')
    _h = _tb.find_next_sibling()
    assert _h is not None and _h.name == 'h2', ('heading after the table', _h)
    _h['data-gap'] = '65.7'   # review 3: 67.2 gave 41.5 from the drawn line (the box edge is 2 below it)
    # review 3: on phones the Yopp line's plain "PDF" stands 24 after its title, as the badges do (Word has two tabs there); 20.5 + the word space = 24, measured
    _yp = [m for m in main.select('div.res-item > span.meta') if m.get_text(strip=True) == 'PDF' and 'A Test for Assessing Phonemic Awareness' in m.parent.get_text()]
    assert len(_yp) == 1, ('Yopp PDF', len(_yp))
    _yp[0]['class'] = _yp[0].get('class', []) + ['mm-yopp']
    # review 4, N1: the title's last word and its plain "PDF" kept together (as the template's mm-tkeep does for a.pdf badges), so "PDF" never stands alone on a line
    _it = _yp[0].parent; _tt = _it.find('span', class_='res-title'); _tx = _tt.get_text()
    _i = _tx.rstrip().rfind(' ')
    # inside the title span, so the title stays one flex item at 641+ (b26 at 1440: the kept word stood 24 apart, as its own item)
    _tt.string = _tx[:_i + 1]
    _kp = BeautifulSoup('<span class="mm-keep">%s</span>' % _tx[_i + 1:].strip(), 'html.parser').span
    _tt.append(_kp)
    for _n in list(_tt.next_siblings):
        if isinstance(_n, NavigableString) and not _n.strip(): _n.extract()
    _kp.append(_yp[0].extract())
    _yp[0].insert_before(BeautifulSoup('<span class="mm-tsp"> </span>', 'html.parser').span)   # review 5: a real space for copying and screen readers, as the template's mm-tsp (no width)
    # owner 22 Dec 2026 09:14-09:15, her edits on the preview (page only):
    #  "Increase the space above Songs, Rhymes and Finger Plays ... and also above A Froebelian Approach - Singing with Young Children."
    #  "Oral Language & Storytelling Part 1 - What is Oral Language? make this blue and none of it in bold and increase the space above it"
    #  "The ELAL Curriculum and Oral Language make this blue not bold"
    #  "Neurological and Developmental Foundations of Speech Acquisition. / Children's Consonant Acquisition in 27 Languages ... Increase the space before these"
    #  More space = 40 (as her Maitri edit on English Resources 1); blue = #0432FF, the titles' blue.
    def _blk(start):
        r = [e for e in main.find_all(['div', 'p']) if e.get_text(' ', strip=True).startswith(start) and e.name in ('div', 'p') and ('res-item' in (e.get('class') or []) or e.name == 'p')]
        assert len(r) == 1, (start, len(r)); return r[0]
    for _st in ('Songs, Rhymes and Finger Plays', 'A Froebelian Approach', 'Neurological and Developmental Foundations', 'Children’s Consonant Acquisition in 27',
                'Oral Language & Storytelling Part 1',
                'Supporting Phonemic Awareness Development', 'Children’s Speech and Language Therapy', 'What is phonemic awareness?'):   # + 22 Dec 11:20 "What is phonemic awareness? - increase the space above this"   # + 09:18 "and this one: Children's Speech and Language Therapy"   # + owner 09:18: "Supporting Phonemic Awareness Development In The Classroom - increase the space above this line"
        _blk(_st)['data-gap'] = '40'
    _pt = _blk('Oral Language & Storytelling Part 1')
    for _b in _pt.find_all(['strong', 'b']): _b.unwrap()
    _pt.find('span', class_='mm-lab')['class'] = ['mm-lab', 'mm-ownblue']
    _el = _blk('The ELAL Curriculum and Oral Language')
    for _b in _el.find_all(['strong', 'b']): _b.unwrap()
    _el['class'] = (_el.get('class') or []) + ['mm-ownblue']
    _el['data-gap'] = '40'   # review 8, fault 4: its space above stays 40, as before her edit (she asked only for blue, not bold)
    # review 8, faults 3 and 7: the Reading Doctor title stays a title (res-item, as before), only its place beside the image changed
    _rt = [q for q in main.select('p.res-desc') if q.get_text(strip=True).startswith('Phonological Awareness, Phonemic Awareness, Phonemes and Phoenicians')]
    assert len(_rt) == 1, ('Reading Doctor title', len(_rt))
    _nd = BeautifulSoup('<div class="res-item"><span class="res-title"></span></div>', 'html.parser').div
    for _c in list(_rt[0].contents): _nd.span.append(_c.extract())
    _rt[0].replace_with(_nd)
    # owner 22 Dec 09:18: the spoon image's top level with the top of the Reading Doctor title line. The template's side-image script
    # aligns a side image with the first line of text after a title, never the title (20 Oct rule), and redoes it for 9 s after load and
    # on every resize; so a small page script lifts the image by the measured distance (a negative margin, so the text below is not
    # narrowed beside an empty space - b37 looked at: Reading Rockets squeezed under a transform-lifted image), 641 and wider.
    _f = main.select('div.mm-float')
    assert len(_f) == 2
    _f[1]['id'] = 'mm-spoon'
    # owner 22 Dec 11:20 (screenshot of the world languages image): "centre this image on this space" - the same space above and below it,
    # between the last line of the Erica Cartmill text and the Yasemin Aydogan entry. Kept out of the template's first-text-line rule
    # (mm-fitlines, as the spoon); a small script, run once the template's spacing has settled and again after a resize, sets the offset.
    _f[0]['id'] = 'mm-world'; _f[0]['class'] = _f[0].get('class', []) + ['mm-fitlines']
    main.append(BeautifulSoup("""<script id="mm-world-js">(function(){var cv=document.createElement('canvas').getContext('2d');
function m(el){var s=getComputedStyle(el);cv.font=s.fontStyle+' '+s.fontWeight+' '+s.fontSize+' '+s.fontFamily;return cv.measureText('H')}
function lines(el){var r=document.createRange();r.selectNodeContents(el);return [].filter.call(r.getClientRects(),function(x){return x.width>1})}
function capTop(el){var q=lines(el)[0],k=m(el);return q.top+(q.height-(k.fontBoundingBoxAscent+k.fontBoundingBoxDescent))/2+k.fontBoundingBoxAscent-k.actualBoundingBoxAscent}
function base(el){var l=lines(el),q=l[l.length-1],k=m(el);return q.top+(q.height-(k.fontBoundingBoxAscent+k.fontBoundingBoxDescent))/2+k.fontBoundingBoxAscent}
function go(){var f=document.getElementById('mm-world');if(!f)return;if(innerWidth<=640){f.style.removeProperty('margin-top');return}
var e=f.closest('.res-entry'),up=e.previousElementSibling,dn=e.nextElementSibling&&e.nextElementSibling.nextElementSibling;if(!up||!dn)return;
var a=up.querySelector('p.res-desc:last-of-type')||up.lastElementChild,b=dn.querySelector('h3');var im=f.querySelector('.pim');
for(var k=0;k<6;k++){var A=base(a),B=capTop(b),r=im.getBoundingClientRect(),want=A+(B-A-r.height)/2,cur=parseFloat(f.style.marginTop)||0;f.style.setProperty('margin-top',(cur+want-r.top).toFixed(1)+'px','important')}}
var T=[];function later(){T.forEach(clearTimeout);T=[300,1000,2500,5000,8000,11000,13000].map(function(ms){return setTimeout(go,ms)})}later();document.addEventListener('DOMContentLoaded',function(){setTimeout(go,0)});addEventListener('load',later);addEventListener('resize',later)})();</script>""", 'html.parser').script)
    # b40 review: the template's photo-align script (20 Oct: level with the first text line after the title) fought every lift.
    # mm-fitlines, the template's own exception class, takes this one image out of that script (its centring between beige lines
    # applies only between two beige lines, which this entry does not have); the image then stands where the flow puts it, 16.3 above
    # the title's capitals at every width (measured 1440-641), so a fixed 16.3 down puts it level - her 22 Dec 09:2x words.
    _f[1]['class'] = _f[1].get('class', []) + ['mm-fitlines']
    _nx = _f[1].find_parent('div', class_='res-entry').find_next_sibling('div', class_='res-entry')
    _nx['id'] = 'mm-after-spoon'   # b38 review fault 2: at 1440 the image ran beside the next entry's name - that entry starts below it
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



# 21 Dec 2026 (owner 18:33: "rebuild resources 2 so it matches the resources template"): no page CSS - the template's own look
# the one change to the template's look: the comparison table, wider than a phone screen, scrolls inside its own box so the page
# does not scroll sideways (b9 preview check: 442 wide at 390; the template has no rule for tables on phones)
# images beside text 120 high (her rule, 7 Nov 2026, "every page" - newer than the template's 150)
# the table's header row and first column blue, as Word (0432FF) and the PDF (agent review fault 5)
CSS = ('main table.mm-table{display:block;overflow-x:auto;max-width:100%}'
       'main table.mm-table th,main table.mm-table td:first-child{color:#0432FF !important}'
       # 641 and wider: each group's label column (its widest label + 24) and the hanging indent under it (review 2, new fault 1); phones: the template's own label rule
       '@media (min-width:641px){main p.mm-hanglab[data-lab]{padding-left:var(--lab) !important;text-indent:calc(-1 * var(--lab)) !important}'
       'main p.mm-hanglab[data-lab] .mm-lab{min-width:var(--lab) !important}}'
       'main p.mm-hanglab a.pdf,main p.mm-hanglab .mm-lab{text-indent:0 !important}'
       'main span.meta.mm-yopp{margin-left:24px !important}main .res-title .mm-keep > .mm-tsp{font-size:0 !important}'   # review 6: the space has no width, as the template's own mm-tsp   # the badge does not take the hanging indent (b15 overlap)
       # where the line is too narrow for the column - phones, and the APLC lines up to 830 (their labels are long) - the links go on the line
       # under the label, at the margin (b20: badges 24 in from the margin at 390; the page 646 wide at 641)
       '@media (max-width:640px){main p.mm-hanglab .mm-keep{display:block}main p.mm-hanglab .mm-keep > a:first-child{margin-left:0 !important}}'
       '@media (min-width:641px) and (max-width:830px){main p.mm-hanglab[data-lab="aplc"]{padding-left:0 !important;text-indent:0 !important}'
       'main p.mm-hanglab[data-lab="aplc"] .mm-lab{min-width:0 !important}main p.mm-hanglab[data-lab="aplc"] .mm-keep{display:block}'
       'main p.mm-hanglab[data-lab="aplc"] .mm-keep > a:first-child{margin-left:0 !important}}'
       '@media (min-width:641px){html body main .mm-float .pim{height:clamp(120px,calc((100vw - 300px) * 0.2193),250px) !important;width:auto !important}}'   # owner 09:40: "have the images be dynamic" - 250 on wide screens, shrinking with the column, never under 120; phones as the template
       'html body main .mm-ownblue{color:#0432FF !important}'   # her 09:14-09:15 blue lines
       'html body main table.mm-table th{text-align:left !important}'
       '@media (min-width:641px){html body main #mm-spoon .pim{height:clamp(120px,calc((100vw - 300px) * 0.1754),200px) !important}html body main #mm-spoon{margin-top:16.3px !important;padding-bottom:9px !important}html body main #mm-after-spoon{clear:right}}')   # owner 09:17: "don't centre Phonological Awareness Phonemic Awareness Phonics, align them to the left"   # owner 22 Dec 09:13: "make them each 250 high" (page only)


# agent review 21 Dec (b12): Word's blue sub-headings and its tab-column lines
BLUE_HEADS = (114, 122, 128, 139, 149)
LAB_LINES = {}
for _g, _ix in (('tasks', (117, 118, 119, 120, 121)), ('phon', (131, 132, 133, 134, 135)), ('phonics', (143, 144, 145, 146)),
                ('aplc', (85, 88, 89, 90, 91, 92, 93))):
    for _i in _ix: LAB_LINES[_i] = _g
LAB_EM = {'aplc': 26.5, 'tasks': 13.5, 'phon': 11, 'phonics': 16.5}   # widest label of each group at 1440 (b13: 453, 212, 173, 270 px) + 24, in em of 18 px - one column per group, as Word's tab stops


def _lab_line(pcs, grp):
    lab, rest = [], []; seen = False
    for x in pcs:
        if x[0] == '\t': seen = True; continue
        (rest if seen else lab).append(x)
    while lab and not lab[-1][0].strip(): lab.pop()
    rh = []   # the rest: words, then each link (PDF badge or Video) apart by the template's 24 px spacer
    i = 0
    while i < len(rest):
        t, col, it, href, sup = rest[i]
        if href:
            j = i; acc = ''
            while j < len(rest) and rest[j][3] == href: acc += rest[j][0]; j += 1
            core = acc.strip()
            rh.append('<a class="pdf" href="%s" rel="noopener" target="_blank">PDF</a>' % _esc(href) if core == 'PDF' else '<a href="%s" rel="noopener" target="_blank">%s</a>' % (_esc(href), _esc(core)))
            i = j; continue
        j = i
        while j < len(rest) and not rest[j][3]: j += 1
        w = _pieces_html(rest[i:j]).strip()
        if w: rh.append(w)
        i = j
    st = (' data-lab="%s" style="--lab:%sem"' % (grp, LAB_EM[grp])) if grp in LAB_EM else ''   # data-lab: scripts rewrite style, so the selectors read data-lab
    # the rest kept together (span.mm-keep): on phones it moves whole to the next line at the margin, never a spacer or one link alone (review 2, faults 2)
    rest_h = '<span class="mm-lsp"> </span>'.join(rh)
    if '<a' in rest_h: rest_h = '<span class="mm-keep">%s</span>' % rest_h
    return '<p class="mm-hanglab"%s><span class="mm-lab">%s</span>%s</p>' % (st, _pieces_html(lab).strip(), rest_h)
