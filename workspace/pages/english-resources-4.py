# 3.5.4 English Resources 4 - Reading - page settings (22 Dec 2026), made from English Resources 1's settings (the same
NO_TOC = True   # 23 Dec 19:15 (owner): "resource 4 - delete the table of contents"
# Resources-template entry style), with Resources 1's page-only edits left out.
# Word: /home/claude/r4/src/3.5.4.docx (Drive); faces: owner 22 Dec 15:09 "Resources 4 blurring approved".
import re, os, sys, runpy

_H = runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'books-by-montessori.py'))
_runs, _pieces_html, _esc, _res_item = _H['_runs'], _H['_pieces_html'], _H['_esc'], _H['_res_item']
BLUES, REDS = _H['BLUES'], _H['REDS']
GREENS = ('00B050',)

# Word and the PDF have a contents list (Word paragraphs 0-11, ending with a line picture): the template's own contents box
# ("Table of contents", owner preference) lists the green headings; Word's copy of the list is not repeated in the text.
TOC_END = 0   # Word paragraph 0 is the title (the hero's); Word has no contents list
# typos corrected (owner 27 Oct: correct all typos; listed for her)
TEXT_EDITS = [('everywhere.\u2019Ages 3', 'everywhere.\u2019 Ages 3')]   # typo: the missing space
KEEP_SPELLING = ['Montessori Reading Programs']   # a published title (owner 21 Dec: names of published works are never changed)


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
    # --- 22 Dec, first preview looked at -------------------------------------------------------------------------------
    # owner 15:37 "Yes": a green "Phonics" heading first (her Word title names Phonics, Early Readers, Dialogic Reading), so the contents list all three
    _sec = main.find('section')
    if _sec is not None and _sec.find('h2') is None:
        _h = BeautifulSoup('<h2 class="mm-hc-00B050" id="phonics">Phonics</h2>', 'html.parser').h2; _sec.insert(0, _h)
    else:
        _ns = BeautifulSoup('<section class="section"><h2 class="mm-hc-00B050" id="phonics">Phonics</h2></section>', 'html.parser').section
        _first = main.find(['div', 'p', 'section']); _first.insert_before(_ns)
        for _c in list(_ns.find_next_siblings()):
            if _c.name == 'section': break
            _ns.append(_c.extract())
    # the full stop after the Joseph Neef title (Word: "...in English'. ") stands right after the title, not in the badge column
    for _it in main.select('div.res-item'):
        _m = _it.find('span', class_='meta')
        if _m is not None and _m.get_text().strip() == '.':
            _m.extract(); _t = _it.find('span', class_='res-title'); _t.append(BeautifulSoup('<span style="color:#000">.</span>', 'html.parser').span)
            for _x in list(_it.contents):
                if isinstance(_x, NavigableString) and not _x.strip(): _x.extract()
    # Word's link for "Trillium Montessori" pointed to a file on her computer; the page it names, found 22 Dec:
    for _a in main.find_all('a', href=lambda h: h and h.startswith('file:')):
        if 'Trillium' in _a.get_text(): _a['href'] = 'https://www.trilliummontessori.org/phonetic-books-for-beginning-readers/'
    # Word: "everywhere.’" then the "Ages 3 - 4" link with no space between (the space goes before the link)
    for _a in main.find_all('a', href='https://monkeypen.com/pages/preschool-kindergarten-books'):
        _p = _a.previous_sibling
        if isinstance(_p, NavigableString) and _p.endswith('\u2019'): _p.replace_with(_p + ' ')
    # owner 15:38 "It's not my Dropbox . It's a public folder. Search for an updated link for them": the same files
    # (Center for Equity for English Learners, LMU) at their current Dropbox addresses, found 22 Dec via sites.google.com/view/online-dialogic-reading-module
    _dbx = {'Dialogic Reading: Research and Teaching Principles': 'https://www.dropbox.com/scl/fi/eddk8gsh165ed6d5jx7vd/1.-Dialogic-Reading_Research-and-Teaching-Principles-PPT.pdf?rlkey=u4m6b7hrsq4af54uh7n1iqkvp&dl=0',
            'Dialogic Reading - Key Concepts': 'https://www.dropbox.com/scl/fi/7fn7hkwwziy852m6d089y/1.-Dialogic-Reading_Key-Concepts-PPT.pdf?rlkey=uvpub73471j1w7kl55gj14fnv&dl=0',
            'Dialogic Reading 3-level Framework': 'https://www.dropbox.com/scl/fi/yfi4z6u8yanjc8w6qphe2/3.-Three-Level-Framework.pdf?rlkey=kf77v6rdee7mwc9t87g1q3t3a&dl=0',
            'Preschool Language and Literacy': 'https://www.dropbox.com/scl/fi/0kjmtli62he2yc32nvhlk/2.-DWW-Diagram.pdf?rlkey=gtsub6vvmi468qukxii490yy9&dl=0'}
    for _it in main.select('div.res-item'):
        _t = _it.find('span', class_='res-title')
        for _k, _u in _dbx.items():
            if _t is not None and _t.get_text().strip().startswith(_k):
                for _a in _it.find_all('a', href=lambda h: h and 'dropboxusercontent' in h): _a['href'] = _u
    # one-page overview, second PDF: Word pointed to a folder on her computer; owner 16:31 "Search the web for another link":
    # CONNECT Handout 6.4 "PEER Sequence and CROWD Prompts" (one page, DEC, adapted from Doing What Works), found 22 Dec
    for _a in main.find_all('a', href='Dialogic%20Reading/'): _a['href'] = 'https://connectmodules.dec-sped.org/wp-content/uploads/2019/04/DECHandout-6-4.pdf'
    # the graphic ("Preschool Language and Literacy (the graphic above)") beside the Reading Rockets text, top on its first text line, 120 high (her rules)
    for _fl in main.select('div.mm-float'):
        _sec_ = _fl.find_parent('section'); _nx = _sec_.find_next_sibling('section') if _sec_ else None
        if _fl.find_next_sibling() is None and _nx is not None and 'Dialogic' in _nx.h2.get_text():
            _rr = _nx.find('div', class_='res-entry'); _rr.find('div', class_='res-item').insert_after(_fl.extract())
    # the line with two PDFs: the template lines up only a line's last badge, so the pair is wrapped (span.mm-twopdf, outside the
    # template's column groups) and mm-twopdf-js puts its first badge in the column the next lines' badges use; on phones 24 after the title
    for _it in main.select('div.res-item'):
        _bs = _it.find_all('a', class_='pdf', recursive=False)
        if len(_bs) == 2:
            _w = BeautifulSoup('<span class="mm-twopdf"></span>', 'html.parser').span; _bs[0].insert_before(_w)
            for _x in list(_w.next_siblings):
                if _x is _bs[1]: _w.append(_x.extract()); break
                _w.append(_x.extract())
    main.append(BeautifulSoup('<style id="mm-twopdf-css">main .res-item > .mm-twopdf{white-space:nowrap;margin-left:24px}main .mm-twopdf a.pdf + a.pdf{margin-left:10px !important}@media (max-width:640px){html body main .res-item:has(> .mm-twopdf){display:block !important}html body main .res-item:has(> .mm-twopdf) > .res-title{display:inline !important}main .res-item .mm-twopdf{display:inline}main .mm-twokeep{white-space:nowrap}main .mm-twokeep > .mm-twopdf{margin-left:24px}}</style>', 'html.parser').style)
    main.append(BeautifulSoup("""<script id="mm-twopdf-js">(function(){function go(){[].forEach.call(document.querySelectorAll('main .res-item .mm-twopdf'),function(w){
w.style.removeProperty('margin-left');keep(w);if(innerWidth<=640)return;var it=w.closest('.res-item'),nx=it.nextElementSibling;while(nx&&!(nx.matches('.res-item')&&nx.querySelector(':scope > a.pdf, :scope > .meta > a.pdf')))nx=nx.nextElementSibling;if(!nx)return;
var o=nx.querySelector(':scope > a.pdf, :scope > .meta > a.pdf'),a=w.querySelector('a.pdf');var d=o.getBoundingClientRect().left-a.getBoundingClientRect().left;var ml=parseFloat(getComputedStyle(w).marginLeft)||0;
if(Math.abs(d)>0.5&&ml+d>=10)w.style.setProperty('margin-left',(ml+d).toFixed(1)+'px','important')})}
function keep(w){var it=w.closest('.res-item'),t=it.querySelector(':scope > .res-title'),k=it.querySelector('.mm-twokeep');
if(innerWidth>640){if(k){t.appendChild(document.createTextNode(k.firstChild.textContent));it.insertBefore(w,k);k.remove();t.normalize()}return}
if(k||!t)return;var n=t.lastChild;if(!n||n.nodeType!==3)return;var v=n.nodeValue,m=v.match(/\S+\s*$/);if(!m)return;n.nodeValue=v.slice(0,m.index);
k=document.createElement('span');k.className='mm-twokeep';var ws=document.createElement('span');ws.className='res-title';ws.style.display='inline';ws.textContent=m[0].replace(/\s+$/,'');k.appendChild(ws);it.insertBefore(k,w);k.appendChild(w)}
var T=[];function later(){T.forEach(clearTimeout);T=[300,1000,2500,5000,8000,11000,13000].map(function(ms){return setTimeout(go,ms)})}later();addEventListener('DOMContentLoaded',later);addEventListener('load',later);addEventListener('resize',later)})();</script>""", 'html.parser').script)
    # --- 22 Dec, full review 1 (agent) -------------------------------------------------------------------------------------
    # dead links: Montessori for Everyone's post moved; Royal Road to Reading's own site is gone (now on Age of Montessori, Mary Ellen
    # Maunz's organisation); How We Montessori's domain is parked - its Internet Archive copy
    _new = {'http://www.blog.montessoriforeveryone.com/comparing-beginning-phonics-readers.html': 'https://www.blog.montessoriforeveryone.com/comparing-beginning-phonics-readers/',
            'https://royalroadtoreading.org/program/': 'https://ageofmontessori.org/the-royal-road-to-reading/',
            'http://www.howwemontessori.com/how-we-montessori/2014/11/top-three-montessori-first-readers.html': 'http://web.archive.org/web/20250914101208/https://www.howwemontessori.com/how-we-montessori/2014/11/top-three-montessori-first-readers.html'}
    for _a in main.find_all('a', href=True):
        if _a['href'] in _new: _a['href'] = _new[_a['href']]
    # Starfall Books: Word's red name line is a name like the others (an h3), so it gets the same space above
    for _p in main.select('p.res-desc'):
        _f = _p.find('span', class_='mm-hc-EE0000', recursive=False)
        if _f is not None and _f.get_text().strip() == 'Starfall Books' and _p.contents and _p.contents[0] is _f:
            _h = BeautifulSoup('<h3 class="material-name res-src">Starfall Books</h3>', 'html.parser').h3
            _f.extract(); _br = _p.find('br', recursive=False)
            if _br is not None and _p.contents and _p.contents[0] is _br: _br.extract()
            _p.insert_before(_h)
    # the two Monkey Pen links stay together: if they wrap, both start the new line at the text edge (390: "Ages 5 - 6" sat alone, 24 in)
    _a1 = main.find('a', href='https://monkeypen.com/pages/preschool-kindergarten-books')
    if _a1 is not None:
        _g = BeautifulSoup('<span class="mm-ages" style="white-space:nowrap"></span>', 'html.parser').span; _a1.insert_before(_g)
        for _x in list(_g.next_siblings):
            _g.append(_x.extract())
            if getattr(_x, 'name', None) == 'a' and 'age-5-6' in (_x.get('href') or ''): break
    # 22 Dec 19:38-19:41 (owner): "double the gap between the photos"; "increase the space before each of those lines" (the Trillium list);
    # the Reading Rockets graphic "centred on the space and the height to 200"; "Table of contents" lined up with the headings
    _tr = main.find('a', href=lambda h: h and 'trilliummontessori' in h)
    if _tr is not None:
        for _p in _tr.find_parent('p').find_next_siblings('p'):
            _p['class'] = _p.get('class', []) + ['mm-tlist']; _p['data-gap'] = '35'   # the template's line gap 25, plus 10
    for _fl in main.select('div.mm-float'):
        if _fl.find('img', src=lambda x: x and '004' in x) is not None: _fl['class'] = _fl.get('class', []) + ['mm-rrctr']
    main.append(BeautifulSoup('<style id="mm-22dec-css">'
        ''
        'html body main .mm-float.mm-rrctr .pim{height:200px !important;width:auto !important;max-height:none !important;max-width:100%}'
        'main .res-entry:has(> .mm-rrctr){position:relative}'
        '@media (max-width:640px){main .mm-row:has(img[src*="001-480"]){gap:20px !important}}main .res-entry:has(> .mm-rrctr:not(.mm-rrabs)) > .res-item{clear:right}main .mm-rrctr.mm-rrabs{position:absolute !important;float:none !important;margin:0 !important;z-index:1}</style>', 'html.parser').style)
    main.append(BeautifulSoup("""<script id="mm-22dec-js">(function(){
function gap(){var r=document.querySelector('main img[src="images/001-480.jpg"]');if(!r)return;var row=r.closest('.mm-row');if(!row||!row.style.gap)return;if(!row.__mo&&window.MutationObserver){row.__mo=new MutationObserver(function(){gap()});row.__mo.observe(row,{attributes:true,attributeFilter:['style']});}
var g=parseFloat(row.style.gap);if(row.getAttribute('data-mmg')!==String(g)){var fs=row.querySelectorAll('figure'),wf=0;[].forEach.call(fs,function(x){wf+=x.getBoundingClientRect().width});var av=row.parentElement.clientWidth,mx=fs.length>1?(av-wf)/(fs.length-1):g;var n=+Math.max(g,Math.min(g*2,mx-0.5)).toFixed(2);   /* doubled, but the row stays inside the text column */row.style.gap=n+'px';row.setAttribute('data-mmg',String(n));}}
function ctr(){var i4=document.querySelector('main .mm-float img[src*="004"]');if(!i4)return;var f=i4.closest('.mm-float');f.classList.add('mm-rrctr');if(!f.__q){f.__q=f.nextElementSibling;}
function back(){f.classList.remove('mm-rrabs');f.style.removeProperty('top');f.style.removeProperty('left');f.style.removeProperty('padding');if(f.nextElementSibling!==f.__q)f.__q.parentNode.insertBefore(f,f.__q);}
back();if(innerWidth<=640)return;var e=f.closest('.res-entry'),its=[].slice.call(e.querySelectorAll(':scope > .res-item')).slice(1);if(!its.length)return;
var er=e.getBoundingClientRect(),R=0;its.forEach(function(it){[].forEach.call(it.querySelectorAll('a.pdf'),function(a){R=Math.max(R,a.getBoundingClientRect().right)})});

e.appendChild(f);f.classList.add('mm-rrabs');f.style.setProperty('padding','0','important');var fr=f.getBoundingClientRect();var sp=er.right-R;
if(sp<fr.width+48){back();return;}
var t=its[0].getBoundingClientRect().top,b=its[its.length-1].getBoundingClientRect().bottom;er=e.getBoundingClientRect();f.style.setProperty('left',(R-er.left+(sp-fr.width)/2).toFixed(1)+'px','important');f.style.setProperty('top',(t-er.top+Math.max(0,(b-t-fr.height)/2)).toFixed(1)+'px','important');}
function go(){gap();ctr();}
[0,300,800,1500,3000,6000,9000,13000].forEach(function(d){setTimeout(go,d)});addEventListener('resize',function(){setTimeout(go,50);setTimeout(go,600)});addEventListener('load',go);
})();</script>""", 'html.parser').script)
    main.append(BeautifulSoup('<style id="mm-ages-css">main a[href*="monkeypen.com"]{white-space:nowrap}</style>', 'html.parser').style)   # "Ages 3 - 4" never splits at its dash (390: the "4" started the next line)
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
