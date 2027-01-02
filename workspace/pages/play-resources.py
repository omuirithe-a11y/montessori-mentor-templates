# 4.1.1 Play Resources - page settings (2 Jan 2027), Resources template, in the entry style of Mixed-Age Groups Resources
# Word: Drive 1fC5xYWsavbJ8_1e0xYqaP3cfvFDthZ0Q (9505ab76...); PDF 1lcXSTHampisNH5b65cSETb64So2HQfVl (30a50a7f...)
# Images: the girl in image1 blurred (his words, 2 Jan 2027 09:14); the other nine as they are
import re, os, sys, runpy
_D = os.path.dirname(os.path.abspath(__file__))
_H = runpy.run_path(os.path.join(_D, 'books-by-montessori.py')); _P = runpy.run_path(os.path.join(_D, 'the-prepared-environment-resources.py'))
_runs, _pieces_html, _esc = _H['_runs'], _H['_pieces_html'], _H['_esc']
_src_html = _P['_src_html']
REDS, BLUES = _H['REDS'], _H['BLUES']
NO_TOC = True   # Word has no contents list
MASK_WHITE = ['image7.jpeg', 'image8.png']   # a logo and five covers on white: the white takes the page colour (his rule)

# typos corrected (27 Oct: correct all typos; listed for him)
FIX = [('in 2015 n Denmark', 'in 2015 in Denmark'), ('Kathy Hersh-Pasek', 'Kathy Hirsh-Pasek'), ('play -in childhood certainly but throughout life- is', 'play - in childhood certainly but throughout life - is'),
       ('learning -pretend play, or fantasy- for', 'learning - pretend play, or fantasy - for'), ('300+Top', '300+ Top'), ('Pop-UP', 'Pop-Up'), ('Playlink / The the Children', 'Playlink/The Children'),
       ('links compliment the', 'links complement the'), ('Med, Michelle', 'MEd, Michelle'), ('Helsinki,, Robert', 'Helsinki, Robert'), ('Arvinda Gupta', 'Arvind Gupta'), ('Swati Kala', 'Swati Kela'),
       ('disciplines  -ethology', 'disciplines - ethology'), ('2\u00bd\u20146', '2\u00bd-6'), ('Environmental Education, by', 'Environmental Education\u2019, by'), ('support you.\u2019', 'support you.\u201d'),
       ('the teacher. \u2018', 'the teacher.\u2019'), ('Child-Cantered', 'Child-Centered'), ('Vivian Gussin Paley\t', 'Vivian Gussin Paley,\t'), ('interactions and play."', 'interactions and play.\u201d')]
KEEP_SPELLING = ['Child-Centered Play Therapy', 'National Program for Playground Safety', 'World Leisure Organization', 'rigor', 'civilization', 'we recognize what', 'at least recognize', 'civilized race', 'Practicing Reality']

NIF = 'https://nifplay.org/'; LEGO = 'https://www.legofoundation.com/'; CE = 'https://www.child-encyclopedia.com/'
_x = CE + 'play/according-experts/'; _y = CE + 'pdf/expert/play/according-experts/'
LINKS = {'https://www.legofoundation.com/en/': LEGO, 'https://learningthroughplay.com/': LEGO, 'https://learningthroughplay.com/about-us/the-lego-foundation': LEGO + 'about-the-lego-foundation/',
         'https://learningthroughplay.com/explore-the-research': LEGO + 'insights/research-reports/',   # learningthroughplay.com has moved into legofoundation.com; these pages are gone
         NIF + 'consequences-of-play-deprivation/': NIF + 'resources/library/consequences-play-deprivation', NIF + 'profile/panksepp/': NIF + 'resources/scientists/jaak-panksepp',
         NIF + 'play-science/play-scientists-and-play-experts/': NIF + 'resources/scientists', NIF + 'library-of-play/articles/': NIF + 'resources/library', NIF + 'books/': NIF + 'resources/library',
         NIF + 'play-science/scientific-disciplines-researching-play/': NIF + 'resources/scientists', NIF + 'what-is-play/biological-drive-to-play/': NIF + 'science/foundations',
         NIF + 'books/play-how-it-shapes-the-brain-opens-the-imagination-and-invigorates-the-soul/': NIF + 'resources/library/play-how-it-shapes-brain-opens',   # the Institute's site was rebuilt: its new pages
         NIF + 'videos/8286/': 'https://www.youtube.com/watch?v=65e2qScV_K8',   # the talk itself, on TEDx's own channel
         'https://realplaycoalition.com/': 'https://www.ikea.com/us/en/this-is-ikea/community-engagement/the-real-play-coalition-working-together-to-spotlight-play-pubb4e5f2a2/',   # the old address opens a gambling page; IKEA is a founder
         'http://www.playwork.co.uk/': 'https://www.glos.ac.uk/playwork-partnerships/', 'http://www.ultimateblockparty.com/': 'https://playfullearninglandscapes.com/projects/the-ultimate-block-party/',
         'https://allianceforchildhood.org.uk/': 'https://www.allianceforchildhood.eu/',   # the UK site is gone: the European network
         'https://www.pgpedia.com/i/international-play-association-world': 'https://pgpedia.com/',
         'https://metapsychology.net/index.php/book-review/the-power-of-play/': 'https://www.museumofplay.org/app/uploads/2022/01/1-1-book-review-2_0.pdf',   # the review in the American Journal of Play, as his other reviews
         'https://www.naeyc.org/store/From-Play-to-Practice': 'https://www.naeyc.org/node/237'}
LINKS.update({_x + s: _y + s for s in ('plays-potential-early-literacy-development', 'play-and-disability', 'play-pedagogy-and-playworlds', 'play-and-early-literacy-development-comments-christie-and-roskos',
              'play-commenting-smith-pellegrini-christie-roskos-samuelsson-pramling-baumer', 'curriculum-and-play-early-child-development')})   # PDF badges that opened a web page: the PDF
TOP = 'https://caroltorgan.com/100-top-play-resources/'
LINE_LINK = {74: (TOP, 'https://empowerplaygrounds.org/'), 75: (TOP, 'http://www.fairplay31.online/')}   # Word's link opened the list again
JHNA = 'https://jhna.org/articles/homo-ludens-pieter-bruegels-childrens-games-humanist-educators/'
GONE = ['https://learningthroughplay.com/let-s-play?ages=3-6%20years', NIF + 'videos/state-of-play-science-summit/']   # no working copy found: the words stay, without a link
ADD_PDF = {40: 'https://cms.learningthroughplay.com/media/zbcd21td/neuroscience-review_web.pdf', 212: 'https://freeplaynetwork.org.uk/pubs/bestplay.pdf', 357: 'https://rainbow-nursery.info/wp-content/uploads/2015/08/free-play-in-early-childhood.pdf'}   # "PDF" or a title without a link in Word
IBE = 'https://digitalcollections.exhibits.ibeunesco.org/exhibit/learning/'
SA = ('https://worldforumfoundation.org/wp-content/uploads/2024/05/Play-Activities-Tip-Sheet-by-Ruby-Motaung-South-Africa.pdf', 'https://worldforumfoundation.org/wp-content/uploads/2024/05/South-African-Indigenous-Play-Games-Ruby-Motaung.pdf')

GREENS = {65, 140, 196, 260, 322, 386}
TITLES = {7, 10, 28, 29, 30, 36, 38, 39, 40, 41, 42, 53, 55, 58, 60, 142, 145, 148, 151, 154, 157, 170, 198, 202, 206, 209, 212, 215, 218, 223, 224, 225, 227, 230, 263, 267, 268, 269, 272, 274, 276, 280, 283, 286,
          293, 325, 329, 331, 333, 335, 338, 340, 342, 345, 348, 351, 354, 357, 360, 405, 413, 415, 416}
OPENS = {142, 145, 148, 151, 154, 157, 230, 325, 331, 333, 335, 338, 340, 342, 345, 348, 351, 354, 357, 360, 405, 413}   # titles that open an entry (no red name above them)
OPENP = {323, 328}   # a line that opens an entry with a red name inside it
QUOTES = {13: (13,), 45: (45,), 62: (62, 63), 103: (103,), 130: (130,), 160: (160, 161), 187: (187,), 236: (236,), 295: (295,), 363: (363,), 410: (410, 411), 419: (419, 420)}
FLOATS = {3: 'image1', 54: 'image2', 59: 'image3', 61: 'image4', 228: 'image7', 414: 'image9', 417: 'image10'}   # beside the first line of text, never the title (20 Oct)
ORGS, REPLAY, FACTS, BOOKS = range(69, 99), range(111, 129), range(171, 185), range(387, 398)
GAP = {29: 40, 30: 40, 31: 30, 32: 30, 35: 30, 37: 40, 222: 22, 400: 22, 401: 30, 402: 30}


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    import docx
    from docx.oxml.ns import qn
    a = sys.argv; P = list(docx.Document(a[a.index('--docx') + 1]).paragraphs)
    fl = {}
    for f in main.select('figure'):
        k = os.path.splitext(f.find('img')['data-name'])[0]
        if k not in fl:
            f = f.extract()
            if f.has_attr('style'): f['style'] = ';'.join(x for x in f['style'].split(';') if x.strip() and not x.strip().startswith('--h:'))
            fl[k] = f
    assert sorted(fl) == sorted('image%d' % k for k in range(1, 11)), sorted(fl)
    def FL(k, c=''): return '<div class="mm-float%s"><div class="mm-imgs">%s</div></div>' % (c, fl.pop(k))
    hitfix, used = set(), set()
    def tidy(t): return t.replace('\u00a0', ' ').replace('\u00ad', '-').replace("'", '\u2019').replace('\u2013', '-')
    def pieces(i):
        """Word's pieces of a line with the corrections made across them, and the links put right"""
        pcs = [[tidy(x[0])] + list(x[1:]) for x in _runs(P[i], qn)]
        full = ''.join(x[0] for x in pcs)
        for o, n in FIX:
            k = full.find(o)
            if k < 0: continue
            hitfix.add(o); pos = 0; first = True
            for x in pcs:
                b, e = pos, pos + len(x[0]); pos = e
                lo, hi = max(b, k), min(e, k + len(o))
                if lo < hi: x[0] = x[0][:lo - b] + (n if first else '') + x[0][hi - b:]; first = False
            full = ''.join(x[0] for x in pcs)
        for x in pcs:
            h = x[3]
            if not h: continue
            h0 = h.split('#')[0] if h.startswith(NIF) else h
            if i in LINE_LINK and h == LINE_LINK[i][0]: h = LINE_LINK[i][1]; used.add(i)
            elif h in GONE: used.add(h); h = None
            elif h.startswith('file:'): h = JHNA; used.add('file')
            elif h0 in LINKS: used.add(h0); h = LINKS[h0]
            x[3] = h
        if i == 289:
            b = [x for x in pcs if x[3]]; assert {x[3] for x in b} == {SA[0]}, b
            b[-1][3] = SA[1]   # both badges open the tip sheet in Word: the games, as on the World Forum's own page
        return pcs
    def A(h, t, c=''): return '<a%s href="%s" rel="noopener" target="_blank">%s</a>' % (c, _esc(h), t)
    def split(pcs):
        """badges (links reading PDF, in Word's order) and the other pieces"""
        pdf, body = [], []; prev = None
        for x in pcs:
            if x[3] and re.fullmatch(r'\s*P?D?F?\s*', x[0]) and x[0].strip():
                if x[3] != prev: pdf.append(x[3])
                prev = x[3]; continue
            if x[3] and not x[0].strip() and x[3] == prev: continue
            body.append(x)
        return pdf, body
    def B(pdf): return ''.join(' ' + A(h, 'PDF', ' class="pdf"') for h in pdf)
    def inline(pcs):
        h = _pieces_html([x if x[0] != '\t' else [' '] + x[1:] for x in pcs])
        return re.sub(r'  +', ' ', h).strip()
    def title(i, pcs):
        pdf, body = split(pcs)
        if i in ADD_PDF: body = [[re.sub(r'\s*PDF\s*$', '', x[0])] + x[1:] for x in body]; pdf.append(ADD_PDF[i])
        tail = ''
        if i == 209: k = next(j for j, x in enumerate(body) if '(' in x[0]); tail = ' <span class="meta">(interactive)</span>'; body = body[:k]
        out = ''; cur = []
        for x in body:
            if x[0] == '\t': x = [' '] + x[1:]
            k = ('a', x[3]) if x[3] else ('b' if x[1] in BLUES else 'k', x[2])
            if not x[0].strip() and cur: cur[-1][1] += x[0]; continue
            if cur and cur[-1][0] == k: cur[-1][1] += x[0]
            else: cur.append([k, x[0]])
        for k, t in cur:
            t = re.sub(r'\s+', ' ', t); l, r = (' ' if t[:1] == ' ' else ''), (' ' if t[-1:] == ' ' else ''); c = _esc(t.strip())
            if k[0] == 'a': c = A(k[1], c)
            elif k[0] == 'k': c = '<span class="mm-ink">%s</span>' % c
            out += l + c + r
        out = re.sub(r'  +', ' ', out).strip()
        if i == 218: out = A(IBE, 'Learning Through Play') + ' <span class="mm-ink">(Exhibition)</span>'
        if out.endswith('.') and i in (202, 263, 274): out = out[:-1]
        return '<div class="res-item"%s><span class="res-title">%s</span>%s%s</div>' % (' data-gap="%d"' % GAP[i] if i in GAP else '', out, B(pdf), tail)
    secs = [[]]; entry = None; lst = []
    def close():
        nonlocal entry
        if entry: secs[-1].append('<div class="res-entry">%s</div>' % ''.join(entry))
        entry = None
    done = set(); nt = 0; n = 0
    skip = {k for q in QUOTES.values() for k in q} | {q[-1] + 1 for q in QUOTES.values()}
    for i in range(1, len(P)):
        if i in QUOTES:
            close(); ls = [re.sub(r'\s+', ' ', ''.join(x[0] for x in pieces(k))).strip() for k in QUOTES[i]]; c = re.sub(r'\s+', ' ', ''.join(x[0] for x in pieces(QUOTES[i][-1] + 1))).strip()
            secs[-1].append('<blockquote class="pullquote mm-centred"%s><p>%s</p><cite>%s</cite></blockquote>' % ({410: '', 130: ' data-mm-side'}.get(i, ' data-gap="40"'), ' <br class="mm-wb"/>'.join(_esc(x) for x in ls), _esc(c))); n += 1; continue
        if i in skip: continue
        if i == 406: entry.append('<div class="mm-row mm-rowleft"><div class="mm-imgs">%s</div></div>' % fl.pop('image8')); continue
        pcs = pieces(i)
        txt = ''.join(x[0] for x in pcs).strip()
        if not txt or i == 418: continue   # 418: a lone quotation mark
        n += 1
        if i in (4, 5, 6):
            lst.append(inline(pcs))
            if i == 6: entry.append('<ol>%s</ol>' % ''.join('<li>%s</li>' % x for x in lst))
            continue
        if i in GREENS:
            close(); t = re.sub(r'\s+', ' ', txt); secs.append(['<h2 class="mm-hc-00B050" id="%s">%s</h2>' % (re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-'), _esc(t))]); continue
        if i in ORGS or i in REPLAY:
            lst = lst if i not in (69, 111) else []
            lst.append('<span class="mm-ci">%s</span>' % inline(pcs))
            if i == 98: entry.append('<p class="res-desc mm-cols" data-gap="40">%s</p>' % ' '.join('<span>%s</span>' % ' '.join(x) for x in (lst[:15], lst[15:])))
            if i == 128: entry.append('<div class="mm-beside" data-gap="40"><p class="res-desc mm-cl1">%s</p><div class="mm-side">%s%s</div></div>' % (' '.join(lst), fl.pop('image5'), fl.pop('image6')))
            continue
        if i in FACTS:
            pdf, body = split(pcs); assert len(pdf) == 1, i
            t = inline(body).rsplit(' ', 1)   # the badge stays with its title's last word on phones
            entry.append('<p class="res-desc mm-fact %s" data-gap="30">%s <span class="mm-keep">%s%s</span></p>' % ('mm-f1' if i < 176 else 'mm-f2', t[0], t[1], B(pdf))); continue
        if i in BOOKS:
            if i == 387: entry = []
            k = next(j for j, x in enumerate(pcs) if x[0] == '\t')
            entry.append('<p class="res-desc mm-book"%s><span>%s</span> <span>%s</span></p>' % ('' if i == 387 else ' data-gap="30"', inline(pcs[:k]), re.sub(r'\.?</em>(</a>)?\.?\s*$', r'</em>\1', re.sub(r'\s*\.\s*$', '', inline(pcs[k:]).replace('.</em></a>', '</em></a>')).replace('<span class="mm-blue"><em>.</em></span>', '').replace('<em>.</em>', '')))); continue
        if i in (288, 289, 290):
            if i == 288:
                k = next(j for j, x in enumerate(pcs) if '\n' in x[0] or x[0].startswith('India')); close()
                entry = ['<h3 class="material-name res-src">%s</h3>' % _src_html([[x[0], x[1] or '000000'] + x[2:] for x in pcs[:k]])]; pcs = [x for x in pcs[k:] if x[0] != '\n']
            cells = [[]]
            for x in pcs:
                if x[0] == '\t':
                    if cells[-1]: cells.append([])
                else: cells[-1].append(x)
            flat = [x for c in cells for x in c]; pdf, body = split(flat); assert len(pdf) == 2, (i, pdf)
            bl = [re.sub(r'\s+', ' ', x[0]).strip() for x in body if x[1] in BLUES and x[0].strip()]; nm = re.sub(r'\s+', ' ', ''.join(x[0] for x in body if x[1] not in BLUES)).strip()
            k = ' '.join(bl).index('Sheet') + 5; t1, t2 = ' '.join(bl)[:k].strip(), ' '.join(bl)[k:].strip()
            entry.append('<p class="res-desc mm-trio"><span>%s</span> %s</p>' % (_esc(nm), ' '.join('<span class="mm-tc"><span class="mm-blue">%s</span> %s</span>' % (_esc(t), A(h, 'PDF', ' class="pdf"')) for t, h in ((t1, pdf[0]), (t2, pdf[1]))))); continue
        first = next(x for x in pcs if x[0].strip())
        if first[1] in REDS and i not in OPENP:
            close(); entry = ['<h3 class="material-name res-src">%s</h3>' % _src_html([x for x in pcs if x[0] != '\t'])]; continue
        if i in OPENP: close(); entry = []
        if i in TITLES:
            nt += 1
            if i in OPENS: close(); entry = []
            entry.append(title(i, pcs)); continue
        if i in FLOATS: entry.append(FL(FLOATS[i]))
        if i == 222: pcs = [[x[0], '' if x[1] in REDS else x[1]] + x[2:] for x in pcs]   # a stray red in the middle of his sentence on Peter Gray
        pdf, body = split(pcs); h = re.sub(r'([,.])</a>', r'</a>\1', inline(body))   # a comma or full stop stands outside its link
        if i == 2: assert '>Project Zero</a>' in h; h = h.replace('>Project Zero</a>', '><span class="mm-hc-EE0000">Project Zero</span></a>')   # red in Word
        if i == 323: assert '>Jaak Panksepp</a>' in h; h = h.replace('>Jaak Panksepp</a>', '><span class="mm-hc-EE0000">Jaak Panksepp</span></a>', 1)
        if i == 31: o = '<span class="mm-blue">Playful Learning and Joyful Parenting.</span>'; assert h.endswith(o); h = h[:-len(o)] + '<span class="mm-blue">Playful Learning and Joyful</span> <span class="mm-keep"><span class="mm-blue">Parenting.</span>%s</span>' % B(pdf); pdf = []
        if i == 273: assert '.\u201d <a' in h; h = h.replace('.\u201d <a', '.\u201d\u2003<a')   # Word: a tab, then the link, on the same line
        if i == 35: assert 'aged 3 - 6' in h; h = h.replace('aged 3 - 6', 'aged <span class="mm-keep">3 - 6</span>')
        if pdf: w = h.rsplit(' ', 1); w1 = w[1]; h = '%s <span class="mm-keep">%s%s</span>' % (w[0], w1, B(pdf)) if '<' not in w1 else h + B(pdf)
        entry.append('<p class="res-desc"%s>%s</p>' % (' data-gap="%d"' % GAP[i] if i in GAP else '', h))
    close(); assert nt == len(TITLES) and not fl, (nt, len(TITLES), list(fl))
    miss = [o for o, _ in FIX if o not in hitfix]; assert not miss, miss
    want = set(LINKS) | set(LINE_LINK) | set(GONE) | {'file'}; assert want == used, want ^ used
    main.clear()
    main.append(BeautifulSoup(''.join('<section class="section">%s</section>' % ''.join(x) for x in secs), 'html.parser'))
    main.append(BeautifulSoup('<script id="mm-first-entry-gap"></script>', 'html.parser').script)   # under the first name 22, as under every other (owner 25 Dec 18:46)
    main.find('script', id='mm-first-entry-gap').string = "document.addEventListener('DOMContentLoaded',function(){var h=document.querySelector('main .res-entry > .res-desc');if(h)h.setAttribute('data-gap','22');});"
    # Project Tools has two PDFs: its first stands in the column of the lines round it, the second 24 after it (the method of English Resources 4, 22 Dec)
    src = open(os.path.join(_D, 'english-resources-4.py'), encoding='utf-8').read(); k = src.index('<style id="mm-twopdf-css">'); css2 = src[k:src.index('</style>', k) + 8].replace('margin-left:10px', 'margin-left:24px'); k = src.index('<script id="mm-twopdf-js">'); js2 = src[k:src.index('</script>', k) + 9]
    it = next(x for x in main.select('div.res-item') if x.get_text().startswith('Project Tools')); bs = it.find_all('a', class_='pdf'); w = BeautifulSoup('<span class="mm-twopdf"></span>', 'html.parser').span; bs[0].insert_before(w); w.append(bs[0].extract()); w.append(' '); w.append(bs[1].extract())
    for z in (css2, js2): main.append(BeautifulSoup(z, 'html.parser'))
    q = main.select_one('blockquote[data-mm-side]'); del q['data-mm-side']; q['class'] = q['class'] + ['mm-afterside']   # its space by the page's style: on phones the two images stand above it
    for q in main.select('blockquote + .res-entry'):   # after a quotation: a red name 50, a blue title 40 (the agent's review, 2 Jan)
        x = next(c for c in q.children if getattr(c, 'name', None)); x['data-gap'] = '50' if x.name == 'h3' else '40'
    hr = [l['href'] for l in main.find_all('a', href=True)]
    report.append(('settings', 'text area rebuilt from Word in the template\'s entry style: %d lines, %d entries, %d links' % (n, len(main.select('.res-entry')), len(hr)), ''))


CSS = ('@media (min-width:641px){html body main .mm-float .pim,html body main .mm-side .pim{height:120px !important;width:auto !important}}'   # owner 7 Nov: images beside text 120 high, every page
       'html body main .res-title .mm-ink{color:#000 !important}@media (min-width:641px){html body main .mm-float .pim:has(img[src*="007-480"],img[src*="009-480"]){position:relative;top:4px}}'
       'html:not(#mm-q):not(#mm-r) body main .mm-afterside{margin-top:-4px !important}@media (max-width:640px){html:not(#mm-q):not(#mm-r) body main .mm-afterside{margin-top:24px !important}}'
       'html body main .mm-ci{display:block}html body main .mm-ci + .mm-ci{margin-top:8px}'   # 30 between the lines of the link lists, which Word sets apart (22 is the line's own)
       '@media (min-width:641px){html body main .mm-cols,html body main .mm-beside{display:grid;grid-template-columns:1fr 1fr;column-gap:24px;text-align:left !important}html body main .mm-side{display:flex;flex-direction:column;gap:34px;padding-top:50px;align-items:flex-start}'
       'html body main .mm-book{display:grid;grid-template-columns:200px 1fr;column-gap:24px;text-align:left !important}'
       '}@media (min-width:740px){html body main .mm-fact .mm-keep > a.pdf{position:absolute;margin-left:0 !important;margin-top:7px !important}html body main .mm-fact{position:relative}html body main .mm-f1 .mm-keep > a.pdf{left:326px}html body main .mm-f2 .mm-keep > a.pdf{left:602px}}@media (max-width:640px){html body main .res-item > a.pdf[href*="Creating_Environments_For_Children"]{margin-left:20.4px !important}}html body main .mm-twopdf > a.pdf[href*="CE-Final-1.8"]{margin-left:20.4px !important}@media (min-width:831px) and (max-width:1179px){html body main p.res-desc:has(a[href*="m2ppe2u4"]){text-align:left !important}}'   # Word: the PDFs in two columns, 24 after the longest title of each group
       '@media (min-width:1180px){html body main .mm-trio{display:grid;grid-template-columns:minmax(0,404px) 260px 1fr;column-gap:24px;text-align:left !important}}'
       '@media (min-width:768px) and (max-width:1179px){html body main .mm-trio{display:grid;grid-template-columns:260px 1fr;column-gap:24px;text-align:left !important}html body main .mm-trio > span:first-child{grid-column:1/-1}}'
       '@media (max-width:767px){html body main p.mm-trio{display:block !important}html body main .mm-trio > span{display:block}}@media (max-width:1179px){br.mm-wb{display:none}}'
       '@media (max-width:640px){html body main p:is(.mm-cols,.mm-book,.mm-cl1){display:block !important}html body main .mm-cols > span{display:block}html body main .mm-cols > span + span{margin-top:8px}html body main .mm-side{margin-top:24px}html body main .mm-side figure + figure{margin-top:24px}html body main .mm-book > span{display:block}}'
       'html:not(#mm-q):not(#mm-r):not(#mm-s):not(#mm-t):not(#mm-u):not(#mm-v) body main blockquote.mm-centred cite{padding-left:0 !important;text-indent:0 !important;text-align:center !important}'   # the source centred under its quotation, as in Word
       'html body main .res-entry:has(> .mm-rowleft){padding-bottom:5px !important}@media (min-width:641px){html body main .res-entry:has(> .mm-rowleft){margin-bottom:-20px !important}}'   # 40 from the covers to the quotation (35 by the template)
       '@media (max-width:640px){html body main .mm-side .pim{height:150px !important;width:auto !important}html body main .mm-rowleft .pim{height:auto !important;width:100% !important;max-width:342px}html body main .res-item > .meta{margin-left:20px}}'
       'html body main .mm-tc > a.pdf,html body main .mm-keep > a.pdf{margin-left:20.4px !important}html body main .mm-tc{white-space:nowrap}')
