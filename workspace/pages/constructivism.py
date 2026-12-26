# 7.2 Constructivism - page settings (25 Dec 2026), Essay template (owner 25 Dec 10:11 "yes")
# Word: Drive 1iVWCgxiwuONoFDsMHnejh4AxNmBXH3l8 (a925ff18..., his update of 25 Dec 12:03, eight portraits added); PDF 1qg_NMfFgMk7q_A0Cvdm-6hrxEaRO0yEd (553cae32...)
import os, re
TITLE_LINES = ('Constructivism',)   # owner 25 Dec 15:20
MASK_WHITE = ['image5.jpeg']   # the oval portrait of Vygotsky stands on white: the white takes the page colour (his rule)
LABEL_COL = '10em'   # one column for names and labels, as in Word: the longest is Ernst von Glasersfeld
TEXT_EDITS = [
 ('by Jacqueline Grennon & Martin Brooks.', 'by Jacqueline Grennon Brooks & Martin G. Brooks.'),   # owner 25 Dec 13:25 "Change the second reference tho"
 ('By Dr. Avi Abner and Prof. Dr. Assen Zlatarov, Burgas State University, Republic', 'By Dr. Avi Abner, Burgas State University \u201cProf. Dr. Assen Zlatarov\u201d, Republic'),   # the article's own first page: one author; Prof. Dr. Assen Zlatarov is the university's name
]


def POST_MAIN(main, s, report):
    from bs4 import BeautifulSoup, NavigableString
    B = lambda h: BeautifulSoup(h, 'html.parser').find()
    T = lambda e: re.sub(r'\s+', ' ', e.get_text().replace('\u2409', ' ')).strip()
    def one(sel, start):
        x = [p for p in main.select(sel) if T(p).startswith(start)]; assert len(x) == 1, (start, len(x)); return x[0]
    # name lines: the blue name and its dates, in Word's two columns
    n = 0
    for p in main.find_all('p'):
        m = re.fullmatch(r"([A-Z][A-Za-z' ]+?) ?(\(\d{4}[\u2013-]\d{4}\))", T(p))
        if m and p.find('span'):
            p.clear(); p['class'] = ['mm-wordline', 'mm-rt']; p.append(B('<span class="mm-lab"><span class="mm-hc-0432FF">%s</span> </span>' % m.group(1))); p.append(m.group(2)); n += 1
    assert n == 8, n
    for x in main.select('span.mm-wcol'):
        if '#4472C4' in x.get('style', ''): x.unwrap()   # the colour of a link in Word
    h = one('h2', 'Inquiry-Based and Student-Cantered'); h.string = 'Inquiry-Based and Student-Centred Learning'; h.find_parent('section')['id'] = 'inquiry-based-and-student-centred-learning'
    q = one('blockquote', '\u201cI\'ve always been'); a = q.find('a')   # Source upright, as in Word
    a.wrap(s.new_tag('span', attrs={'class': 'mm-wordrun', 'style': 'font-style:normal !important'})); [e.unwrap() for e in a.find_all('em')]
    for w in q.select('span.mm-wordrun'):   # the full stop inside the quotation is italic in Word, the one after Source is not
        if T(w) == '.': w.unwrap()
    t = a.parent.next_sibling; assert t.strip() == '.', repr(t); a.parent.append('.'); t.extract()
    for o, w, i_ in (('Key Principles of Constructivism', 'Key Principles', 'key-principles'), ('Early Psychological Foundations', 'Psychological Foundations - Early 20th Century', 'psychological-foundations-early-20th-century')):   # owner 25 Dec 15:22
        h = one('h2', o); h.string = w; h.find_parent('section')['id'] = i_
    # an entry's description stands under its title, like the others
    u, v = one('p', '\u2018Why Minimal Guidance'), one('p', 'This article critiques'); u.append(s.new_tag('br'))
    for c in list(v.contents): u.append(c.extract())
    v.decompose()
    # owner 26 Dec 06:54: "this is quite a large block of text. break it into two paragraphs after  Increasing attention was directed toward ... participation in the educational process"
    q = one('p', '\u2018The historical development'); t_ = [n for n in q.find_all(string=True) if 'educational process.' in n]; assert len(t_) == 1 and t_[0].count('educational process.') == 1
    a_, b_ = str(t_[0]).split('educational process.'); assert b_.strip().startswith('Particular importance'); q2 = s.new_tag('p', attrs=dict(q.attrs)); q2.append(b_.lstrip())
    for n in list(t_[0].next_siblings): q2.append(n.extract())
    t_[0].replace_with(a_ + 'educational process.'); q.insert_after(q2)
    u, v = one('p', 'Particular importance'), one('p', 'By Dr. Avi Abner'); u.append(s.new_tag('br'))
    for c in list(v.contents): u.append(c.extract())
    v.decompose()
    p = one('p', 'Ernst von Glasersfeld \u2018Radical'); p.find('br').decompose()


CSS = ''
