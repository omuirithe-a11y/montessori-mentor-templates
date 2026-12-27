# 7.4 John Locke - page settings (27 Dec 2026), Education template
# Word: Drive 1eNsGLk6CXjiULPgzfPjyn9_P9STtO-uq (ba7dfe19...); PDF 1JnFC591fbIxh7k7UPy4XoOiVMZwghWUc (5ff8f0de...)
import re
TITLE_LINES = ('John Locke -', 'A Foundation for Modern Pedagogy')   # his pattern, 25 Dec 21:50: line 1 full name, line 2 sub-title
CAPTIONS_FROM_WORD = True
MASK_WHITE = ['image7.jpg', 'image9.jpg']   # the two oval portraits stand on white: the white takes the page colour (his rule, 13, 19 Oct)

# (old, new, how many times): typos corrected (owner 27 Oct: correct all typos)
FIX = [
 ('John Locke (1632 - 1704), was a', 'John Locke (1632 - 1704) was a', 1),
 ('1689,it was', '1689, it was', 1), ('vision of chaotic natural state', 'vision of a chaotic natural state', 1),
 ('The Rule of law', 'The rule of law', 1),
 ('its trust -failing to protect natural rights or governing arbitrarily- the', 'its trust - failing to protect natural rights or governing arbitrarily - the', 1),
 ('the upbringing of the Shaftesbury\'s grandson', 'the upbringing of Shaftesbury\'s grandson', 1),
 ('P.10.', 'Sec. 1.', 1), ('any ideas:\u2014How', 'any ideas: - How', 1),
 ('approach to education -encompassing the mind, body, and character- was', 'approach to education - encompassing the mind, body, and character - was', 1),
 ('[ Locke in this', '[Locke in this', 1), ('Juvenal -1st\u20132nd century CE- who', 'Juvenal - 1st-2nd century CE - who', 1),
 ('and education should align', 'and that education should align', 1), ('Reggio-Emelia', 'Reggio Emilia', 1),
 ('nave at All Saints Church', 'nave at All Saints\u2019 Church', 1), ('EBESCO', 'EBSCO', 1),
 ('Education,\u2019 Sec. 1.', 'Education\u2019, Sec. 1.', 1), ('Education\u2019 Sec. 94', 'Education\u2019, Sec. 94', 1),
 ('churchyard of All Saints\' Church', 'churchyard of All Saints\u2019 Church', 1),
 ('engraving by P Tanj', 'engraving by P. Tanj', 1), ('after Sir G Kneller', 'after Sir G. Kneller', 1),
 ('"I think I may say', '\u201cI think I may say', 1), ('by their education."', 'by their education.\u201d', 1),
 ('"Let us then suppose', '\u201cLet us then suppose', 1), ('it ultimately derives itself."', 'it ultimately derives itself.\u201d', 1),
 # four facts, owner 27 Dec 2026 20:06 "yes"
 ('when Locke was aged 54', 'when Locke was aged 57', 1), ('Locke followed him into exile.', 'Locke followed him into exile in 1683.', 1),
 ('in 1684 he was asked to provide advice on the upbringing of Shaftesbury\'s grandson, which', 'in 1684 his friends Edward and Mary Clarke asked him to provide advice on the upbringing of their son, which', 1),
 ('Sec. 121.', 'Sec. 120.', 1),
 # a quotation miscopied in Word, put right from the book itself (Some Thoughts, sections 74 and 81)
 ('that what you, and useful and necessary for you do is reasonable in them, and that it', 'that what you do is reasonable in you, and useful and necessary for them; and that it', 1),
]


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup
    F = lambda h: list(BeautifulSoup(h, 'html.parser').contents)
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ')).strip()
    def one(sel, start, root=main):
        x = [p for p in root.select(sel) if T(p).startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    def fill(e, h):
        e.clear()
        for c in F(h): e.append(c)
    esc = lambda t: t.replace('&', '&amp;')
    UP = lambda t: '<span class="mm-wordrun" style="font-style:normal !important">%s</span>' % t
    # the three orange headings of Word are red (owner 27 Dec 2026 20:47 "the following headings should be in red"), each with its own section like every red heading
    for t_, id_ in (('Early Life and Influences', 'early-life-and-influences'), ('Early Career and Intellectual Development', 'early-career-and-intellectual-development'), ('Political Exile and Major Works', 'political-exile-and-major-works')):
        e = one('p', t_); assert T(e) == t_; sc = e.find_parent('section'); rest = list(e.next_siblings)
        n_ = s.new_tag('section'); n_['class'] = ['section']; n_['id'] = id_
        h = s.new_tag('h2'); h['class'] = ['mm-hc-EE0000']; h.string = t_; n_.append(h)
        for x in rest: n_.append(x.extract())
        e.decompose(); sc.insert_after(n_)
    # captions of the first row, each under its image
    c = one('p.centred', 'The cottage in Wrington'); row = c.find_previous_sibling(); figs = row.select('figure'); assert len(figs) == 3
    for f, t in zip(figs, ('The cottage in Wrington where Locke was born.', 'Christ Church College, Oxford', 'Anthony Ashley Cooper, 1st Earl of Shaftesbury')):
        assert t in T(c), t
        f.append(F('<figcaption><em>%s</em></figcaption>' % t)[0])
    c.decompose()
    # title marks
    p = one('p', '\u2018Two Treatises'); sp = p.find('span'); p.contents[0].extract(); fill(sp, '<em>\u2018Two Treatises of Government\u2019</em>')
    p = one('p', "Locke's association"); e = [x for x in p.find_all('em') if 'Two Treatises' in x.get_text()][0]; e.string = '\u2018Two Treatises of Government\u2019'
    n = e.next_sibling; assert n.startswith('\u201d'), n[:5]; n.replace_with(n[1:])
    # quotations whose source stands on the same line in Word: the source upright, as Word prints it
    for b in main.select('blockquote'):
        if b.find('cite'): continue
        p = b.find('p'); t = T(p)
        m = re.match(r'^(.*?[\u201d"]\.?)\s*-\s*(Sec\. \d+\.|Isaiah Berlin\.)$', t)
        if m: fill(p, m.group(1).replace('\u201d', '\u201c', 1) .replace('\u201c', '\u201c', 1) + ' ' + UP('- ' + m.group(2)) if m.group(1)[0] == '\u201d' else m.group(1) + ' ' + UP('- ' + m.group(2)))
        elif t.startswith('\u201dThere is'): fill(p, '\u201c' + t[1:])
    assert not [b for b in main.select('blockquote') if T(b).startswith('\u201d')]
    # the quotation on discipline opens with a straight mark and closes with a curly one
    p = one('blockquote', '"It be past doubt').find('p'); p.contents[0].replace_with('\u201c' + p.contents[0].lstrip('"'))
    # the epitaph is one quotation: its first line in two halves, then the text
    a = one('blockquote', '\u2018Siste'); b = one('blockquote', 'If you ask what sort')
    fill(a.find('p'), '\u2018Siste Viator, Hic juxta situs est JOHANNES LOCKE' + '\u2003\u2003' + 'Stay, traveller: near this place lies JOHN LOCKE.<br/>' + b.find('p').decode_contents())
    b.decompose()
    # sources of quotations upright, the opening mark too
    for c in main.select('blockquote cite'):
        e = c.find('em')
        if e and e.get_text() == '- \u2018': e.unwrap()
    p = one('p', '[ Locke in this'); x = p.contents[-1]; assert x.strip() == '. ]', repr(x); x.replace_with('.]')
    # Resources
    p = one('p', '\u2018Some Thoughts Concerning Education.\u2019 incl'); u = p.find('a')['href']
    fill(p, '<a href="%s" rel="noopener" target="_blank"><span class="mm-hc-0432FF">\u2018Some Thoughts Concerning Education\u2019</span></a>, including a brief but useful introduction, at Standard Ebooks.' % esc(u))
    p = one('#resources p', 'John Locke, by Richard'); p.append('.')
    p = one('#resources p', 'Locke: A Biography'); p.attrs.pop('style', None); p.append('.')
    p = one('#resources p', 'Discovering Childhood'); q = one('#resources p', '\u2018Some Thoughts Concerning Education became')
    p.append(s.new_tag('br'))
    for x in list(q.contents): p.append(x.extract())
    q.decompose()
    for x in one('#resources p', 'David Elkind').select('.mm-t'): x.replace_with(' ')
    p = one('#resources p', 'David Elkind'); p.append('.')
    p = one('#quotations-by-locke p', 'From:'); fill(p, 'From: <em class="mm-hc-0432FF">\u2018Some Thoughts Concerning Education\u2019</em>. (1693)')
    # Photo Credits: links that Word cut in two made whole; missing marks
    def join(p):
        L = p.find_all('a')
        for x, y in zip(L, L[1:]):
            if x['href'] == y['href'] and x.next_sibling is y:
                for z in list(y.contents): x.append(z.extract())
                y.decompose()
    cr = main.select_one('#photo-credits')
    for p in cr.select('p'): join(p)
    p = one('p', 'John Locke, by John Greenhill', cr); fill(p.find('a'), '<em>John Locke</em>, by John Greenhill'); p.find('a').next_sibling.replace_with(' c. 1672-73.')
    p = one('p', 'John Locke In Old Age', cr); p.find('a').next_sibling.replace_with(', The Hermitage, St. Petersburg.')
    p = one('p', 'Bust of John Locke', cr); x = p.contents[0]; x.replace_with(x.replace('British Art ', 'British Art. '))
    for t in ('Locke\'s Tomb', 'John Locke Memorial'): one('p', t, cr).append('.')
    p = one('p', 'John Locke by Herman', cr); a = p.find('a'); a.string = 'National Portrait Gallery'; a.next_sibling.replace_with(', London, United Kingdom.')
    a = one('p', "Locke's patron", cr).find('a'); assert 'mp04048' in a['href']; a['href'] = 'https://www.npg.org.uk/collections/search/portrait/mw05714/Anthony-Ashley-Cooper-1st-Earl-of-Shaftesbury'   # Word's address: page not found; the same portrait (NPG 3893) at its present address
    main.smooth()
    for x in list(main.find_all(string=True)):
        if '\u00a0' in x: x.replace_with(x.replace('\u00a0', ' '))
    for o, w, k in FIX:
        n = 0
        for t in list(main.find_all(string=True)):
            if o in t: n += t.count(o); t.replace_with(t.replace(o, w))
        assert n == k, (o, n)


_Q = 'html:not(#mm-q):not(#mm-r):not(#mm-s):not(#mm-t):not(#mm-u) body main #early-life-and-influences .mm-row'
CSS = ('/* owner 27 Dec 2026 20:49 "double the gaps between the first row of images": 76.8, was 38.4; on tablets 32, was 16, where the row has room for it */'
       '@media (min-width:831px){%s,%s .mm-imgs{column-gap:76.8px !important}}@media (min-width:720px) and (max-width:830px){%s,%s .mm-imgs{column-gap:32px !important}}' % (_Q, _Q, _Q, _Q))
