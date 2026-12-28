"""four_rules.py (28 Dec 2026, owner 12:17 "add those four to all three"): run by build_page.py on every page, all three templates, after the page's own settings.
1. 50 between the entries of a Resources section without dividers: in the templates' own spacing scripts (fifty).
2. Dividers above the red names: REMOVED as a rule (his words, 28 Dec 2026 21:54: "remove the rule about adding dividers above red headings ... it's simpler if I ask for the dividers"). A new page gets
   no divider except those in his Word file and those he asks for. The pages already built with the rule keep theirs: KEEP_DIVIDERS = True in their settings (Fröbel, Séguin, Dewey, Steiner).
3. Brackets round the date of a book: "Title. 1967" -> "Title. (1967)" (his words 11:39).
4. A quotation or line centred in the Word file is centred on the page (his words 10:41).
A page's settings can leave one out: FOUR_RULES_OFF = ['dividers', 'brackets', 'centre']. What a page already has is never added twice."""
import re, copy
from bs4 import BeautifulSoup
T = lambda e: ' '.join(e.get_text().split())
norm = lambda t: re.sub(r'\W+', '', t).lower()
def cls(e): return e.get('class') or []
def groups(main):
    """the Resources sections of an essay page: from a green heading that begins with Resources to the next green heading"""
    out, cur = [], None
    for x in main.find_all('section'):
        h = x.find('h2')
        if h is not None and 'mm-hc-00B050' in cls(h): cur = [x] if re.match(r'\s*resources\b', h.get_text(), re.I) else None; out += [cur] if cur else []
        elif cur is not None: cur.append(x)
    return out
def apply(main, s, report, docx, kind, S):
    off = S.get('FOUR_RULES_OFF', []); gl = lambda: BeautifulSoup('<p class="mm-gl"> </p>', 'html.parser').p
    G = groups(main) if kind != 'resources' else [[x] for x in (main.find_all('section') or [main])]
    if S.get('KEEP_DIVIDERS') and 'dividers' not in off:   # 28 Dec 21:54: no longer a rule; only the pages already built with it
        k = 0
        if kind == 'resources':
            for h in main.select('.res-entry > h3.material-name:first-child'):
                en = h.parent; pv = en.find_previous_sibling()
                if pv is not None and 'res-entry' in cls(pv) and not re.fullmatch(r'\d{4}', T(h)): en.insert_before(BeautifulSoup('<div class="beige-rule mm-org-rule"></div>', 'html.parser').div); k += 1   # the Resources template's own beige line
        else:
            for g in G:
                for x in g[1:]:
                    h = x.find('h2')
                    if h is None or 'mm-hc-EE0000' not in cls(h) or 'mm-noline' not in cls(h): continue
                    if T(h) in S.get('NO_DIVIDER_ABOVE', []): continue   # taken away by him on this page
                    pv = x.find_previous_sibling('section'); kids = [c for c in pv.find_all(recursive=False) if T(c) or c.find('img') or 'mm-gl' in cls(c)]
                    if not kids or 'mm-gl' in cls(kids[-1]) or kids[-1].name == 'h2': continue   # already there, or straight under a heading's line
                    pv.append(gl()); k += 1
        if k: report.append(('rules', 'dividers between the entries of Resources sections (28 Dec)', str(k)))
    if 'brackets' not in off:
        k = 0
        for x in [x for g in G for x in g]:
            for p in x.find_all(['p', 'li', 'div']):
                if p.find(['p', 'li', 'div']) or p.find_parent(['blockquote', 'figure']) or not p.find(['em', 'i', 'a']) and 'mm-rt' not in cls(p): continue
                for n in p.find_all(string=re.compile(r'(?:^|\. ?)\s*(?:1[5-9]|20)\d\d\b')):
                    pre = ''.join(str(z) for z in p.find_all(string=True)[:[id(z) for z in p.find_all(string=True)].index(id(n))])
                    def f(m):
                        before = (pre + n[:m.start(2)]).rstrip()
                        return m[1] + '(' + m[2] + ')' if before.endswith(('.', '?', '!')) else m[0]
                    y, c = re.subn(r'(^\s*|\. )((?:1[5-9]|20)\d\d)(?=\s*$|[,;.]|\s+(?:PDF|here)\b)', f, str(n))
                    if y != str(n): n.replace_with(y); k += 1
        if k: report.append(('rules', 'brackets round the dates of books (28 Dec)', str(k)))
    if 'centre' not in off:
        import docx as D
        C = {}
        for q in D.Document(docx).element.body.iter('{http://schemas.openxmlformats.org/wordprocessingml/2006/main}p'):
            W = '{http://schemas.openxmlformats.org/wordprocessingml/2006/main}'; jc = q.find('./%spPr/%sjc' % (W, W)); t = norm(''.join(x.text or '' for x in q.iter(W + 't')))
            if t: C.setdefault(t, set()).add(jc is not None and jc.get(W + 'val') == 'center')
        k = 0
        for e in main.select('blockquote, section > p, .res-entry > p'):
            if e.find('img') or {'mm-gl', 'mm-mid', 'mm-centred', 'mm-wordline'} & set(cls(e)): continue
            ps = [z for z in (e.find_all('p') or [e]) if T(z)]
            if ps and all(C.get(norm(T(z))) == {True} for z in ps): e['class'] = cls(e) + ['mm-centred']; k += 1; report.append(('rules', 'centred as in Word (28 Dec)', T(e)[:60]))
