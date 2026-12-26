# 2.5.3 The Montessori Materials Sourcing - page settings (26 Dec 2026), Resources template, in the entry style of The Montessori Materials Resources
# Word: Drive 1gIN5PKeUWw4Ksw7LdU_HHc3UdSAMVc5P (5b32f651); PDF 10L05zDKiFXM4qCF963__f5su4qehuTYp (d2880f78)
# Images: none blurred (owner 26 Dec 15:39). Links: records/the-montessori-materials-sourcing-EDITS.md
import re, os, sys, runpy, io, base64, zipfile
_D = os.path.dirname(os.path.abspath(__file__))
_H = runpy.run_path(os.path.join(_D, 'books-by-montessori.py')); _P = runpy.run_path(os.path.join(_D, 'the-prepared-environment-resources.py'))
_runs, _pieces_html, _esc, REDS, BLUES = _H['_runs'], _H['_pieces_html'], _H['_esc'], _H['REDS'], _H['BLUES']
_src_html, _split_badges = _P['_src_html'], _P['_split_badges']
_q, _Q, _l, _L = '\u2019', '\u201d', '\u2018', '\u201c'

# typos corrected (owner 27 Oct: correct all typos; listed for him)
EDITS = [('required: \u2018In', 'required: \u201cIn'), ('PDF\u2019s', 'PDFs'), ('Absorbent Mind Montessori', 'Absorbent Minds Montessori'), ('Land and Water Globs in', 'Land and Water Globes in'), ('Matri Learning- Makers', 'Maitri Learning - Makers'),
         ('Aden Montessori', 'Adena Montessori'), ('Bambomi Montessori', 'Bambini Montessori'), ('($150) , not', '($150), not'), ('Elementary materials list.', 'Elementary materials list'),
         ('materials -mops', 'materials - mops'), ('towels- are', 'towels - are'), ('set up -even', 'set up - even'), ('cutting- but', 'cutting - but'), ('Dress Frames', 'Dressing Frames'),
         ('Solutions:\u2019  ', 'Solutions\u2019: '), ('Solutions:\u2019 ', 'Solutions\u2019: '), ]
TEXT_EDITS = [('required: \u2018In', 'required: \u201cIn'), ]
KEEP_SPELLING = ['forms for program directors', 'For Early Childhood Programs', 'teacher education program', 'authorized manufacturer', 'emphasized selling']   # quoted words and published titles
MASK_WHITE = ['logo-all-day.png', 'logo-everyone.png', 'logo-foresight.png', 'logo-garden.png', 'logo-album.png', 'logo-ami.png', 'logo-123.png', 'logo-room.png', 'logo-mrd.png', 'logo-essentials.png', 'logo-spirit.png', 'logo-momtessori.png', 'image48.jpg', 'cards.png', 'image49.png']   # logos and objects on white (owner 13, 19 Oct)
G = None
MFE = 'https://montessoriforeveryone.com/'; BR = 'https://bruinsmontessori.com/'
LINKS = {
 'https://www.affordmontessori.com/index.php/sandpaper-globe-land-water.html': 'https://affordmontessori.com/sandpaper-globe-land-water.html', 'https://www.affordmontessori.com/index.php/terms-and-conditions': 'https://affordmontessori.com/terms-and-conditions',   # tested 26 Dec; None: no working address, the name stays without a link
 'https://www.nienhuis.com/us/en/sensorial-3-6-webshop/page/1239/': 'https://www.nienhuis.com/us/en/sensorial-3-6-webshop/page/1239/#/?CPI=1',   # Word's anchor, which the helper does not read
 'http://www.montessoriforeveryone.com/Elementary-Workplans-Teacher-Tools_ep_62-1.html': MFE + 'Elementary-Workplans-Teacher-Tools_ep_62-1.html', 'http://www.montessoriforeveryone.com/Language-Materials_ep_60-1.html': MFE + 'Language-Materials_ep_60-1.html',
 'http://www.montessoriforeveryone.com/Cultural-Materials_ep_61-1.html': MFE + 'Cultural-Materials_ep_61-1.html', 'http://www.montessoriforeveryone.com/Math-Materials_ep_59-1.html': MFE + 'Math-Geometry-Materials_ep_59-1.html', 'http://www.montessoriforeveryone.com/': MFE,
 'https://www.montessorird.com/recommended-reading/': 'https://www.montessorird.com/mrd-resources/reading/',
 'https://westshorefurniture.com/wp-content/uploads/2025/12/Westshore-Furniture-Preschool-Furniture-2025.pdf': 'https://westshorefurniture.com/product-catalogues/',
 'http://www.bruinsmontessori.com/home.php': BR, 'http://www.bruinsmontessori.com/': BR, 'http://www.bruinsmontessori.com/itemdetails.php?item_id=198': BR + 'product-category/geography/',
 'http://www.etcmontessorionline.com/index.htm': 'https://etcmontessorionline.com/', 'https://great-extensions.com/index.html': 'https://great-extensions.com/',
 'http://www.lordequip.com/xcart/home.php': 'https://lordequip.com/', 'http://www.lordequip.com/xcart/product.php?productid=18340&page=1': 'https://lordequip.com/',
 'http://www.montessorieducativos.com/MainE.asp': 'https://www.montessorieducativos.com/', 'http://montessori-n-such.com/default.aspx': 'https://www.montessori-n-such.com/',
 'https://www.montessoriservices.com/store/': 'https://www.montessoriservices.com/', 'http://www.montessoriservices.com/store/': 'https://www.montessoriservices.com/',
 'http://www.a2zmontessori.com.au/': 'https://montessori.com.au/', 'http://www.cabdevmontessori.com/': 'https://www.wintergreen.ca/montessori-mindset-learning-tools',
 'https://www.adenamontessori.com/ius/details.php?did=1069': 'https://www.adenamontessori.com/pages/productList?categoryId=6',
 'https://catalogue.themontessoriroom.com/montessoriroomcatalogue': 'https://catalogue.themontessoriroom.com/montessoriroomcatalogue#page=9',   # Word's link opens that page (its anchor, which the helper does not read)
 'http://www.montessoriequipment.com/Default.asp?Redirected=Y': 'https://www.montessoriequipment.com/', 'http://esiiglobal.com/': 'https://educationalsoundsandimages.com/',
 'http://www.a2zmontessori.co.nz/': 'https://montessori.com.au/', 'https://www.absorbentmontessorimaterial.com/default.asp': None, 'http://cloccaconcepts.com/products/': 'https://cloccaconcepts.blogspot.com/', 'http://www.earlyschoolmaterials.com/': None,
 'https://shop.hellowood.com/main.sc': None, 'http://www.hellowood.com/': None, 'http://www.julianagroup.com/': None, 'https://www.leaderjoyusa.com/': 'https://www.leaderjoy.com/', 'https://www.thematerialscompany.com/': None,
 'https://www.thematerialscompany.com/collections/geography/products/globe-with-stand-sandpaper-water': None, 'http://www.montessoriconcepts.com/index.php': None,
 'http://www.montessoriconcepts.com/store/p285/SANDPAPER_GLOBE-LAND_%26_WATER_%28GE015%29.html': None, 'http://polaris-microsystems.com/montessori_images_shop/': 'https://montessori-images.com/', 'http://www.montessoristores.com/': 'https://www.indiamart.com/montessori-store/',
 'http://www.prioritymontessori.com/Catalog.html': None, 'http://youngmindsatplay.com/catalog': None, 'http://www.montessori-materials.com/': None, 'http://members.verizon.net/jbartlet/': None,
 'http://www.in-printforchildren.com/': None, 'http://www.mecssoftware.com/': None}

# images beside text: at the entry line they stand beside in Word. Logos: all 80 high, level with the top of the red name (owner 26 Dec 19:37), their empty edges cut off (TRIM) so that the 80 is the logo itself; the other images his 120
TRIM = {'logo-all-day.png': 'image1.png', 'logo-everyone.png': 'image3.png', 'logo-foresight.png': 'image4.png', 'logo-garden.png': 'image5.png', 'logo-album.png': 'image6.jpg', 'logo-ami.png': 'image8.jpg', 'logo-123.png': 'image9.jpg', 'logo-room.png': 'image11.png',
        'logo-mrd.png': 'image12.jpg', 'logo-essentials.png': 'image14.jpg', 'logo-spirit.png': 'image16.jpg', 'logo-momtessori.png': 'image17.png', 'logo-chalk.png': 'image10.png', 'logo-services.png': 'image13.png'}   # the last two on their own pale ground: only the white strips at the edges come off
LOGOS = {41, 44, 55, 59, 63, 70, 74, 79, 82, 85, 88, 92, 95, 98, 101}
F = {41: ('logo-all-day.png', 80), 44: ('logo-everyone.png', 80), 55: ('logo-garden.png logo-foresight.png', 80), 59: ('logo-album.png', 80), 63: ('image7.jpg', 80), 70: ('logo-ami.png', 80), 74: ('logo-123.png', 80), 79: ('logo-chalk.png', 80), 82: ('logo-room.png', 80),
     85: ('logo-mrd.png', 80), 88: ('logo-services.png', 80), 92: ('logo-essentials.png', 80), 95: ('image15.jpg', 80), 98: ('logo-spirit.png', 80), 101: ('logo-momtessori.png', 80), 129: ('cards.png', 120), 165: ('image50.jpg', 120), 171: ('image51.jpg', 120)}
TITLES = {45, 47, 49, 51, 106, 107, 108, 109, 164, 168, 169, 170, 171, 172, 173, 174, 175, 176, 177, 178, 179, 180, 201}
TIGHT = {107, 108, 109, 169, 170, 172, 173, 174, 175, 176, 177, 178, 179, 180}   # lists of titles his Word file sets at the text's own line spacing
SEP = {}


def _png(im):
    b = io.BytesIO(); im.save(b, 'PNG'); return 'data:image/png;base64,' + base64.b64encode(b.getvalue()).decode()


def _made():
    """All-Day Primary's logo (Word holds it with a drawing copy, which the converter cannot read) and the fifteen price cards, one group in Word, at the places and proportions of its parts"""
    from PIL import Image
    import docx
    a = sys.argv; f = a[a.index('--docx') + 1]; z = zipfile.ZipFile(f); d = docx.Document(f); x = z.read('word/document.xml').decode()
    def op(n):
        i = Image.open(io.BytesIO(z.read('word/media/' + n))).convert('RGBA'); w = Image.new('RGBA', i.size, 'white'); w.alpha_composite(i); return w.convert('RGB')
    def trim(n):   # the logo without the empty white round it
        import numpy as np
        i = op(n); m = (255 - np.asarray(i).astype(int)).sum(2) > (20 if n in ('image10.png', 'image13.png') else 60); f = .5 if n in ('image10.png', 'image13.png') else 0; y = np.where(m.mean(1) > f)[0]; x = np.where(m.mean(0) > f)[0]; return i.crop((int(x[0]), int(y[0]), int(x[-1]) + 1, int(y[-1]) + 1))
    box = {}
    for p in re.findall(r'<pic:pic\b.*?</pic:pic>', x, re.S):
        n = d.part.rels[re.search(r'r:embed="(\w+)"', p)[1]].target_ref.split('/')[-1]; k = int(re.search(r'\d+', n)[0])
        if 18 <= k <= 32 and n not in box: box[n] = [int(v) / 4200 for v in re.search(r'<a:off x="(-?\d+)" y="(-?\d+)"/><a:ext cx="(\d+)" cy="(\d+)"', p).groups()]
    assert len(box) == 15
    W = max(b[0] + b[2] for b in box.values()); H = max(b[1] + b[3] for b in box.values()); c = Image.new('RGB', (round(W) + 1, round(H) + 1), 'white')
    for n, b in box.items(): c.paste(op(n).resize((round(b[2]), round(b[3])), Image.LANCZOS), (round(b[0]), round(b[1])))
    return dict({k: trim(v) for k, v in TRIM.items()}, **{'cards.png': c})


def _edit(pcs):
    """typo corrections on the line's words, wherever Word splits them into runs"""
    pcs = [[x[0].replace('\u00a0', ' ').replace('\u2013', '-').replace("'", '\u2019')] + list(x[1:]) for x in pcs]
    for a, b in EDITS:
        t = ''.join(x[0] for x in pcs); k = t.find(a)
        if k < 0: continue
        SEP[a] = SEP.get(a, 0) + 1; e = k + len(a); pos = 0; first = True
        for x in pcs:
            s, n = pos, len(x[0]); pos += n
            if s + n <= k or s >= e: continue
            l, r = max(k - s, 0), min(e - s, n); x[0] = x[0][:l] + (b if first else '') + x[0][r:]; first = False
    out = []
    for x in pcs:
        if x[3]: x[3] = x[3].split('?srsltid')[0]   # a visitor code
        if x[0] and x[3] in LINKS: x[3] = LINKS[x[3]]; x[1] = '000000' if x[3] is None else x[1]
        if x[0]: out.append(x)
    return out


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    import docx
    from docx.oxml.ns import qn
    S = lambda h: BeautifulSoup(h, 'html.parser')
    a = sys.argv; d = docx.Document(a[a.index('--docx') + 1]); P = d.paragraphs
    figs = {i['data-name']: i.find_parent('figure').extract() for i in main.find_all('img')}
    made = _made(); model = str(figs['image11.png'])
    for n in TRIM.values(): figs.pop(n, None)
    for n, im in made.items():
        f = S(model).figure; g = f.img; g['data-name'] = n; g['src'] = _png(im); ar = im.width / im.height
        for e in [f] + f.find_all(True):
            if e.get('style'): e['style'] = re.sub(r'aspect-ratio:[\d.]+', 'aspect-ratio:%.5f' % ar, re.sub(r'--ar:[\d.]+', '--ar:%.5f' % ar, e['style']))
        figs[n] = f
    def fig(n, h):
        f = figs.pop(n); ar = float(re.search(r'aspect-ratio:([\d.]+)', str(f))[1])
        f['style'] = '--hp:%d;--wh:%d' % (min(150 if h >= 120 else h, int(342 / ar)), h); return str(f)   # phones: never wider than the text
    out = []; entry = None; OFF = []
    def close():
        nonlocal entry
        if entry: out.append('<div class="res-entry">%s</div>' % ''.join(entry))
        entry = None
    def A(h, t, c=''): return '<a%s href="%s" rel="noopener" target="_blank">%s</a>' % (c, _esc(h), t)
    def name(pcs):   # a supplier's name: its link, or plain where there is none
        return _pieces_html(pcs).strip()
    def two(n, t): entry.append('<p class="res-desc mm-sup" data-gap="40"><span>%s</span> <span>%s</span></p>' % (n, t))
    for i, p in enumerate(P):
        if i <= 7: continue   # the title (the hero's) and Word's contents list (the template's contents box)
        pcs = _edit(_runs(p, qn))
        if i == 145:
            close(); out.append('<div class="mm-row"><div class="mm-imgs">%s%s</div></div>' % (fig('image49.png', 150), fig('image48.jpg', 150))); continue
        if i in F:
            ns, h = F[i]; fs = ''.join(fig(n, h) for n in ns.split())
            fl = '<div class="mm-float"><div class="mm-imgs">%s</div></div>' % fs
            if i in LOGOS: fl = fl.replace('class="mm-float"', 'class="mm-float mm-logo mm-fitlines"')   # mm-fitlines: the template's script, which lines an image up with the paragraph, leaves it alone
            if i == 129: entry = []
            if i == 55: fl = fl.replace('class="mm-float ', 'class="mm-float mm-two ')
            if i != 171: entry.append(fl)
        txt = ''.join(x[0] for x in pcs).strip()
        if i == 280 or (i == 281 and not txt):
            if i == 280: close(); out.append('<div class="beige-rule mm-org-rule"></div>')
            continue
        if not txt: continue
        first = next(x for x in pcs if x[0].strip())
        if first[1] == '00B050':
            close(); out.append('<h2 class="mm-hc-00B050">%s</h2>' % _esc(txt)); continue
        if first[1] in REDS:
            close(); body, badges = _split_badges(pcs)
            if i == 104:
                k = next(j for j, x in enumerate(body) if x[0].startswith('-')); body[k][0] = body[k][0][1:].lstrip()
                h = '%s - <span class="mm-blue">%s</span>' % (_src_html(body[:k]), _esc(''.join(x[0] for x in body[k:]).strip()))
            else: h = _src_html(body)
            entry = ['<h3 class="material-name res-src">%s%s</h3>' % (h, ''.join(' ' + b for b in badges))]; continue
        if i in (235, 282): close(); entry = []
        if entry is None: entry = []
        if i in TITLES:
            pdf = []
            for x in pcs:
                if x[3] and x[3] not in pdf and re.fullmatch(r'\s*[PDF]+\s*', x[0]): pdf.append(x[3])
            body = [x for x in pcs if x[0] != '\t' and not (x[3] in pdf and x[3])]; hs = {x[3] for x in body if x[3]}
            t = _esc(re.sub(r'\s+', ' ', ''.join(x[0] for x in body)).strip()); assert len(hs) <= 1 and not (hs and pdf) and (hs or pdf), (i, hs, pdf)
            if hs: t = A(hs.pop(), t)
            if i == 170: t = A(pdf[0], t); pdf = []   # its PDF is gone: the name leads to the maker's page of catalogues, and no PDF badge
            if 168 <= i <= 180:   # his catalogue lists: names in one column, the PDFs in the next (two for Nienhuis and Montessori 123)
                if i == 171: close(); entry = [fl]
                entry.append('<p class="res-desc mm-cat"%s><span class="%s">%s</span> <span class="mm-pdfs">%s</span></p>' % (' data-gap="25"' if i not in (168, 171) else '', 'mm-blue' if i > 170 else 'mm-black', t, ' '.join(A(h, 'PDF', ' class="pdf"') for h in pdf))); continue
            entry.append('<div class="res-item"%s><span class="res-title">%s</span>%s</div>' % (' data-gap="25"' if i in TIGHT else '', t, ''.join(' ' + A(h, 'PDF', ' class="pdf"') for h in pdf))); continue
        if i == 63:   # his two columns of four links
            L = [[]]
            for x in pcs:
                if x[0] == '\n': L.append([])
                else: L[-1].append(x)
            L = [_pieces_html(x) for x in L if x]; assert len(L) == 8, L
            entry.append('<p class="res-desc mm-cols">%s</p>' % ' '.join('<span>%s</span>' % '<br/>'.join(x) for x in (L[:4], L[4:]))); continue
        if i == 138:
            t = [x.strip() for x in ''.join(x[0] for x in pcs).split('\t') if x.strip()]; assert len(t) == 4
            entry.append('<p class="res-desc mm-nums">%s</p>' % ' '.join('<span class="mm-keep mm-num">%s</span>' % _esc(x) for x in t)); continue
        if 236 <= i <= 278:
            if i == 236: k = next(j for j, x in enumerate(pcs) if x[0] == '\t')
            else: k = next(j for j, x in enumerate(pcs) if x[0] == '\t' or (i == 277 and j and not x[3]))
            if not any(x[3] for x in pcs[:k]): OFF.append(''.join(x[0] for x in pcs[:k]).strip()); continue   # owner 26 Dec 19:32: suppliers with no working site come off
            two(name(pcs[:k]), _pieces_html([x for x in pcs[k:] if x[0] != '\t'])); continue
        if i == 283:
            L = [[]]
            for x in pcs:
                if x[0] == '\n': L.append([])
                else: L[-1].append(x)
            L = [x for x in L if x]; assert len(L) == 24, len(L)
            for x in L:
                if ''.join(y[0] for y in x).strip() == 'Montessori Research and Development':   # Montessori Answers gives it Montessori Software's address: its own site
                    for y in x: y[3] = 'https://www.montessorird.com/'
                if not any(y[3] for y in x): OFF.append(''.join(y[0] for y in x).strip()); continue
                entry.append('<p class="res-desc" data-gap="40">%s</p>' % _pieces_html(x))
            continue
        h = _pieces_html([x for x in pcs if x[0] != '\t'])
        h = re.sub(r'(\S+)\s*(<a class="pdf")', r'<span class="mm-keep">\1<span class="mm-tsp"> </span>\2', h) if 'class="pdf"' in h else h
        if '<span class="mm-keep">' in h: h = re.sub(r'(>PDF</a>)', r'\1</span>', h, count=1)
        if i == 115: assert 'Lists -' in h, h; h = h.replace('Lists -', '<span class="mm-keep">Lists -</span>')   # the hyphen stays with its word
        if i == 279: assert '/index.php/Supplies<' in h, h; h = h.replace('/index.php/Supplies<', '/<wbr/>index.php/<wbr/>Supplies<')   # a long address breaks after a slash
        if i == 118: h = h.replace('<span class="mm-blue">Early Childhood Materials <span class="mm-keep">Inventory</span>', '<span class="mm-blue">Early Childhood Materials</span> <span class="mm-keep"><span class="mm-blue">Inventory</span>')
        entry.append('<p class="res-desc"%s>%s</p>' % (' data-gap="40"' if i in (279,) else '', h.strip()))
        if i == 204:
            rows = []
            for r in d.tables[0].rows[1:]:
                cs = []
                for c in r.cells: cs.append(_pieces_html(_edit(_runs(c.paragraphs[0], qn))))
                rows.append(cs)
            assert len(rows) == 14
            OFF.extend(r[0] for r in rows[2:] if '<a ' not in r[0]); rows = rows[:2] + [r for r in rows[2:] if '<a ' in r[0]]
            close(); out.append('<div class="mm-table-wrap"><table class="mm-table mm-prices"><thead><tr><th colspan="2"><span class="mm-hc-EE0000">Sandpaper Globe</span></th></tr><tr><th>Store</th><th>Price</th></tr></thead><tbody>%s</tbody></table></div>' % ''.join('<tr><td>%s</td><td>%s</td></tr>' % tuple(r) for r in rows[1:]))
    assert len(OFF) == 17, OFF; print('taken off:', OFF)
    close(); assert not figs or list(figs) == ['image18.png'], list(figs)
    miss = [a for a, b in EDITS if a not in SEP and not a.startswith('Solutions')]; assert not miss, miss
    main.clear(); cur = None
    for h in out:
        if cur is None:   # one section, as on The Montessori Materials Resources: a section that ends in a row of images was drawn over on phones
            cur = S('<section class="section"></section>').section; main.append(cur)
        cur.append(S(h))
    # the green heading straight under a row of images: on phones the template puts the row's dots between them, takes the heading's space from the text above the images and draws it over them;
    # data-gap 'none' leaves the heading to the page's own space there (wider screens: the template's 40 below the images)
    h = next(h for h in main.select('h2') if h.get_text().startswith('Catalogues')); assert 'mm-row' in h.find_previous_sibling()['class']; h['data-gap'] = 'none'
    for h in main.select('h2'): h['id'] = re.sub(r'[^a-z0-9]+', '-', h.get_text().lower()).strip('-')
    main.append(S('<script id="mm-pdf-group-width"></script>').script)
    hr = [l['href'] for l in main.find_all('a', href=True)]
    main.find('script', id='mm-pdf-group-width').decompose()
    report.append(('settings', 'text area rebuilt from Word: %d entries, %d links' % (len(main.select('.res-entry')), len(hr)), ''))


CSS = ('@media (min-width:641px){html body main .mm-float .pim{height:calc(var(--wh) * min(1px,100vw / 1000)) !important;width:auto !important}html body main .mm-float:has(img[src*="017-480"],img[src*="020-480"],img[src*="021-480"]) .pim{height:120px !important}}'
       '@media (min-width:641px){html body .toc .toc-grid.mm-toc3{grid-template-columns:1fr !important;row-gap:0 !important}}'   # the contents in one column under its title (owner 24 Dec 18:38, the same on 2.2.1 and 2.2.4)
       'html body main .mm-keep > .mm-tsp{font-size:0 !important}html body main p .mm-keep > a.pdf{margin-left:24px !important}'
       'html body main .mm-row .pim img{display:block !important;width:100% !important;height:100% !important}'
       'html body main .mm-num{margin-right:48px;display:inline-block}'
       '@media (min-width:641px){html body main .mm-sup{display:grid;column-gap:16px;grid-template-columns:max(250px,calc(33.3% - 16px)) 1fr;text-align:left !important}}'   # his Word columns: the second starts a third of the way across
       '@media (max-width:720px){html body main .mm-nums{display:grid;grid-template-columns:max-content max-content;column-gap:48px}html body main .mm-nums > .mm-num{margin-right:0}}@media (max-width:640px){html body main .mm-sup > span,html body main .mm-cols > span{display:block}html body main h2[data-gap="none"]{margin-top:35px !important}}'
       '@media (min-width:641px){html body main .mm-float.mm-two .mm-imgs{display:flex !important;flex-direction:row !important;gap:32px}html body main .mm-cols{display:grid;grid-template-columns:auto auto;justify-content:start;column-gap:clamp(12px,calc((100vw - 641px) * .3 + 12px),120px)}html body main .mm-cols > span{width:max-content}'
       'html body main .mm-cat{display:grid;grid-template-columns:237px auto;justify-content:start}}html body main .mm-pdfs{white-space:nowrap}html body main .mm-pdfs > a.pdf + a.pdf{margin-left:24px !important}'
       'html body main table.mm-prices thead tr + tr th{text-align:left !important}html body main .mm-table-wrap:has(.mm-prices){margin-top:20px !important;margin-bottom:32px !important}'
       'html body main table.mm-prices{width:auto !important;min-width:min(100%,440px)}'
       '@media (min-width:641px){html body main .mm-float.mm-logo{margin-top:-20.7px !important}}@media (min-width:641px) and (max-width:760px){html body main .mm-float.mm-logo:is(.mm-two,.mm-two *){margin-top:8px !important}}@media (max-width:640px){html body main .mm-float.mm-logo .pim{max-height:80px !important}html body main .mm-two .mm-imgs figure + figure{margin-top:32px !important}}html body main .mm-logo .pim:has(img[src*="016-480"]),html body main .mm-logo .pim img[src*="016-480"]{border-radius:0 !important}'
       'html body main .section > h2 + .res-entry > h3.material-name{margin-top:22px !important}html body main h2#prices-of-materials{margin-bottom:18px !important}html body main h2#catalogues-of-montessori-materials{margin-bottom:22px !important}')
