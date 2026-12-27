"""27 Dec 2026, owner 13:10: "add the changes that have been made to the different templates to each of the live pages so they are all up to date. and the menus on each page should be current and open all live pages." usage: update_live.py LIVE_DIR OUT_DIR [page ...] (LIVE_DIR/<page>.html -> OUT_DIR/<page>/index.html)"""
import sys, os, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import menu_current, lines22, under30, froebel
HERE = os.path.dirname(os.path.abspath(__file__))
TPL = set('books-by-montessori books-of-interest picture-books resources websites'.split())     # built from the present Resources template
RES = set('culture-resources curriculum-scope-and-sequence-resources essential-elements-resources mathematics-resources practical-life-resources sensorial-resources the-role-of-the-adult-resources observations-for-teachers staff school-handbook beginning-of-the-year-for-teachers classroom-management'.split())
CARD = {'home', 'play'}
def css(k):
    H = 'html:not(#mm-n1):not(#mm-n2) body '
    f = lambda sel, d: ','.join(H + x for x in sel.split('|')) + '{' + d + '}'
    TXT = 'main#content p:not(.mm-gl):not(.mm-cap):not(.mm-twocap)|main#content li|main#content .micro-label|main#content .sub-label|main#content .res-item|main#content .res-title|main#content h3|main#content h2|main#content h4|main#content table td|main#content table th'
    def size(a, b, q, bandl, lab):
        return (f(TXT, 'font-size:%spx !important;line-height:%spx !important' % (a, b)) + f('main#content blockquote|main#content blockquote p|main#content blockquote cite|main#content blockquote span.mm-attr', 'font-size:%spx !important;line-height:%spx !important' % (a, q))
            + f('main#content figcaption|main#content .mm-cap', 'font-size:16px !important') + f('.mc-band p|.mc-band p.mc-by', 'font-size:%spx !important' % a) + f('.site-foot-in|.site-foot-in a|.site-foot-in span', 'font-size:15px !important')
            + f('.toc-wrap .toc-label', 'font-size:%spx !important' % lab) + f('.toc-wrap li|.toc-wrap a', 'font-size:%spx !important' % a))
    return ('<style id="mm-now-css">/* 27 Dec 2026, owner 13:10: the sizes and lines of the templates (18, 22 between lines, 20 in quotations, captions 16, footer 15; 400 unless marked bold) */'
            + '@media (min-width:641px){' + size(18, 34, 32, 40, 20 if k == 'R' else 18) + '}@media (max-width:640px){' + size(17, 33, 31, 36, 19 if k == 'R' else 18) + '}'
            + f('main#content *:not(strong):not(b):not(td):not(th):not(.ref-label):not(strong *):not(b *):not(.micro-label):not(.micro-label *):not(.lbl-bold):not(.lbl-bold *)|.toc-wrap *|.mc-band *|.hero *', 'font-weight:400 !important') + '</style>')
NAMES = {'marginTop': 'margin-top', 'marginBottom': 'margin-bottom', 'paddingTop': 'padding-top', 'paddingBottom': 'padding-bottom'}
def through(s):
    # the older pages' scripts write style.marginTop=... directly, which nothing can stop; the same through setProperty, which mm-now-numbers can refuse
    def one(m):
        e = m.group(2); d = 0
        for c in e:
            d += (c in '([{') - (c in ')]}')
            if d < 0 or (c == ',' and d == 0): return m.group(0)
        return ".style.setProperty('%s',String(%s))%s" % (NAMES[m.group(1)], e.strip(), m.group(3))
    out = []; pos = 0
    for m in re.finditer(r'<script\b[^>]*>(.*?)</script>', s, re.S):
        out.append(s[pos:m.start(1)]); out.append(re.sub(r"\.style\.(marginTop|marginBottom|paddingTop|paddingBottom)\s*=(?!=)\s*([^;\n}]+?)\s*(;|\}|\n)", one, m.group(1))); pos = m.end(1)
    return ''.join(out) + s[pos:]
def update(s, n, BASE):
    s = froebel.fix(menu_current.set_menu(s, n, BASE), n)
    s = s.replace('https://montessoriworld.org/info/Margaret-Homfray.html', 'https://www.montessoriworld.org/about-montessoriworld')   # dead link found 25 Dec (The English Curriculum)
    if n in CARD: return s
    if n == 'books-of-interest':   # a book's title and author, then the text about it: lines of one entry (22), however long the title is
        s, k = re.subn(r'(<p class="res-desc)("[^>]*>(?:<a [^>]*>)?<em>(?:(?!</p>).)*?</p>\s*<p class="res-desc)(")', r'\1 mm-tlist\2 mm-tlist\3', s, flags=re.S); print('books', k)
    if n in TPL:
        import subprocess, tempfile
        a, b = tempfile.mktemp(), tempfile.mktemp(); open(a, 'w', encoding='utf-8', newline='').write(under30.set30(s)); subprocess.run([sys.executable, HERE + '/toc40.py', 'res', a, b], check=True)
        return lines22.set22(open(b, encoding='utf-8', newline='').read())
    k = 'R' if n in RES else 'E'
    j = open(HERE + '/now_numbers.js', encoding='utf-8').read().replace('@KIND@', k).replace('@KEEP@', '{}').replace('@LONG@', str({'staff': 150}.get(n, 80)))
    s = through(s)
    s = re.sub(r'(<img\b[^>]*?\salt=")[^"]+(")', r'\1\2', s)   # his rule of 28 and 30 Oct: no image descriptions
    i = s.rindex('</head>'); s = s[:i] + css(k) + s[i:]
    i = s.index('</main>') + 7; return s[:i] + j + s[i:]
if __name__ == '__main__':
    L, O = sys.argv[1:3]; BASE = menu_current.base(open('/home/claude/in27/the-montessori-materials/index.html', encoding='utf-8').read())
    for n in sys.argv[3:] or sorted(x[:-5] for x in os.listdir(L) if x.endswith('.html')):
        if os.path.isdir('/home/claude/out27/' + n): continue
        s = update(open(f'{L}/{n}.html', encoding='utf-8', newline='').read(), n, BASE); os.makedirs(f'{O}/{n}', exist_ok=True); open(f'{O}/{n}/index.html', 'w', encoding='utf-8', newline='').write(s)
    print('done')
