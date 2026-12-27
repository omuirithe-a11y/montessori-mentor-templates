"""27 Dec 2026, owner 13:10 "the menus on each page should be current and open all live pages". menu_current.set_menu(s, slug): the one current menu, with the page's own marks (aria-current)."""
import re
NEW = {'The Three-Hour Cycle Resources': '/the-three-hour-cycle-resources/', 'The Montessori Materials': '/the-montessori-materials/', 'The Montessori Materials Resources': '/the-montessori-materials-resources/', 'The Montessori Materials Sourcing': '/the-montessori-materials-sourcing/'}
def nav_span(s):
    a = s.rindex('<nav', 0, s.index('id="site-nav"')) if s.rfind('<nav', 0, s.index('id="site-nav"')) >= 0 and '>' not in s[s.rfind('<nav', 0, s.index('id="site-nav"')):s.index('id="site-nav"')] else None
    assert a is not None; return a, s.index('</nav>', a) + 6
def base(src):
    a, b = nav_span(src); n = re.sub(r'\s*aria-current="page"', '', src[a:b])
    for t, u in NEW.items(): n = n.replace('<span class="np">%s</span>' % t, '<a href="%s">%s</a>' % (u, t))
    return n
def set_menu(s, slug, BASE):
    a, b = nav_span(s); old = s[a:b]; url = '/' if slug == 'home' else '/%s/' % slug
    top = re.findall(r'<a (?=[^>]*class="top")(?=[^>]*aria-current)[^>]*href="([^"]*)"', old) or re.findall(r'<a (?=[^>]*class="top")(?=[^>]*aria-current)[^>]*>', old)
    n = BASE; marks = set(re.findall(r'href="([^"]*)"', ' '.join(re.findall(r'<a [^>]*aria-current="page"[^>]*>', old)))) | {url}
    def m(x):
        t = x.group(0); h = re.search(r'href="([^"]*)"', t).group(1)
        istop = 'class="top"' in t
        if (istop and h in top) or (not istop and h == url): t = t[:-1] + ' aria-current="page">'
        return t
    n = re.sub(r'<a [^>]*>', m, n); return s[:a] + n + s[b:]
