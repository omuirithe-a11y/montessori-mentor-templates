# 4.2.1 Outdoor Play - Spaces and Resources - page settings (2 Jan 2027), Resources template, entry style of 4.1.1 Play Resources
# Word: Drive 1_yYoJ-HhZ1RRCaWLpIbP1madb7R8MoIS (9eb7f3e7); PDF 1ugIF8NCngwW8s2e95Uk_O2j0yHWf6m8N (b681d0eb)
# His answers, 2 Jan 2027 16:14-16:20: no faces blurred; title on two lines; the tall slide image 900 high; the sandpit image once; Play England one report, one label
import re, os, sys, runpy
_D = os.path.dirname(os.path.abspath(__file__))
_H = runpy.run_path(os.path.join(_D, 'books-by-montessori.py'))
_runs, _pieces_html, _esc, REDS, BLUES = _H['_runs'], _H['_pieces_html'], _H['_esc'], _H['REDS'], _H['BLUES']
NO_TOC = True   # Word has no contents list
TITLE_LINES = ('Nature Play Spaces, Natural Landscapes, Playscapes and Playgrounds', 'Resources')   # "Follow the precedent", 16:16
# typos corrected (27 Oct: correct all typos; listed for him): paragraph, words in Word, words on the page
FIX = [(84, '"more active play for 9-12-year-olds"', '\u201cmore active play for 9-12-year-olds\u201d'), (121, 'the fi eld', 'the field'), (128, 'aericles', 'articles'), (136, 'intergenerational audience. ', 'intergenerational audience.\u2019'),
       (166, 'series of articles from on how', 'series of articles on how'), (180, 'PlaygroundIDEAS a non', 'PlaygroundIDEAS, a non'), (203, 'National Study of Neighbourhood Parks', 'National Study of Neighborhood Parks'), (203, 'Los Angele s,', 'Los Angeles,'), (203, 'over a 6 month period', 'over a 6-month period'),
       (204, 'designs. an extremely', 'designs, an extremely'), (206, 'PDF\u2019s', 'PDFs'), (207, 'Articles / Reports', 'Articles/Reports'), (208, 'brochures \u2026', 'brochures\u2026'), (217, 'natural playground,', 'natural playgrounds,'),
       (294, 'of full size fragments', 'of full-size fragments'), (344, 'creator of of the', 'creator of the'), (344, 'and play space.\u2019', 'and play space.\u201d\u2019'), (362, 'A step-by step guide', 'A step-by-step guide'), (406, 'accessible playgrounds', 'accessible playgrounds.'),
       (409, 'They have a, exhaustive', 'They have an exhaustive'), (409, 'useful organizations', 'useful organisations'), (413, 'designers, and communities\u2019 strategies', 'designers, and communities strategies'), (413, 'of all abilities.\u201d', 'of all abilities.\u2019'),
       (431, 'allowing them to practice', 'allowing them to practise'), (431, 'over-or under-stimulated', 'over- or under-stimulated'), (438, 'Gardens, and Playground ', 'Gardens, and Playgrounds '), (438, 'Knight. 2006.', 'Knight. (2006)'),
       (442, 'child- friendly', 'child-friendly'), (445, 'environment -toys, schools, playgrounds, and streets- shapes', 'environment - toys, schools, playgrounds, and streets - shapes'), (445, 'children\u2019s behavior', 'children\u2019s behaviour'), (445, 'design or ar chitecture', 'design or architecture')]
KEEP_SPELLING = ['Human-Centered', 'Impact Program', 'design and program public', 'we must recognize', 'Neighborhood Parks', 'The Ability Center', 'Ability Center\u2019s']   # names, published titles and quoted words
ARCH = 'https://apldca.org/wp-content/uploads/2026/12/CLD-Summer-2019.pdf#page=31'
LINKS = {'https://natureexplore.org/outdoor-classroom-design/portfolio/': 'https://naturalearning.org/blog/category/projects/',   # 2 Jan, 18:28
         'https://www.washingtonpost.com/lifestyle/2023/06/30/future-of-the-playground/': 'https://naturalearning.org/playgroundfuturewp',   # 2 Jan, 18:28
         'https://merl.reading.ac.uk/explore/online-exhibitions/design-for-play-landscape-institute/': 'https://www.folar.uk/folar-talks/landscape-design-for-childrens-play',   # 2 Jan, 18:28
         'https://www.accessibleplayground.net/maras-publications/?doing_wp_cron=1782947194.3458030223846435546875': 'https://elink.io/embed/9c9ff87', 'https://www.accessibleplayground.net/wp-content/uploads/2016/05/Inclusive-Play-Design-Guide-LowRes-2.pdf': 'https://s3.amazonaws.com/hoth.bizango/assets/22798/Inclusive_Play_Guide.pdf',   # the site has moved and both pages are gone: live copies found 2 Jan
         'https://www.californialandscapedesign.org/designing-outdoor-play-spaces-for-children': ARCH,   # the old address opens a general magazine page; the whole issue, at the article's page
         'http://www.planetearthplayscapes.com/': 'https://rustykeeler.com/',   # gone; the site of its designer
         'file:///Users/mac/MEGA/Montessori/1.%20Website/4.%20Play/features': 'https://www.studioludo.org/features', 'file:///Users/mac/Downloads/po-manual-june-2024.pdf': 'https://playingout.net/files/po-manual-june-2024.pdf'}   # Word's links are files on his Mac
REPORT = 'https://rethinkingchildhood.com/wp-content/uploads/2017/08/street-play-public-health-bristol-u.pdf'   # "PDF" without a link in Word
TRACK = re.compile(r'[?&](utm_[a-z]+|_hsmi|ad_campaign|doing_wp_cron|__cf_chl_f_tk)=[^&#]*')   # tracking codes, as on 2.4.2

SHOWN_SIZE = {'image20.jpeg': 1800}   # the tall slide image stands 900 high: its copy on the page twice that, so it is sharp

# the order of the page. G green heading, E entry (r red name, t blue title, tN title in label column N, d description, l line of links set 30 apart, o numbered list, F image beside), ROW images left to right as in his PDF
ROWS = {1: (5, 4, 3, 2), 2: (12, 11, 10, 9, 8), 3: (13, 14, 15), 4: (19, 18, 16, 17), 5: (22, 21, 24, 23), 6: (27, 26, 25), 7: (30, 29, 28), 8: (35, 34, 33, 32, 31), 9: (38, 39, 36, 37), 10: (45, 43, 44)}
PAGE = '''G2
E t3 d4 d5
E t6 F1 d7 t8 d9 t10 d11 d12
E r14 t15
E t17 d18 d19
E t21 d22
E r24 d25
E r27 tA28 tA29 d30
ROW1
G70
E r72 t73 d74 d75 d76 d77 d78
E t80 d81 d82 o83-85
E r87 d88 tB89 d90 U91-100 t102 d103 t105 d106 t108 d109 t111 d112 t114 d115 t117 d118 t120 d121
ROW2
E r127 d128 tC129 tC130 tC131 d132 t133 d134 t135 d136 t137 d138 t139 d140 d141
E r143 t144
E r146 d147
ROW3
E r154 d155 tD156 tD157 tD158 d159
E r161 t162 d163
E r165 d166 l167 l168 l169 l170
E r172 d173
E r175 t176
E r178 t179 d180
ROW4
E r188 t189 d190
E r192 t193 d194
E r196 F20 d196 r198 d199 t200 d201 t202 d203 d204 H205-210
E r212 t213 d214
E r216 d217 d218 d219 d220
E r222 d223
E r225 d226
E r228 d229
E r231 d232 T233-234
ROW5
E r237 t238 d239 P241-250
E r253 d253
E r255 d256 d257 d258 n259-261
E t263 d264
E t266 d267
E t269 d270
E t272 d273
ROW6
E r280 d281
E r283 d284
E r286 d287 t288 d289 t290 d291
E r293 d294 d295
ROW7
G342
E r343 d344 t345 d346 t347 d348
E r350 t351 d352
E r354 d355 tE356 tE357 d358 t359 d360 t361 d362 t363 d364
E r366 t367 t368 d369
E r371 t372 d373
E r375 d376 t377
ROW8
G405
E r406 d406
E r408 d409
E r411 t412 d413
E r414 d415 t416 d417
E r419 tF420
E r422 tF423 d424
E r426 d427
E r429 t430 d431
ROW9
G437
E t438 F40 d439
E t441 F41 d442
E t444 F42 d445
ROW10'''
GAP = {12: 22, 75: 30, 76: 30, 77: 30, 78: 30, 218: 30, 295: 30, 219: 22, 220: 22, 368: 22}   # set apart in Word as paragraphs; 368: the sub-title of the title above it


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    import docx
    from docx.oxml.ns import qn
    a = sys.argv; P = list(docx.Document(a[a.index('--docx') + 1]).paragraphs); fl = {}
    for f in main.select('figure'):
        k = int(re.search(r'\d+', f.find('img')['data-name'])[0]); f = f.extract()
        if f.has_attr('style'): f['style'] = ';'.join(x for x in f['style'].split(';') if x.strip() and not x.strip().startswith('--h:'))
        fl.setdefault(k, f)
    assert sorted(fl) == list(range(1, 46)), sorted(fl)
    hit, used, seen = set(), set(), set()
    A = lambda h, t, c='': '<a%s href="%s" rel="noopener" target="_blank">%s</a>' % (c, _esc(h), t)
    def tidy(t):
        t = t.replace('\u00a0', ' ').replace('\u2011', '-').replace('\u2013', '-'); t = re.sub(r'(?<=\S)\u2014(?=\S)', ' - ', t).replace('\u2014', '-')
        return re.sub(r"(^|[\s(])'(?=\w)", '\\1\u2018', t).replace("'", '\u2019')
    def pieces(i):
        seen.add(i); pcs = [[tidy(x[0])] + list(x[1:]) for x in _runs(P[i], qn)]
        full = ''.join(x[0] for x in pcs)
        m = re.search(r'  +', full)
        while m:   # double spaces across Word's pieces
            k = m.start() + 1; pos = 0
            for x in pcs:
                if pos <= k < pos + len(x[0]): x[0] = x[0][:k - pos] + x[0][k - pos + 1:]; break
                pos += len(x[0])
            full = ''.join(x[0] for x in pcs); m = re.search(r'  +', full)
        for n, (j, o, w) in enumerate(FIX):
            if j != i: continue
            k = full.find(o)
            if k < 0: continue
            hit.add(n); pos = 0; p = 0
            while p < min(len(o), len(w)) and o[p] == w[p]: p += 1
            q = 0
            while q < min(len(o), len(w)) - p and o[-1 - q] == w[-1 - q]: q += 1
            lo0, hi0, new, done = k + p, k + len(o) - q, w[p:len(w) - q], False   # only the letters that differ change, so links and colours keep their words
            for x in pcs:
                b, e = pos, pos + len(x[0]); pos = e; lo, hi = max(b, lo0), min(e, hi0)
                if lo < hi: x[0] = x[0][:lo - b] + ('' if done else new) + x[0][hi - b:]; done = True
                elif lo0 == hi0 and b < lo0 <= e and not done: x[0] = x[0][:lo0 - b] + new + x[0][lo0 - b:]; done = True
            assert done, (i, o); full = ''.join(x[0] for x in pcs); assert w in full, (i, full)
        for x in pcs:
            if x[3]:
                if x[3] in LINKS: used.add(x[3]); x[3] = LINKS[x[3]]
                x[3] = re.sub(r'^([^?]*)&', r'\1?', TRACK.sub('', x[3]))
        return [x for x in pcs if x[0]]
    def split(pcs):
        pdf, body, prev = [], [], None
        for x in pcs:
            if x[3] and re.fullmatch(r'\s*P?D?F?\s*', x[0]) and x[0].strip():
                if x[3] != prev: pdf.append(x[3])
                prev = x[3]; continue
            if x[3] and not x[0].strip() and x[3] == prev: continue
            body.append(x)
        return pdf, body
    B = lambda pdf: ''.join(' ' + A(h, 'PDF', ' class="pdf"') for h in pdf)
    def inline(pcs):
        h = re.sub(r'  +', ' ', _pieces_html([x if x[0] not in '\t\n' else [' '] + x[1:] for x in pcs])).strip()
        return re.sub(r'([,.])</a>', r'</a>\1', h)   # a comma or full stop stands outside its link
    def col(x): return 'a' if x[3] else 'b' if x[1] in BLUES else 'r' if x[1] in REDS else 'k'
    def red(i):
        pcs = pieces(i); k = next((j for j, x in enumerate(pcs) if x[0] == '\n'), len(pcs)); pdf, body = split(pcs[:k]); out, cur = '', []
        for x in body:
            c = ('a' if x[3] and x[1] not in REDS else 'A' if x[3] else col(x), x[3])
            if not x[0].strip() and cur: cur[-1][1] += ' ' if x[0] == '\t' else x[0]; continue
            if cur and cur[-1][0] == c: cur[-1][1] += x[0]
            else: cur.append([c, x[0]])
        for (c, h), t in cur:
            t = re.sub(r'\s+', ' ', t); e = _esc(t.strip()); l, r = (' ' if t[:1] == ' ' else ''), (' ' if t[-1:] == ' ' else '')
            e = A(h, e, ' class="mm-link"') if c == 'a' else A(h, e) if c == 'A' else e if c == 'r' else '<span class="mm-%s">%s</span>' % ('blue' if c == 'b' else 'ink', e); out += l + e + r
        return '<h3 class="material-name res-src">%s%s</h3>' % (re.sub(r'  +', ' ', out).strip(), B(pdf))
    def title(i, grp=''):
        pdf, body = split(pieces(i)); cur, out = [], ''
        if i in (367, 368): body = [[re.sub(r'\s*PDF\s*$', '', x[0])] + x[1:] for x in body]; pdf = [REPORT] if i == 367 else []
        for x in body:
            x = [' '] + x[1:] if x[0] == '\t' else x; k = (('a', x[3]) if x[3] else ('b' if x[1] in BLUES else 'k', x[2]))
            if not x[0].strip() and cur: cur[-1][1] += x[0]; continue
            if cur and cur[-1][0] == k: cur[-1][1] += x[0]
            else: cur.append([k, x[0]])
        for k, t in cur:
            t = re.sub(r'\s+', ' ', t); l, r = (' ' if t[:1] == ' ' else ''), (' ' if t[-1:] == ' ' else ''); c = _esc(t.strip())
            out += l + (A(k[1], c) if k[0] == 'a' else '<span class="mm-ink">%s</span>' % c if k[0] == 'k' and c else c) + r
        out = re.sub(r'  +', ' ', out).strip()
        if pdf and out.endswith('.'): out = out[:-1]
        if i == 430: out = re.sub(r'</a>\s*<span class="mm-ink">- Playgrounds</span>|</a>\s*<a[^>]*>\s*- Playgrounds</a>', ' - Playgrounds</a>', out); assert out.endswith('Playgrounds</a>') and out.count('<a') == 1, out
        return '<div class="res-item"%s%s><span class="res-title">%s</span>%s</div>' % (' data-pdf-group="%s"' % grp if grp else '', ' data-gap="%d"' % GAP[i] if i in GAP else '', out, B(pdf))
    def desc(i, gap=None):
        pcs = pieces(i); k = next((j for j, x in enumerate(pcs) if x[0] == '\n'), None)
        if k is not None: pcs = pcs[k + 1:]
        pdf, body = split(pcs); assert not pdf, i
        while body and not body[0][0].strip(): body = body[1:]
        while body and not body[-1][0].strip(): body = body[:-1]
        parts = [[]]   # a tab of Word inside a line: the template's 24 (span.mm-lsp)
        for x in body:
            if x[0] == '\t':
                if parts[-1]: parts.append([])
            else: parts[-1].append(x)
        g = gap or GAP.get(i)
        if i == 204: body = [[x[0], '' if x[1] in BLUES + ('00B050',) else x[1]] + x[2:] for x in body]; parts = [body]   # a stray blue "; t" in the middle of his sentence
        if i == 204: h = inline(body); assert h.count('helpful resources;') == 1, h; return '<p class="res-desc">%s</p>' % h.replace('helpful resources;', 'helpful <strong>resources</strong>;')   # bold in Word
        return '<p class="res-desc"%s>%s</p>' % (' data-gap="%d"' % g if g else '', tabs([inline(x) for x in parts if x], i))
    def tabs(h, i):   # a tab of Word: a wide space that disappears at the end of a line; a short link at the end stays with the word before it
        T = '<span class="mm-tab"> </span>'
        if i in (4, 415): w, last = h[0].rsplit(' ', 1); return '%s <span class="mm-keep">%s</span>' % (w, T.join([last] + h[1:]))
        return T.join(h)
    def rng(t): x, y = map(int, t.split('-')); return range(x, y + 1)
    fl[20].select_one('.pim')['style'] = 'aspect-ratio:0.21739'   # 530 x 2438, its frame whole
    FL = lambda k: '<div class="mm-float%s"><div class="mm-imgs">%s</div></div>' % (' mm-tall' if k == 20 else '', fl.pop(k))
    def special(c, t):
        r = rng(t)
        if c == 'o': return '<ol>%s</ol>' % ''.join('<li>%s</li>' % inline(pieces(i)) for i in r)
        if c == 'n': return '<ol>%s</ol>' % ''.join('<li>%s</li>' % re.sub(r'^\d\.\s*', '', inline(pieces(i))) for i in r)   # Word: the numbers are typed
        if c == 'U': return '<div class="mm-sidepair"><div class="mm-sp-l"><ul>%s</ul></div><div class="mm-imgs mm-sp-r">%s%s</div></div>' % (''.join('<li>%s</li>' % inline(pieces(i)) for i in r), fl.pop(7), fl.pop(6)) + '<figure class="mm-stop" hidden></figure>'   # the next title is placed from the box, not from the words in it
        if c == 'H':   # Studio Ludo's three folders: the word "here" in one column, 24 after the longest title
            o = ''
            for i in (205, 207, 209):
                b = pieces(i); k = next(j for j, x in enumerate(b) if x[3]); assert b[k][0].strip() == 'here'
                o += '<div class="res-item mm-two"%s><span class="res-title">%s</span> <span class="mm-ink">%s</span></div>' % ('' if i == 205 else ' data-gap="40"', _esc(re.sub(r'\s+', ' ', ''.join(x[0] for x in b[:k])).strip()), A(b[k][3], 'here')) + desc(i + 1, 22)
            return '<div class="mm-twos" data-gap="40">%s</div>' % o
        if c == 'T':   # Timberplay: two links, each with its words in one column
            o = ''
            for i in r:
                b = pieces(i); k = next(j for j, x in enumerate(b) if x[0].startswith('\t') or x[0] == '\t'); o += '<p class="res-desc mm-two"%s><span>%s</span> <span>%s</span></p>' % (' data-gap="22"' if i > r[0] else '', inline(b[:k]), inline(b[k:]))
            return '<div class="mm-twos" data-gap="22">%s</div>' % o
        if c == 'P': return '<div class="mm-five" data-gap="40">%s</div>' % ''.join('<p class="res-desc"><span>%s</span><br/>%s</p>' % (inline(pieces(i)), inline(pieces(i + 1))) for i in range(r[0], r[-1], 2))
    secs = []
    for ln in PAGE.split('\n'):
        if ln[0] == 'G':
            t = re.sub(r'\s+', ' ', ''.join(x[0] for x in pieces(int(ln[1:])))).strip(); secs.append(['<h2 class="mm-hc-00B050" id="%s">%s</h2>' % (re.sub(r'[^a-z0-9]+', '-', t.lower()).strip('-'), _esc(t))]); continue
        if ln.startswith('ROW'):
            n = int(ln[3:]); h = '<div class="mm-row"%s data-level="%d"><div class="mm-imgs">%s</div></div>' % ('' if n == 10 else ' data-above="35"', n, ''.join(str(fl.pop(k)) for k in ROWS[n]))
            if n in (1, 7, 8, 9): e = secs[-1].pop(); assert '<h3 class' in e; h = '<div class="mm-last">%s%s</div>' % (e.replace('<h3 class', '<h3 data-gap="50" class', 1), h)   # the section's last entry and its row in one box
            secs[-1].append(h); continue
        o = ''
        for w in ln.split()[1:]:
            m = re.fullmatch(r'([A-Za-z]{1,2})([\d-]+)', w); c, v = m[1], m[2]
            if c == 'r': o += red(int(v))
            elif c[0] == 't': o += title(int(v), c[1:])
            elif c == 'd': o += desc(int(v))
            elif c == 'l': o += re.sub(r'(Part \d)\s+', '\\1\u2003', desc(int(v), 30))
            elif c == 'F': o += FL(int(v))
            else: o += special(c, v)
        if ln.startswith(('E t441', 'E t444')): secs[-1].append('<div class="mm-books"></div>')   # the covers reach below their words: the space between these entries is the page's (CSS), not the script's
        secs[-1].append('<div class="res-entry">%s</div>' % o)
    assert not fl, list(fl)
    miss = [FIX[n] for n in range(len(FIX)) if n not in hit]; assert not miss, miss
    assert set(LINKS) == used, set(LINKS) ^ used
    left = [i for i in range(1, len(P)) if P[i].text.strip() and i not in seen]; assert not left, left
    main.clear(); main.append(BeautifulSoup(''.join('<section class="section">%s</section>' % ''.join(x) for x in secs), 'html.parser'))
    t = open(os.path.join(os.path.dirname(_D), 'tools', 'education', 'title.js'), encoding='utf-8').read(); z = BeautifulSoup('<script id="mm-title-fit"></script>', 'html.parser').script; z.string = t.replace("h.style.removeProperty('font-size');var f", "h.style.removeProperty('font-size');if(innerWidth<1024)return;var f"); assert 'innerWidth<1024' in z.string; main.append(z)   # narrower than 1024 the long first line would be smaller than the text: the template's own size, on more lines
   
    for js in ("document.addEventListener('DOMContentLoaded',function(){var h=document.querySelector('main .res-entry > .res-desc');if(h)h.setAttribute('data-gap','22');});",   # under the first title 22, as 4.1.1
               "(function(){var g=document.querySelectorAll('main [data-pdf-group=A],main [data-pdf-group=C]');[].forEach.call(g,function(e){e._g=e.getAttribute('data-pdf-group')});function f(){[].forEach.call(g,function(e){if(innerWidth<768)e.removeAttribute('data-pdf-group');else e.setAttribute('data-pdf-group',e._g)})}f();addEventListener('resize',f)})();"):   # where these titles take two lines, each label stands after its own title
        z = BeautifulSoup('<script></script>', 'html.parser').script; z.string = js; main.append(z)
    # the title stays on its two lines, as on 4.2
    hr = [l['href'] for l in main.find_all('a', href=True)]; n = len([1 for i in range(1, len(P)) for h in P[i]._p.iter(qn('w:hyperlink'))])
    report.append(('settings', 'text area rebuilt from Word: %d entries, %d links (%d pieces of link in Word), %d images' % (len(main.select('.res-entry')), len(hr), n, len(main.find_all('img'))), ''))


CSS = ('html body main .res-title .mm-ink{color:#000 !important}html body main h3.res-src .mm-blue{color:#0432FF !important}html body main .res-entry:has(> .mm-float){display:flow-root}html body main p.res-desc .mm-blue{display:inline !important}html body .hero h1{max-width:none}'
       'html body main .mm-books + .res-entry > .res-item:first-child{margin-top:28px !important}html body main .mm-sidepair + .mm-stop + .res-item{margin-top:18px !important}'
       '@media (min-width:1100px){html body main .res-entry + .mm-row[data-level="10"]{margin-top:40px !important}}@media (max-width:1099px){html body main .res-entry + .mm-row[data-level="10"]{margin-top:29px !important}}'
       '@media (min-width:641px){html body main .mm-tall .pim{height:900px !important;width:auto !important;max-height:none !important}'
       'html body main .mm-sidepair{display:grid;grid-template-columns:auto 1fr;column-gap:24px;align-items:center}html body main .mm-sp-r{justify-content:center}'
       'html body main .mm-twos{display:grid;grid-template-columns:max-content 1fr;column-gap:24px}html body main .mm-twos > *{grid-column:1/-1}html body main .mm-twos > .mm-two{display:grid !important;grid-template-columns:subgrid}'
       'html body main .mm-five{display:grid;grid-template-columns:repeat(5,auto);justify-content:space-between}html body main .mm-five p{text-align:left !important;margin-top:0 !important}}'
       '@media (min-width:1000px){html body main .mm-five{grid-template-columns:repeat(5,1fr)}}'
       'html body main .mm-sp-r{display:flex !important;flex-wrap:wrap;gap:24px 38.4px;margin:0}html body main .mm-sp-r figure{margin:0 !important;flex:none !important}html body main .mm-sp-r .pim{height:150px !important;width:auto !important}'
       '@media (max-width:640px){html body main .mm-sidepair .mm-sp-r{justify-content:center;margin-top:29px}html body main .mm-sidepair + .mm-stop + .res-item{margin-top:29px !important}html body main .mm-two > span + span{margin-left:24px}html body main p.mm-two > span{display:block}html body main p.mm-two > span + span{margin-left:0}html body main .mm-five p + p{margin-top:8px !important}html body main .mm-tall .pim{height:900px !important;width:auto !important;max-height:none !important}}')
CSS += ('html body main .mm-row:not(.x) + .res-entry > h3.material-name{margin-top:29px !important}@media (min-width:641px){html body main .mm-float .pim:has(img[src*="041-480"]){position:relative;top:4px}}'   # 40 under a row; the cover level with its first line
        '@media (max-width:640px){html body main .mm-row:not(.x){margin-top:29px !important}}')   # phones: 40 above a row, as below it
CSS += 'html body main .mm-tab{word-spacing:19.5px}html body main p.res-desc:has(.mm-keep .mm-tab){text-align:left !important}@media (min-width:641px) and (max-width:1023px){html body main p.res-desc:has(a[href*="architekturfuerkinder"],a[href="https://playgroundideas.org/"]){text-align:left !important}}@media (min-width:641px) and (max-width:767px){html body main .mm-five{grid-template-columns:repeat(3,1fr);column-gap:24px;row-gap:8px}}@media (max-width:640px){html body main .mm-dots + .res-entry > h3.material-name{margin-top:15px !important}}'   # the agent's first report, 2 Jan 2027
