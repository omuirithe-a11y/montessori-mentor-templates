# 2.3.0 The Three-Hour Cycle - page settings (25 Dec 2026), Essay template (claude/essential-elements-plan.md)
# Word: Drive 1d3D2nhKlBR-ywn25ehATa4ElzEsHdwJl (dffe7c2a...); PDF 1zVvngA8lfETu0DM_EVKlN1LT8Um85kcs (b9e1b316...)
import os
GREYS_TO_INK = True
# typos corrected (owner 27 Oct: correct all typos; listed for him)
TEXT_EDITS = [
 ('If they weren\u2019t interrupted during this period a consistent pattern of activity become apparent', 'If they aren\u2019t interrupted during this period, a consistent pattern of activity becomes apparent'),
 ('the children. are restless', 'the children are restless'),
 ('parents /caregiver', 'parents/caregivers'),
 ('undemanding tasks, serve', 'undemanding tasks serve'),
 ('likely to seem someone', 'likely to see someone'),
 ('4 \u00bd year-old\u2019s', '4\u00bd-year-old\u2019s'),
 ('Practice tying shoes', 'Practise tying shoes'),
 ('completely carried out\u201d.', 'completely carried out.\u201d'),
 ('"false fatigue"', '\u2018false fatigue\u2019'),
 ('Pg. 99.', 'p. 99.'),
]


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    import copy, re
    B = lambda h: BeautifulSoup(h, 'html.parser').find()
    T = lambda e: e.get_text().replace('\u2409', '').strip()
    def one(sel, start):
        x = [e for e in main.select(sel) if T(e).startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    IM = main.find_all('img'); assert len(IM) == 79, len(IM)   # the page's images in order
    # Word's near-black greys take the template's text colour (his rule of 21 Oct), so a paragraph is one colour
    for x in list(main.select('span.mm-wcol')):
        c = x.get('style', '').upper()
        if any(k in c for k in ('392E2A', '141413', '222222', '000000')): x.unwrap()
    main.smooth()
    # typo: a capital inside the sentence ("suggests that The extended")
    p = one('p', 'Sharon Caldwell suggests'); e = p.find('em'); x = e.find(string=True); assert str(x).startswith('The extended'), x; x.replace_with('the' + str(x)[3:])
    # a stray note number 3 after the Grazzini quotation: the page has no notes
    q = one('blockquote', '\u201cIt is a work of and for development'); qp = q.find('p'); assert re.search(r'\u201d\s*3$', T(qp)), T(qp)[-20:]
    x = [n for n in qp.find_all(string=True) if n.strip()][-1]
    if x.strip() == '3': x.extract()
    else: x.replace_with(re.sub(r'\s*3\s*$', '', str(x)))
    for n in reversed([n for n in qp.find_all(string=True)]):
        if n.strip(): n.replace_with(n.rstrip()); break
        n.extract()
    assert T(qp).endswith('rhythm.\u201d'), T(qp)[-20:]
    # Word's lines stand at the foot of the part above, where the spacing rule reaches them
    n = 0
    for g in main.find_all('p', class_='mm-gl', recursive=False):
        v = g.find_previous_sibling('section'); v.append(g.extract()); n += 1
    assert n == 5, n
    # owner 25 Dec 17:28 "add a divider below the table of contents"
    main.find('section').insert(0, B('<p class="mm-gl"></p>'))
    # the images Word shows more than once stand in each place Word shows them (the builder keeps the first only)
    def fig(no): return IM[no - 1].find_parent('figure')
    first = main.find('div', class_='mm-float')
    for sec, start in (('first-period', '\u201cIn the first period of the morning'), ('second-period', '\u201cAt 10 o'), ('third-period', '\u201cAfter a few minutes'), ('fourth-period', '\u2018When this work ceases')):
        S_ = main.find('section', id=lambda i: i and i.startswith(sec)); q = [b for b in S_.find_all('blockquote') if T(b).startswith(start)]; assert len(q) == 1, (sec, len(q))
        q[0].insert_before(copy.copy(first)); q[0]['class'] = list(dict.fromkeys(q[0].get('class', []) + ['beside-photo']))
    fig(29).insert_after(copy.copy(fig(20)))          # Second Period, row 1: the goldfish second (owner 25 Dec 17:33 "swop 2 and 3"; third in Word)
    # owner 25 Dec 17:34 "add this phoyo - place at #2": his image IMG_0346.jpg second in the First Period's first row; 17:38 "delete 35 and replace with the attached": P1060859.JPG in place of the fifth image (035, the boy on the cushions) of the Second Period's first row. Faces blurred, method v22
    import base64
    from PIL import Image
    def added(nm, like):
        f = '/home/claude/tc/add/' + nm; W, H = Image.open(f).size; n = copy.copy(like); x = n.find('img')
        x['src'] = 'data:image/jpeg;base64,' + base64.b64encode(open(f, 'rb').read()).decode(); x['data-name'] = nm; r_ = W / H
        n.find('div', class_='pim')['style'] = 'aspect-ratio:' + ('%.5g' % r_ if r_ < 1 else '%.5f' % r_); return n
    fig(8).insert_after(added('image201.jpg', fig(10)))
    fig(32).replace_with(added('image202.jpg', fig(31)))
    report.append(('settings', 'image added by him as the second in its row', 'IMG_0346.jpg'))
    report.append(('settings', 'image replaced by him', 'image33.jpg -> P1060859.JPG'))
    boy = fig(39); fig(52).insert_after(boy.extract())   # the boy with the map belongs to the Third Period (PDF page 5)
    r = fig(40); r.insert_before(copy.copy(fig(14)))  # Second Period, row 3: 14, 40, 20, 16, 22 as in the PDF
    for k in (22, 16, 20): r.insert_after(copy.copy(fig(k)))
    fig(79).insert_after(copy.copy(fig(66)))          # Fourth Period, last
    # the table: Word's two headings over two columns each, "Balance bank statements" over two rows; the line about it stands above it (PDF page 8)
    w = main.find('div', class_='mm-table-wrap'); tb = w.find('table'); tb['class'] = tb.get('class', []) + ['mm-thc']
    for th, c in zip(tb.find_all('th'), ('mm-hc-EE0000', 'mm-hc-0432FF')):
        th['colspan'] = '2'; f = th.find(string=True); k = s.new_tag('span', attrs={'class': c}); f.replace_with(k); k.string = str(f)
    rows = tb.select('tbody tr'); i = next(i for i, r_ in enumerate(rows) if T(r_).startswith('Do 100-piece')); td = rows[i].find_all('td'); e = rows[i + 1].find_all('td')
    assert T(e[2]) == '' and T(e[3]) == ''
    for br in tb.find_all('br'): br.insert_before(' ')
    td[2]['rowspan'] = td[3]['rowspan'] = '2'; e[2].decompose(); e[3].decompose()
    tb.insert(0, B('<colgroup><col style="width:34%"/><col style="width:15.3%"/><col style="width:35.5%"/><col style="width:15.2%"/></colgroup>'))   # Word's column widths
    l = one('p', 'There are broad similarities'); g = w.find_next_sibling('p', class_='mm-gl'); w.insert_before(g.extract()); w.insert_before(l.extract())
    j = open('/home/claude/mm/pages/the-three-hour-cycle-spacing.js', encoding='utf-8').read()
    main.append(B('<script id="mm-one-spacing"></script>')); main.find('script', id='mm-one-spacing').string = j


# hero (decided 18 Oct 2026, essential-elements-heroes/index.html): the whole diagram fitted in the frame (contain) on a paper-coloured band #E9E0CE, the title white ("user chose A")
CSS = ('html body main .mm-row{clear:both}html body .hero{background-size:contain !important;background-repeat:no-repeat !important;background-color:#E9E0CE !important}'
       '/* 12 Nov: the gap between lines of quotations 20 */html:not(#mm-q):not(#mm-r) body main blockquote,html:not(#mm-q):not(#mm-r) body main blockquote p,html:not(#mm-q):not(#mm-r) body main blockquote cite,html:not(#mm-q):not(#mm-r) body main blockquote span.mm-attr{line-height:32px !important}'
       '/* 12 Nov: no line under a Table of contents entry */html:not(#mm-q) body .toc a,html:not(#mm-q) body .toc a:hover{border-bottom:0 !important}'
       '/* the table as in Word (PDF page 8): its lines on every side, in the site\'s beige; the words centred; Word\'s column widths */html body main table.mm-table.mm-thc{border:1px solid #D9C9AB !important}html body main table.mm-table.mm-thc th,html body main table.mm-table.mm-thc td{border:1px solid #D9C9AB !important;text-align:center !important;vertical-align:middle !important;font-weight:400 !important;padding:16px 7.2px !important}'
       'html body main table.mm-table.mm-thc td:nth-child(2),html body main table.mm-table.mm-thc td:nth-child(4){white-space:nowrap}'
       '/* up to 830 the diagram, four times as wide as it is high, stands across the column above its quotation, as on phones; beside it no text would fit */@media (max-width:830px){html body main .mm-float{float:none !important;margin-left:0 !important;margin-right:0 !important;width:100% !important;max-width:100% !important}html body main .mm-float .mm-imgs,html body main .mm-float .ph,html body main .mm-float .pim{width:100% !important;max-width:100% !important;height:auto !important}}'
       '/* phones: all four columns fit the screen */@media (max-width:640px){html body main table.mm-table.mm-thc td:nth-child(2),html body main table.mm-table.mm-thc td:nth-child(4){white-space:normal}}')
