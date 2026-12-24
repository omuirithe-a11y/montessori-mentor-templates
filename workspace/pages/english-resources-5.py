# 3.5.5 English Resources 5 - The Pink, Blue and Green Series - page settings (22 Dec 2026), made from English Resources 4's settings (the same
# Resources-template entry style), with Resources 4's page-only edits left out.
# Word: /home/claude/r5/src/3.5.5.docx (Drive). Faces: round 1 sheet; preview from the round 1 images (START-HERE section 4).
import re, os, sys, runpy

_H = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'books-by-montessori.py'))
_runs, _pieces_html, _esc, _res_item = _H['_runs'], _H['_pieces_html'], _H['_esc'], _H['_res_item']

# 22 Dec 2026 (Resources 5, first preview looked at against Word and the PDF): Word's bold is kept (the shared helpers drop it; owner:
# text weight 400 unless Word marks it bold), and Word's pink (FF40FF) and green (17A23A) words keep their colours ("Pink", "Green").
# Local copies of the two helpers, used by this page only; each piece carries a .b flag beside its five fields.
class _P(list):
    b = False
def _runs(p, qn):
    rels = {r.rId: r.target_ref for r in p.part.rels.values() if r.is_external}
    out = []
    def rp(r, k):
        e = r.find(qn('w:rPr')); x = e.find(qn(k)) if e is not None else None
        if x is None: return None
        return x.get(qn('w:val')) or 'true'
    def walk(el, href):
        for c in el:
            if c.tag == qn('w:hyperlink'): walk(c, rels.get(c.get(qn('r:id'))))
            elif c.tag == qn('w:r'):
                col = (rp(c, 'w:color') or '').upper(); it = rp(c, 'w:i') not in (None, '0', 'false')
                sup = rp(c, 'w:vertAlign') == 'superscript'; bd = rp(c, 'w:b') not in (None, '0', 'false')
                for x in c:
                    t = {qn('w:t'): None, qn('w:tab'): '\t', qn('w:br'): '\n'}
                    if x.tag in t:
                        q = _P([x.text or '' if t[x.tag] is None else t[x.tag], col, it, href, sup]); q.b = bd; out.append(q)
            elif c.tag in (qn('w:smartTag'), qn('w:ins'), qn('w:fldSimple')): walk(c, href)
    walk(p._p, None)
    return out
_XCOL = {'FF40FF': '#FF40FF', '17A23A': '#17A23A'}
def _pieces_html(pcs):
    html = []; i = 0
    B = lambda q: getattr(q, 'b', False)
    while i < len(pcs):
        t, col, it, href, sup = pcs[i]
        if href:
            txt = ''; j = i
            while j < len(pcs) and pcs[j][3] == href: txt += pcs[j][0]; j += 1
            core = txt.strip(); lead = ' ' if txt[:1].isspace() else ''; tail = ' ' if txt[-1:].isspace() and len(txt) > 1 else ''
            cls = ' class="pdf"' if core == 'PDF' else ''
            inner = '<em>%s</em>' % _esc(core) if pcs[i][2] and core != 'PDF' else _esc(core)
            if B(pcs[i]) and core != 'PDF': inner = '<strong>%s</strong>' % inner
            if pcs[i][1] in _XCOL and core != 'PDF': inner = '<span style="color:%s">%s</span>' % (_XCOL[pcs[i][1]], inner)
            html.append('%s<a%s href="%s" rel="noopener" target="_blank">%s</a>%s' % (lead, cls, _esc(href), inner, tail)); i = j; continue
        if t in ('\t', '\n'): html.append(' ' if t == '\t' else '<br/>'); i += 1; continue
        txt = t; j = i + 1
        while j < len(pcs) and not pcs[j][3] and pcs[j][0] not in ('\t', '\n') and pcs[j][1] == col and pcs[j][2] == it and pcs[j][4] == sup and B(pcs[j]) == B(pcs[i]): txt += pcs[j][0]; j += 1
        core = txt.strip(); lead = txt[:len(txt) - len(txt.lstrip())]; tail = txt[len(txt.rstrip()):]
        if not core: html.append(' ' if txt else ''); i = j; continue
        h = _esc(core)
        if it: h = '<em>%s</em>' % h
        if sup: h = '<sup>%s</sup>' % h
        if B(pcs[i]): h = '<strong>%s</strong>' % h
        if col in BLUES: h = '<span class="mm-blue">%s</span>' % h
        elif col in REDS: h = '<span class="mm-hc-EE0000">%s</span>' % h
        elif col in _XCOL: h = '<span style="color:%s">%s</span>' % (_XCOL[col], h)
        html.append((' ' if lead else '') + h + (' ' if tail else '')); i = j
    return re.sub(r' {2,}', ' ', ''.join(html)).strip()
_res_item.__globals__['_pieces_html'] = _pieces_html   # the shared title-line helper uses this page's copy too
BLUES, REDS = _H['BLUES'], _H['REDS']
GREENS = ('00B050',)

# Word and the PDF have a contents list (Word paragraphs 0-11, ending with a line picture): the template's own contents box
# ("Table of contents", owner preference) lists the green headings; Word's copy of the list is not repeated in the text.
TOC_END = 0   # Word paragraph 0 is the title (the hero's); Word has no contents list
# typos corrected (owner 27 Oct: correct all typos; listed for her)
TEXT_EDITS = [('They PBG scheme needs', 'The PBG scheme needs'), ('the same in the PGB scheme', 'the same in the PBG scheme')]   # typos (owner 27 Oct: correct all typos; listed for her)
KEEP_SPELLING = ['find humor in', 'practiced continuously', 'any reading program']   # quoted (Foresight Montessori's own words, US spelling): quoted words stay as they are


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

    floats = [x.extract() for x in main.select('div.mm-float')]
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
    blank = False   # an empty Word paragraph just before (2 Nov review: Word's blank line between entries starts a new entry)
    for i, p in enumerate(paras):
        if i <= TOC_END: continue   # Word's contents list and its line (the template's contents box lists the headings)
        if pending_rule:   # a line picture inside the text paragraph before (Word 92, after "The Little List"): the line after that paragraph
            close(); out.append('<div class="beige-rule mm-org-rule"></div>'); pending_rule = False
        pcs = _runs(p, qn)
        txt = ''.join(x[0] for x in pcs).strip()
        lines, photos = kind_of_images(p)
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
            _tb = next((k for k, x in enumerate(pcs) if x[0] == '\t' and ''.join(y[0] for y in pcs[:k]).strip()), None)
            if _tb is not None:   # 22 Dec (Resources 5): "Pink Series Sequence of Materials" - Word's blue first words, a tab, then the rest (two columns, as the PDF)
                in_list.append('<span class="mm-seq-a">%s</span> <span class="mm-seq-b">%s</span>' % (_pieces_html(pcs[:_tb]), _pieces_html(pcs[_tb + 1:]))); continue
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
    # --- 22 Dec, first preview (b1) looked at against Word and the PDF ---------------------------------------------------
    # the sequence list's two columns (the PDF's tab stop) at 641 px and wider; on phones one run of text
    main.append(BeautifulSoup('<style id="mm-seq-css">@media (min-width:641px){main li .mm-seq-a{display:inline-block;min-width:11.5em}}</style>', 'html.parser').style)
    # Word's tabs between links on one line ("Pink  Blue  Green", "Blue Series here  Green Series here"): 24 apart, the template's badge gap
    for _p in main.find_all(['p', 'div']):
        _as = _p.find_all('a', recursive=True)
        _txt = [a.get_text().strip() for a in _as]
        if _txt[-3:] == ['Pink', 'Blue', 'Green'] or 'Green Series here' in _txt:
            for _a in (_as if _txt[-3:] == ['Pink', 'Blue', 'Green'] else _as[1:]): _a['class'] = (_a.get('class') or []) + ['mm-tabgap']
            _grp = _as[-3:] if _txt[-3:] == ['Pink', 'Blue', 'Green'] else _as[1:]
            if not _p.find('span', class_='mm-pbg'):   # the tab-spaced links stay together on a line of their own on phones
                _g = BeautifulSoup('<span class="mm-pbg" style="white-space:nowrap"></span>', 'html.parser').span; _grp[0].insert_before(_g)
                for _x in list(_g.next_siblings):
                    _g.append(_x.extract())
                    if _x is _grp[-1]: break
    main.append(BeautifulSoup('<style id="mm-tabgap-css">main a.mm-tabgap{margin-left:24px}@media (max-width:640px){main .mm-pbg{display:block}}</style>', 'html.parser').style)
    # The Helpful Garden's 18 presentations and the movable alphabet: each image beside its own bold heading, on the right, its top level
    # with the heading (the PDF); each heading starts below the image before it (clear), so no image slides beside the next presentation
    _hd = [p for p in main.select('p.res-desc') if re.match(r'(Printable Movable Alphabet$|\d{1,2}\. )', p.get_text().strip())]
    if _hd:
        _ent = _hd[0].find_parent('div', class_='res-entry'); _prev = _ent.find_previous_sibling('div', class_='res-entry')
        _fl = ([f for f in _prev.select('div.mm-float')][-1:] if _prev else []) + _ent.select('div.mm-float')
        assert len(_fl) == len(_hd) == 19, (len(_fl), len(_hd))
        for _f, _h in zip(_fl, _hd):
            # each image straight before its own bold heading (the template floats it right, top level with the heading); with Word's
            # bold back, the template's "bold line 40 above" gives each presentation room for its 120-high image (b2-b5 tried clear and grids)
            _h.insert_before(_f.extract()); _f['class'] = [c for c in _f.get('class', []) if c != 'mm-left']   # all on the right, as the PDF
        # b6 measured: a presentation of one or two lines is shorter than its 120-high image, so the next image slid beside it. The next
        # heading's space above (the template's data-gap, 40 for a bold line) grows so it starts 40 below the image (her "photos 40/40")
        for _h in _hd: _h['class'] = _h.get('class', []) + ['mm-pres-h']
        main.append(BeautifulSoup("""<script id="mm-pres-js">(function(){function go(){if(innerWidth<=640)return;var H=[].slice.call(document.querySelectorAll('main p.mm-pres-h')),ch=false;
H.forEach(function(h,i){var f=h.previousElementSibling;if(!f||!f.matches('.mm-float'))return;var nh=H[i+1];if(!nh)return;var im=f.querySelector('img');if(!im)return;
var b=im.getBoundingClientRect().bottom,t=nh.getBoundingClientRect().top+12,g=parseFloat(nh.getAttribute('data-gap'))||40,base=parseFloat(nh.getAttribute('data-gap0'));if(isNaN(base)){base=g;nh.setAttribute('data-gap0',g);}
var d=b+40-t;var ng=Math.max(base,g+d);if(Math.abs(ng-g)>0.5){nh.setAttribute('data-gap',ng.toFixed(1));ch=true;}});if(ch&&window.__mmLetterGaps)window.__mmLetterGaps();}
var T=[];function later(){T.forEach(clearTimeout);T=[0,150,400,800,1200,2000,2700,3500,5200,8200,11200,13500].map(function(ms){return setTimeout(go,ms)})}later();addEventListener('DOMContentLoaded',later);addEventListener('load',later);addEventListener('resize',later)})();</script>""", 'html.parser').script)
        report.append(('settings', 'Helpful Garden: 19 images beside their headings', ''))
    # --- 22 Dec, full review 1 (agent) -------------------------------------------------------------------------------------
    # Word's two dash-bullet lists in the blog post are bullet lists (the template's dash list), not numbered
    for _ol in main.find_all('ol'):
        _t = _ol.get_text(' ', strip=True)
        if _t.startswith('one box of pictures') or _t.startswith('sentence cards using the words'): _ol.name = 'ul'
    # dead links (domain parked; site gone): the same pages' Internet Archive copies
    for _a in main.find_all('a', href=lambda h: h and 'mymontessorimoments.com/pink-blue-and-green-series-in-montessori' in h):
        _a['href'] = 'http://web.archive.org/web/20260616220707/https://mymontessorimoments.com/pink-blue-and-green-series-in-montessori/'
    for _a in main.find_all('a', href=lambda h: h and 'faculty.fullerton.edu/syen/mts/lang/_link.htm' in h):
        _a['href'] = 'http://web.archive.org/web/20150709230616/http://faculty.fullerton.edu:80/syen/mts/lang/_link.htm'
    # tab gaps that wrap onto a new line on phones start at the text edge, not 24 in (MOMtessori Life, 30th Anniversary e-Book)
    main.append(BeautifulSoup("""<script id="mm-tabwrap-js">(function(){function go(){[].forEach.call(document.querySelectorAll('main a.mm-tabgap'),function(a){a.style.removeProperty('margin-left');
var pe=a.parentElement;if(pe.classList.contains('mm-pbg'))pe=pe.parentElement;var l=pe.getBoundingClientRect().left;var r=a.getClientRects()[0];if(r&&r.left<=l+25)a.style.setProperty('margin-left','0','important');})}
var T=[];function later(){T.forEach(clearTimeout);T=[0,300,1000,2500,5000,8000,11000,13000].map(function(ms){return setTimeout(go,ms)})}later();addEventListener('DOMContentLoaded',later);addEventListener('load',later);addEventListener('resize',later)})();</script>""", 'html.parser').script)
    # the sequence list at 641-1024: wrapped right-column text stays in its column
    main.append(BeautifulSoup('<style id="mm-seq2-css">@media (min-width:641px){main li:has(> .mm-seq-a){display:flex !important}main li > .mm-seq-a{flex:0 0 11.5em}main li > .mm-seq-b{flex:1 1 auto}}</style>', 'html.parser').style)
    # no contents box and no introduction: the template's "66 below a first sentence" lands on the second entry's name (48 gap, review 1);
    # that name keeps the 50 every other name here has (as Resources 7's mm-nointro-js)
    main.append(BeautifulSoup("""<script id="mm-nointro-js">(function(){function go(){var d=document.querySelectorAll('main h3.material-name[data-gap="66"]');[].forEach.call(d,function(e){e.setAttribute('data-gap','50');e.style.removeProperty('margin-top');});if(d.length&&window.__mmLetterGaps)window.__mmLetterGaps();}
var T=[];function later(){T.forEach(clearTimeout);T=[0,300,1000,2500,5000,8000,11000,13000].map(function(ms){return setTimeout(go,ms)})}later();addEventListener('DOMContentLoaded',later);addEventListener('load',later);addEventListener('resize',later)})();</script>""", 'html.parser').script)
    # review 1 + look at 19:00: the Margaret Homfray text (Word: 12 pt after each paragraph) and the Dwyer blog post (6 pt after) ran as
    # one block; their paragraphs get Word's space after (16 and 8 px)
    def _after(name, px):
        _h = [h for h in main.select('h3.material-name') if h.get_text().strip() == name]
        if not _h: return 0
        _n = 0
        for _e in _h[0].find_next_siblings():
            if _e.name in ('h2', 'h3') or (_e.name == 'div' and 'beige-rule' in (_e.get('class') or [])): break
            if _e.name in ('p', 'ul', 'ol'):
                if _n: _e['data-gap'] = str(25 + px)   # the template's gap script (baseline to capitals): 25 is the line gap here, plus Word's space
                _n += 1
        return _n
    _n1 = _after('Margaret Homfray', 16); _n2 = _after('Pink, Blue and Green vs Dwyer', 8)
    report.append(('settings', 'paragraph space after: Homfray %d, Dwyer %d' % (_n1, _n2), ''))
    # 22 Dec (look at 641 and 390): a tab gap (span.mm-lsp) that ends up at the start of a wrapped line made the next word start 24 px in
    # ("www.mwei.edu.au"); at the start of a line it takes no width
    main.append(BeautifulSoup("""<script id="mm-lspwrap-js">(function(){function go(){[].forEach.call(document.querySelectorAll('main span.mm-lsp'),function(s){s.style.removeProperty('width');
var b=s.parentElement;while(b&&getComputedStyle(b).display==='inline')b=b.parentElement;if(!b)return;var l=b.getBoundingClientRect().left+parseFloat(getComputedStyle(b).paddingLeft||0),r=s.getBoundingClientRect();if(r.width&&r.left<=l+1)s.style.setProperty('width','0','important');})}
var T=[];function later(){T.forEach(clearTimeout);T=[0,300,1000,2500,5000,8000,11000,13000].map(function(ms){return setTimeout(go,ms)})}later();addEventListener('DOMContentLoaded',later);addEventListener('resize',later)})();</script>""", 'html.parser').script)
    # 22 Dec review 2: (1) Word draws a line before "Pink, Blue and Green vs Dwyer" (top of PDF page 6);
    # (2) at 640 and narrower the template moves the blue band up to the last text, over the closing line;
    # (3) a line under a floated image keeps 28 px below the image, as below text (1440: 12 px below image 19)
    _dw = [h for h in main.select('h3.material-name') if h.get_text().strip() == 'Pink, Blue and Green vs Dwyer']
    if _dw:
        _e = _dw[0].find_parent('div', class_='res-entry') or _dw[0]
        _pv = _e.find_previous_sibling()
        if not (_pv is not None and 'beige-rule' in (_pv.get('class') or [])):
            # a line the template's divider script does not move (at 768-900 it pulled this one, and the heading, up beside the images)
            _e.insert_before(BeautifulSoup('<div class="mm-rule3"></div>', 'html.parser').div)
            main.append(BeautifulSoup('<style id="mm-rule3-css">main .mm-rule3{height:2px;background:#D9C9AB;width:100%;max-width:100%;clear:both;margin:31px 0 31px}</style>', 'html.parser').style)
            report.append(('settings', 'line before "Pink, Blue and Green vs Dwyer" (Word, PDF page 6)', ''))
    # 23 Dec 06:00-06:01 (owner): "add a divider above Margaret Homfray"; "remove the divider at the bottom of the page"
    _mh = [h for h in main.select('h3.material-name') if h.get_text().strip().startswith('Margaret Homfray')]
    if _mh:
        _e = _mh[0].find_parent('div', class_='res-entry') or _mh[0]
        _pv = _e.find_previous_sibling()
        if not (_pv is not None and 'beige-rule' in (_pv.get('class') or [])):
            # a line the template's divider script does not move (at 768-900 it pulled this one, and the heading, up beside the images)
            _e.insert_before(BeautifulSoup('<div class="mm-rule3"></div>', 'html.parser').div)
            main.append(BeautifulSoup('<style id="mm-rule3-css">main .mm-rule3{height:2px;background:#D9C9AB;width:100%;max-width:100%;clear:both;margin:31px 0 31px}</style>', 'html.parser').style)
            report.append(('settings', 'divider above "Margaret Homfray" (owner 23 Dec 06:00)', ''))
    _rs = main.select('div.beige-rule')
    if _rs and _rs[-1].find_next_sibling() is None:
        _rs[-1].decompose(); report.append(('settings', 'divider at the bottom of the page removed (owner 23 Dec 06:01)', ''))
    # 23 Dec 06:09-06:11 (owner): "the images need to scroll ... arrows to the side"; "each photo on the right margin, beside the text"; yes to:
    # arrows in the large view moving through all 19 images. The template's viewer groups by the nearest .mm-imgs, so for the moment of the
    # click the page's images are one group (main), and put back straight after; nothing on the page moves
    main.append(BeautifulSoup("""<script id="mm-lbgroup-js">(function(){document.addEventListener('click',function(e){var t=e.target;if(!t||t.tagName!=='IMG'||!t.classList.contains('doc-img')||!t.closest('main'))return;
var m=t.closest('main'),cs=[].slice.call(m.querySelectorAll('.mm-imgs, .mm-pfig, .mm-trio'));cs.forEach(function(c){c.setAttribute('data-mmlb',c.className);c.className=''});m.classList.add('mm-pfig');
setTimeout(function(){m.classList.remove('mm-pfig');cs.forEach(function(c){c.className=c.getAttribute('data-mmlb');c.removeAttribute('data-mmlb')})},0)},true)})();</script>""", 'html.parser').script)
    # 23 Dec: the line under the Helpful Garden list: the template's divider script pulls it up under the image's clearance (margin running to minus
    # millions), so at some widths it sat 5 below the link. It becomes a line the template does not move; this page puts it 35 below the text and
    # at least 28 below the image, 31 above the next heading, as its other lines
    _a = main.find('a', href=lambda h: h and 'thehelpfulgarden.blog/blog/montessoripinkreadingseries' in h)
    _r = _a.find_next('div', class_='beige-rule') if _a is not None else None
    if _r is not None:
        _r['class'] = ['mm-rule2']
        main.append(BeautifulSoup('<style id="mm-rule2-css">main .mm-rule2{height:2px;box-sizing:content-box;background:#D9C9AB;background-clip:content-box;max-width:100%;clear:none;margin-top:0 !important}</style>', 'html.parser').style)
        main.append(BeautifulSoup("""<script id="mm-rule2-js">(function(){function go(){var r=document.querySelector('main .mm-rule2');if(!r)return;var a=[].slice.call(document.querySelectorAll('main a')).filter(function(x){return /thehelpfulgarden\.blog\/blog\/montessoripink/.test(x.href)}).pop();if(!a)return;
r.style.setProperty('padding-top','0px','important');r.style.setProperty('margin-bottom','0px','important');var t=r.getBoundingClientRect().top,tb=a.getBoundingClientRect().bottom,ims=[].slice.call(document.querySelectorAll('main .mm-float .pim')),ib=-1e9;
ims.forEach(function(p){var q=p.getBoundingClientRect();if(q.height&&getComputedStyle(p.closest('.mm-float')).cssFloat!=='none'&&q.top<t+1)ib=Math.max(ib,q.bottom)});var want=Math.max(tb+35,ib+28);r.style.setProperty('padding-top',Math.max(0,want-t).toFixed(2)+'px','important');
var n=r.nextElementSibling;if(n){var nt=n.getBoundingClientRect().top,rb=r.getBoundingClientRect().bottom;r.style.setProperty('margin-bottom',Math.max(0,31-(nt-rb)).toFixed(2)+'px','important');}}
var T=[];function later(){T.forEach(clearTimeout);T=[0,300,1000,2500,5000,8000,11000,13000,14500].map(function(ms){return setTimeout(go,ms)})}later();addEventListener('DOMContentLoaded',later);addEventListener('load',later);addEventListener('resize',later)})();</script>""", 'html.parser').script)
    main.append(BeautifulSoup('<style id="mm-rlow-css">main .beige-rule.mm-rlow{border-top:16px solid transparent;background-clip:content-box;height:18px !important;box-sizing:border-box}</style>', 'html.parser').style)
    main.append(BeautifulSoup("""<script id="mm-rules-js">(function(){var busy=false;
function low(r){var b=null,t=r.getBoundingClientRect().top,sec=r.parentElement,e=r.previousElementSibling,k=0;while(e&&k<3){[].forEach.call(e.querySelectorAll('.mm-float .pim'),function(i){var q=i.getBoundingClientRect();if(q.height&&q.top<t)b=b===null?q.bottom:Math.max(b,q.bottom)});e=e.previousElementSibling;k++}return b}
function go(){if(busy)return;busy=true;try{var rs=[].slice.call(document.querySelectorAll('main .beige-rule'));
rs.forEach(function(r){var b=low(r);if(b===null){r.classList.remove('mm-rlow');return;}var on=r.classList.contains('mm-rlow'),t=r.getBoundingClientRect().top;if(!on&&t-b<20)r.classList.add('mm-rlow');else if(on&&t-b>26)r.classList.remove('mm-rlow')});
var bd=document.querySelector('.mc-band'),last=rs[rs.length-1];if(bd&&last&&innerWidth<=640&&!last.nextElementSibling){var d2=last.getBoundingClientRect().bottom+24-bd.getBoundingClientRect().top;if(d2>0.5){var m2=parseFloat(getComputedStyle(bd).marginTop)||0;bd.style.setProperty('margin-top',(m2+d2).toFixed(2)+'px','important')}}
}finally{busy=false}}
var T=[];function later(){T.forEach(clearTimeout);T=[0,300,1000,2500,5000,8000,11000,13000,14500].map(function(ms){return setTimeout(go,ms)})}later();addEventListener('DOMContentLoaded',later);addEventListener('load',later);addEventListener('resize',later)})();</script>""", 'html.parser').script)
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

CSS = '@media (min-width:641px){html body main .mm-float .pim{height:120px !important;width:auto !important}}'   # her rule (7 Nov): beside text 120 high
