# 2.5.2 The Montessori Materials Resources - page settings (26 Dec 2026), Resources template, in the entry style of The Three-Hour Cycle Resources
# Word: Drive 1Ck-lEZ4sC_lp4bab6k7t69LVMOL0O7vE (d0ad4bad...); PDF 1dgBYJ8uxaCyPj4NRxoRNgWLeERtoTarD (aea224ae...), both of 26 Dec
# Images: none blurred (owner 26 Dec 12:22, pages/the-montessori-materials-resources-noblur.json)
import re, os, sys, runpy
_D = os.path.dirname(os.path.abspath(__file__))
_H = runpy.run_path(os.path.join(_D, 'books-by-montessori.py')); _P = runpy.run_path(os.path.join(_D, 'the-prepared-environment-resources.py'))
_runs, _pieces_html, _esc = _H['_runs'], _H['_pieces_html'], _H['_esc']
_src_html = _P['_src_html']
REDS = _H['REDS']
NO_TOC = True   # Word has no contents list; its only green heading is the page's title

# typos corrected (owner 27 Oct: correct all typos; listed for him); Fröbel everywhere (owner 25 Dec)
TEXT_EDITS = [('illustrated by fact that', 'illustrated by the fact that'), ('Séguin -in English at least- and', 'Séguin - in English at least - and'),
              ('Séguin\u2019s\u2019 Idiocy:', 'Séguin\u2019s \u2018Idiocy:'), ('1930\u2019s', '1930s'), ('Errors and their Corrections\u2019', 'Errors and their Correction\u2019'),   # the essay's own title, AMI archives
              ('used by Froebel, S', 'used by Fröbel, S'), ('collection of Froebel\u2019s', 'collection of Fröbel\u2019s'), ('à la Froebel', 'à la Fröbel'), ('information on Froebel\u2019s', 'information on Fröbel\u2019s')]
KEEP_SPELLING = ['Conventional Programs.']   # a published title
AMI = 'https://archives.montessori-ami.org/'
LINKS = {'https://www.montessorisociety.org.uk/Articles/4441937': 'https://montessorisociety.org.uk/how-important-are-the-montessori-materials/',   # the old address now opens the society's list of articles: the article itself
         'https://archivesdev.montessori-ami.org/': AMI, 'https://archivesdev.montessori-ami.org/do/fa5eab85-5f6d-4c23-8a0b-9a203d67fec3': AMI + 'do/fa5eab85-5f6d-4c23-8a0b-9a203d67fec3#mode/2up',   # the archives' public site (archivesdev is its test site); Word's link opens the two-page view
         'https://musee-ecoles.ch/en/furniture-and-equipment': 'https://musee-ecoles.ch/en/furniture-and-equipment#pedagogie-montessori',   # Word's link goes to that part of the page (its anchor, which the helper does not read)
         'https://www.jstor.org/stable/pdf/42754542.pdf?refreqid=fastly-default%3A3791c94abb8a89de74d965ee3cf97d43&ab_segments=&initiator=&acceptTC=1': 'https://www.jstor.org/stable/pdf/42754542.pdf',   # without the visitor code
         'https://www.jstor.org/stable/pdf/994050.pdf?refreqid=fastly-default%3A12b6315351ce148e40d42bf36c1a693b&ab_segments=&initiator=&acceptTC=1': 'https://www.jstor.org/stable/pdf/994050.pdf'}
TITLES = {4, 6, 11, 12, 13, 14, 17, 21, 38, 40}   # a work's title on its own line
FLOATS = {3: 'image1.jpg', 22: 'image2.png', 41: 'image3.jpg'}   # beside the line it stands beside in Word
GAP = {31: ' data-gap="40"', 33: ' data-gap="40"'}   # his Word file sets these lines apart from the text above, as it does the titles (40); not the quotation under the Mattie Crumpton Hardy line (owner 26 Dec 19:40: "reduce the space under" it: the text's own line spacing)
MATT = 'image2.png'
ROWS = {62: 'image7.jpg', 68: 'image14.JPG', 71: 'image17.JPG'}   # rows, named by their first image


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    import docx
    from docx.oxml.ns import qn
    a = sys.argv; P = docx.Document(a[a.index('--docx') + 1]).paragraphs
    def name(e): return e.find('img')['data-name']
    fl = {name(x): x.extract() for x in main.select('div.mm-float')}; rw = {name(x): x.extract() for x in main.select('div.mm-row')}
    # the long label is one of the museum's row in Word and the PDF, second from the left; the converter had taken it for an image beside text
    lab = fl.pop('image13.JPG').find('figure').extract(); rw['image14.JPG'].find('figure').insert_after(lab)
    assert sorted(fl) == sorted(FLOATS.values()) and sorted(rw) == sorted(ROWS.values()), (list(fl), list(rw))
    for e in list(fl.values()) + list(rw.values()):
        for x in [e] + e.find_all(True):
            if x.has_attr('data-side'): del x['data-side']
        for f in e.find_all('figure', style=True): f['style'] = ';'.join(x for x in f['style'].split(';') if x.strip() and not x.strip().startswith('--h:')).replace('--hp:180', '--hp:150')   # rows 150 on phones too (owner 7 Nov: images in a row 150 high; as English Resources 3)
    out = []; entry = None
    def close():
        nonlocal entry
        if entry: out.append('<div class="res-entry">%s</div>' % ''.join(entry))
        entry = None
    def A(h, t, c=''): return '<a%s href="%s" rel="noopener" target="_blank">%s</a>' % (c, _esc(LINKS.get(h, h)), t)
    n = nt = 0
    for i, p in enumerate(P):
        if i == 0: continue   # the page's title (the hero's)
        pcs = [[x[0].replace('\u00a0', ' ')] + list(x[1:]) for x in _runs(p, qn)]
        if i == 36: pcs = [x for x in pcs if x[1] != '942092' and x[0] != '\t']   # his note to the web developer (a link to his article on Séguin, later): not page text
        if i in FLOATS: assert entry is not None; entry.append(str(fl.pop(FLOATS[i])))
        if i in ROWS: close(); out.append(str(rw.pop(ROWS[i]))); continue   # rows stand outside the entries, as on The Prepared Environment Resources (inside one, the template's gap script pulls the text over them on phones)
        if not ''.join(x[0] for x in pcs).strip(): continue
        if i in (67, 70): entry = []   # the text between the rows
        n += 1
        first = next(x for x in pcs if x[0].strip())
        if first[1] in REDS:
            close(); entry = ['<h3 class="material-name res-src">%s</h3>' % _src_html(pcs)]; continue
        assert entry is not None, i
        if i in TITLES:
            nt += 1
            pdf = {x[3] for x in pcs if x[3] and x[0].strip() == 'PDF'}; body = [x for x in pcs if x[0] != '\t' and not (x[3] and x[0].strip() == 'PDF')]
            hs = {x[3] for x in body if x[3]}; t = _esc(re.sub(r'\s+', ' ', ''.join(x[0] for x in body)).strip())
            assert len(pdf) <= 1 and len(hs) <= 1 and not (pdf and hs), i
            if hs: t = A(hs.pop(), t)
            entry.append('<div class="res-item"><span class="res-title">%s</span>%s</div>' % (t, ''.join(' ' + A(h, 'PDF', ' class="pdf"') for h in pdf))); continue
        h = _pieces_html([x for x in pcs if x[0] != '\t'])
        for u, v in LINKS.items(): h = h.replace('href="%s"' % _esc(u), 'href="%s"' % _esc(v))
        h = re.sub(r'\u2019</em>', '</em>\u2019', h).replace('their Corrections<', 'their Correction<') if i == 25 else h   # the closing quotation mark upright, like the opening one
        h = h.replace('538-541, 550-551.', '<span class="mm-keep">538-541</span>, <span class="mm-keep">550-551.</span>')   # page numbers are not split across two lines
        entry.append('<p class="res-desc"%s>%s</p>' % (GAP.get(i, ''), h.strip()))
    close(); assert nt == len(TITLES) and not fl and not rw
    main.clear()
    main.append(BeautifulSoup('<section class="section">%s</section>' % ''.join(out), 'html.parser'))
    # under the first name 25, as under every other name; the template puts 66 after the first element of a page (owner 25 Dec 18:46, the same place on 2.3.1: "the space here looks too large")
    main.append(BeautifulSoup('<script id="mm-first-entry-gap"></script>', 'html.parser').script)
    main.find('script', id='mm-first-entry-gap').string = "document.addEventListener('DOMContentLoaded',function(){var h=document.querySelector('main .res-entry > .res-desc');if(h)h.setAttribute('data-gap','25');});"
    # Lillard's three PDFs stand in one column, as in Word, only where every title fits on one line (1024 and wider); below that each badge follows its title's last word (review 26 Dec:
    # at 641-700 and 800 the badges dropped onto lines of their own - the template measures only the last line of a title that wraps). The template's own mark for such groups: data-pdf-group
    pd = [x for x in main.select('.res-item') if x.find('a', class_='pdf')]; assert len(pd) == 6
    for k in (0, 1, 2): pd[k]['data-pdf-group'] = 'a%d' % k
    main.append(BeautifulSoup('<script id="mm-pdf-group-width"></script>', 'html.parser').script)
    main.find('script', id='mm-pdf-group-width').string = "(function(){function f(){[].forEach.call(document.querySelectorAll('main [data-pdf-group]'),function(e,i){e.setAttribute('data-pdf-group',innerWidth>=1024?'a':'a'+i);});}f();window.addEventListener('resize',f,true);})();"
    # owner 26 Dec 19:43: the photograph 150 high, "in line with the top of the line Matt\u2019s website is a wonderful source"; 19:40-19:42: dividers above all red headings except the first, Julia Volkman
    f = next(x for x in main.select('.mm-float') if x.img['data-name'] == MATT).extract(); en = main.select('.res-entry')
    next(x for x in main.select('p.res-desc') if x.get_text().startswith('Matt\u2019s website is a wonderful')).insert_before(f)
    # his own new wording, owner 26 Dec 19:44: one paragraph, the description in quotation marks, upright
    q = next(x for x in main.select('p.res-desc') if x.get_text().startswith('Matt\u2019s website is a wonderful')); q2 = q.find_next_sibling('p'); assert q2.get_text().startswith('Montessori Photos in McClure')
    IM = 'https://www.imontesomething.com/blog/'; PH, AR = IM + 'McClurePhotos.php', IM + 'Montessori-Articles-1911-1920.php'
    assert [y['href'] for y in q.find_all('a') + q2.find_all('a')] == [PH, AR, PH, AR]; q2.decompose()
    q.replace_with(BeautifulSoup('<p class="res-desc" data-gap="40">Matt\u2019s website is a wonderful source of %s and %s on Montessori during the years from 1911 to 12: \u201c%s - McClure\u2019s Magazine featured many photographs of Maria Montessori\u2019s early work. Find photographs of early Montessori schools, Maria Montessori, and historical photos about Montessori here. You may also wish to %s. Due to the amount of Montessori photographs, this page may take some time to load.\u201d</p>'
        % (A(PH, 'photos'), A(AR, 'articles'), A(PH, 'Montessori Photos in McClure\u2019s Magazine'), A(AR, 'read the articles the photographs appeared in')), 'html.parser'))
    # owner 26 Dec 19:45: the museum in red as a heading of its own, and "visited this museum, where I took ..."
    q = next(x for x in main.select('p.res-desc') if x.get_text().startswith('A few years ago, I was in Lausanne')); w = q.find('a'); assert w.get_text() == 'Museum of the Schools of Vaud' and w['href'].startswith('https://musee-ecoles.ch/en'), w
    h3 = BeautifulSoup('<h3 class="material-name res-src">The </h3>', 'html.parser').h3; pv = w.previous_sibling; assert str(pv).endswith('visited the '), repr(pv)
    pv.replace_with(str(pv)[:-4] + 'this museum'); h3.append(w.extract()); q.insert_before(h3); en = main.select('.res-entry')
    main.select('.mm-row')[-1]['class'] = ['mm-row', 'mm-last-row']
    for r in main.select('.mm-row'): r['data-above'] = '35'   # 40 from the bottom of the letters: the template's older script counts from the letters' tails, 5 lower (tools/fix_week_26dec.py)
    red = [x for x in en if x.find('h3', class_='res-src')]; assert red[0].get_text().startswith('Julia Volkman')
    for x in red[1:]:   # after a row of images the divider has its own space (mm-after-row): on phones the template's script measures the row's swipe dots, finds no text and draws the text over the images
        after = 'mm-row' in (x.find_previous_sibling().get('class') or [])
        x.insert_before(BeautifulSoup('<div class="beige-rule %s"></div>' % ('mm-after-row' if after else 'mm-org-rule'), 'html.parser').div)
    hr = [l['href'] for l in main.find_all('a', href=True)]
    assert len(hr) == 33 and not [x for x in hr if 'archivesdev' in x or 'refreqid' in x or '4441937' in x], (len(hr), hr)
    report.append(('settings', 'text area rebuilt from Word in the template\'s entry style: %d lines, %d entries, %d links' % (n, len(main.select('.res-entry')), len(hr)), ''))


CSS = ('@media (min-width:641px){html body main .mm-float .pim{height:150px !important;width:auto !important}}'   # owner 26 Dec 19:38-19:40: "make this 150", each of the three images beside the text
       'html body main .beige-rule.mm-after-row{margin-top:40px !important;margin-bottom:31px !important}html body main .mm-after-row + .res-entry,html body main .mm-after-row + .res-entry > h3.material-name{margin-top:0 !important}'
       '@media (min-width:641px){html body main .mm-row + .res-entry{padding-top:3px !important}html body main .mm-row.mm-last-row,html body main .mm-row.mm-last-row .mm-imgs{gap:min(76.8px,calc((100vw - 80px) * 76.8 / 1140)) !important}}@media (max-width:640px){html body main .mm-dots + .res-entry{padding-top:4px !important}}'   # owner 26 Dec 20:09: the space above and below the Fröbel text the same; the gap in the last row of three doubled
       'html body main .beige-rule{width:100% !important;max-width:100% !important}'   # every divider the full width of the text: after a row of images the template gives it the row's own width
       'html body main .mm-row .pim img{display:block !important;width:100% !important;height:100% !important}')   # the rows' images fill their frames before they load: on phones the template measured the last row as empty and drew the footer over it
