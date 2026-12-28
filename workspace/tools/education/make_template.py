#!/usr/bin/env python3
"""make_template.py [out] - the Education Code Template is the Essay Code Template plus the parts in this folder (owner 25 Dec 2026 22:18, "yes").
Run it after any change to the Essay template or to look.css, spacing.js, title.js; then re-pin tools/v8/strip_compare_nolive.py."""
import os, sys, re, hashlib
D = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(os.path.dirname(os.path.dirname(D)))
rd = lambda p: open(p, encoding='utf-8').read()
t = rd(os.path.join(R, 'Essay Code Template.html'))
def one(a, b):
    global t
    assert t.count(a) == 1, (a[:80], t.count(a)); t = t.replace(a, b)
one('background-position:center 22%"><h1><span>Page title</span></h1></div>', 'background-position:center 50%">' + ''.join("<div class=\"mm-hs\" style=\"background-image:url('images/hero-%d.jpg')\"></div>" % k for k in range(2, 7)) + '<h1><span>Page title</span></h1></div>')
sys.path.insert(0, os.path.join(R, 'workspace', 'tools'))
b = rd(os.path.join(R, 'workspace', 'tools', 'build_page.py'))
badge = ''.join(eval('(' + re.search(r"css_ = \(('html body main p\.mm-pdfline.*?)\)\n", b, re.S).group(1) + ')'))
turn = rd(os.path.join(D, 'turn.html')).strip()
i = t.rindex('</head>'); t = t[:i] + '<style id="mm-pdfline">' + badge + '</style></head>' + t[i + 7:]
end = turn + '<style id="mm-education">\n' + rd(os.path.join(D, 'look.css')) + '</style><script id="mm-one-spacing">\n' + rd(os.path.join(D, 'spacing.js')) + '</script><script id="mm-title-fit">\n' + rd(os.path.join(D, 'title.js')) + '</script>' + '<style id="mm-r150-css"></style><script id="mm-r150">\n' + rd(os.path.join(D, 'rows.js')) + '</script>' + rd(os.path.join(R, 'workspace', 'tools', 'pages', 'pdf-column.html')).strip()
t = re.sub(r'<script id="mm-one-spacing">.*?</script>\n?', '', t, flags=re.S)   # 27 Dec 2026: the essay template has its own spacing script now; Education keeps its own below
# 28 Dec 2026 (owner 08:23, 7.6): an image centred between the first and last lines beside it (mm-vmid, spacing.js) is not levelled with the first line
one("      if(f.closest('blockquote')||getComputedStyle(f).cssFloat==='none')return;\n      var nx=f.nextElementSibling;while(nx&&(nx.classList.contains('mm-gl')||nx.classList.contains('mm-fspacer')||nx.classList.contains('mm-float')))", "      if(f.closest('blockquote')||f.matches('.mm-vmid')||getComputedStyle(f).cssFloat==='none')return;\n      var nx=f.nextElementSibling;while(nx&&(nx.classList.contains('mm-gl')||nx.classList.contains('mm-fspacer')||nx.classList.contains('mm-float')))")
i = t.rindex('</body>'); t = t[:i] + end + '</body>' + t[i + 7:]
o = sys.argv[1] if len(sys.argv) > 1 else os.path.join(R, 'Education Code Template.html')
open(o, 'w', encoding='utf-8').write(t); print(o, len(t), hashlib.sha256(t.encode()).hexdigest())
