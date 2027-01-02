"""2 Jan 2027, 14:03-14:12: "the goal is to have the templates as similar as possible". His answers, one by one:
text black in every template ("yes", 14:03); "Table of contents" 20 in both, colours kept (14:05); justified at 641-830 in all ("yes", 14:05); line under green headings "always 1" (14:05), 16 below the letters;
above a green heading "always 50" (14:06); images beside text 150 for all future pages, his named exceptions and the finished pages unchanged (14:07); lists under a green heading in the Resources layout in all ("yes", 14:12); "the number under the hero/and above the footer: make it 50, not 40" (14:12).
Also from the to-do of 30 Dec, into the Essay template: lists 30/54, rows that shrink to fit at 641-830, the line under green headings.
usage: unify_2jan.py REPO   (changes the Essay and Resources templates, the Education parts, and makes the Education template)"""
import sys, os, re, subprocess
R = sys.argv[1]; ED = os.path.join(R, 'workspace', 'tools', 'education'); rd = lambda p: open(p, encoding='utf-8', newline='').read()
def wr(p, s): open(p, 'w', encoding='utf-8', newline='').write(s)
def one(t, a, b, n=1):
    assert t.count(a) == n, (a[:90], t.count(a)); return t.replace(a, b)
W = '/* 2 Jan 2027, 14:12: 50 below the hero and above the footer, was 40 */'
ENT = '''/* 2 Jan 2027 (owner 14:12 "yes"): the lines of an entry in the Resources layout, by the Resources template's numbers */function entry(x,y){if(y.getAttribute('data-gap')&&!y.matches('blockquote')&&y.closest('.res-entry'))return +y.getAttribute('data-gap');var ex=x.closest('.res-entry'),ey=y.closest('.res-entry');if(!ex&&!ey)return 0;if(x.matches('h1,h2,p.mm-gl')||y.matches('h1,h2,p.mm-gl')||x.matches('.mm-row,figure,blockquote')||y.matches('.mm-row,figure,blockquote'))return 0;if(x.matches('h3.material-name'))return 22;if(y.matches('h3.material-name'))return 50;if(ex!==ey){var s=y.closest('section');return s&&!s.querySelector('p.mm-gl')?50:40;}if(y.matches('.res-item')&&y.querySelector('.res-title'))return 40;return x.matches('p')&&y.matches('p')&&x.textContent.trim().length>=80&&y.textContent.trim().length>=80?30:22;}
'''
BL = "if(!c.textContent.trim()&&!c.querySelector('.pim')&&!c.matches('p.mm-gl'))return;out.push(c);});});return out;}"
def spacing(s):
    s = one(s, "[].forEach.call(s.children,function(c){if(c.matches('.mm-fspacer", "[].reduce.call(s.children,function(l,c){return l.concat(c.matches('.res-entry')?[].slice.call(c.children):[c]);},[]).forEach(function(c){if(c.matches('.mm-fspacer")
    s = one(s, BL, BL + ENT)
    s = one(s, "if(fifty(x,y))return 50;", "var EN=entry(x,y);if(EN)return EN;if(fifty(x,y))return 50;")
    for v in ('d3=40-', 'd4=40-', 'd5=40-'): s = one(s, v, v.replace('40', '50'))
    s = one(s, "document.querySelectorAll('main section'),function(sc){", "document.querySelectorAll('main section,main .res-entry'),function(sc){")
    s = one(s, "'main section > ul > li:first-child, main section > ol > li:first-child'", "'main section > ul > li:first-child, main section > ol > li:first-child, main .res-entry > ul > li, main .res-entry > ol > li'")
    return s.replace('/* 28 Dec 2026 (owner 12:17', W + '/* 28 Dec 2026 (owner 12:17', 1)
LOOK = '''<style id="mm-same-2jan">/* 2 Jan 2027, 14:03-14:12 (owner): the same look in every template */
html body main#content{--ink:#000;color:#000}html body .toc-wrap a,html body .toc-wrap li{color:#000}
html:not(#mm-w):not(#mm-w2) body .toc-wrap .toc-label{font-size:20px !important}
@media (min-width:641px){html body main .mm-float .pim{height:150px !important;max-height:none !important;width:auto !important}}
html body main section > h2.mm-hc-00B050{border-bottom:1px solid currentColor !important}</style>'''
# Essay
p = os.path.join(R, 'Essay Code Template.html'); t = rd(p); assert 'mm-same-2jan' not in t
m = re.search(r'(<script id="mm-one-spacing">)(.*?)(</script>)', t, re.S); s = spacing(m[2])
s = one(s, "el.matches('h2.mm-hc-EE0000')", "el.matches('h2:is(.mm-hc-EE0000,.mm-hc-00B050):not(.mm-noline)')")
s = one(s, "document.querySelectorAll('main h2.mm-hc-EE0000')", "document.querySelectorAll('main h2:is(.mm-hc-EE0000,.mm-hc-00B050):not(.mm-noline)')")
s = one(s, "b.matches('h2.mm-hc-EE0000')", "b.matches('h2:is(.mm-hc-EE0000,.mm-hc-00B050)')")
s = one(s, "if(x.matches('p.mm-twocap'))return 20;", "if(x.matches('p.mm-twocap'))return 20;/* 2 Jan 2027: an underlined phrase on its own line 40 above, 15 below its underline, as on Resources */if(y.matches('p.mm-ul'))return 40;if(x.matches('p.mm-ul'))return 18;")
t = t[:m.start(2)] + s + t[m.end(2):]
t = one(t, 'var d=40-(t-h.getBoundingClientRect().bottom)', 'var d=50-(t-h.getBoundingClientRect().bottom)'); t = one(t, 'pt+60.5-gap', 'pt+50-gap'); t = one(t, 'G=ph?40:60;', 'G=50;')
rj = rd(os.path.join(ED, 'rows.js')); pc = rd(os.path.join(R, 'workspace', 'tools', 'pages', 'pdf-column.html')).strip()
b = rd(os.path.join(R, 'workspace', 'tools', 'build_page.py')); badge = ''.join(eval('(' + re.search(r"css_ = \(('html body main p\.mm-pdfline.*?)\)\n", b, re.S).group(1) + ')'))
r = rd(os.path.join(R, 'Resources Code Template.html')); part = lambda i: re.search(r'<(style|script) id="%s">.*?</\1>' % i, r, re.S)[0]
LISTS = '<style id="mm-lists-2jan">/* 20-22 Oct: numbered lists 30, dash lists 54, as on the finished pages */@media (min-width:641px){html:not(#mm-u):not(#mm-v) body main ol>li{padding-left:30px !important}html:not(#mm-u):not(#mm-v) body main :is(section,.res-entry) > ul{padding-left:54px !important}html:not(#mm-u):not(#mm-v) body main :is(section,.res-entry) > ul > li::before{left:-30px !important}}</style>'
i = t.rindex('</head>'); t = t[:i] + '<style id="mm-pdfline">' + badge + '</style><style id="mm-entries">' + rd(os.path.join(ED, 'entries.css')) + '</style>' + part('mm-res-phone-flow') + part('mm-res-2nov-f') + LISTS + LOOK + '<style>html body main section > h2.mm-hc-EE0000{border-bottom:1px solid currentColor !important}</style>' + t[i:]
ex = part('mm-res-extra-js'); m = re.search(r'<script id="mm-res-extra-js">.*?</script>', t, re.S); t = t[:m.start()] + one(ex, 'function run(){cols();bottoms();}', 'function run(){cols();bottoms();if(window.__mmKeepSize)window.__mmKeepSize();}') + part('mm-res-2nov-f-js') + t[m.end():]
i = t.rindex('</body>'); t = t[:i] + '<style id="mm-r150-css"></style><script id="mm-r150">\n' + rj + '</script>' + pc + t[i:]; wr(p, t)
t = rd(p); t = one(t, '{html body main .mm-float .pim{height:120px !important;', '{html body main .mm-float .pim{height:150px !important;'); wr(p, t)
# Education: its own spacing script, the rest from Essay
f = os.path.join(ED, 'spacing.js'); wr(f, spacing(rd(f)))
f = os.path.join(ED, 'make_template.py'); g = rd(f)
g = one(g, """t = t[:i] + '<style id="mm-pdfline">' + badge + '</style></head>' + t[i + 7:]""", """t = t if 'id="mm-pdfline"' in t else t[:i] + '<style id="mm-pdfline">' + badge + '</style></head>' + t[i + 7:]""")
g = one(g, """ + '<style id="mm-r150-css"></style><script id="mm-r150">\\n' + rd(os.path.join(D, 'rows.js')) + '</script>' + rd(os.path.join(R, 'workspace', 'tools', 'pages', 'pdf-column.html')).strip()""", '   # 2 Jan 2027: rows.js and the PDF column are in the Essay template')
wr(f, g); print(subprocess.run([sys.executable, f], capture_output=True, text=True))
# Resources
p = os.path.join(R, 'Resources Code Template.html'); t = r
t = one(t, part('mm-res-2nov-h'), ''); t = one(t, 'else fit(x,hb,40);', 'else fit(x,hb,50);'); t = one(t, 'if(n){fit(n,hb,40);', 'if(n){fit(n,hb,50);'); t = one(t, 'pt+40-gap', 'pt+50-gap'); t = one(t, 'G=40;   /* 2 Jan 2027 (owner 13:51)', 'G=50;   /* 2 Jan 2027 (owner 14:12)')
t = one(t, 'HG=42,FG=35.2', 'HG=50,FG=45.2'); t = one(t, "'.mm-row,.mm-set,figure,.mm-float'))FG=40;", "'.mm-row,.mm-set,figure,.mm-float'))FG=50;"); t = one(t, 'G=pg?FG:40;', 'G=pg?FG:50;')
t = one(t, "set(h,h.tagName==='H2'?60:40)", "set(h,h.tagName==='H2'?50:40)")
i = t.rindex('</head>'); t = t[:i] + LOOK.replace('</style>', 'html body main section > h2.mm-hc-00B050{padding-bottom:11.4px !important}</style>') + t[i:]; wr(p, t)
# numbers.txt
p = os.path.join(R, 'workspace', 'tools', 'numbers.txt'); s = rd(p)
for k, v, why in (('hero-under', '50 | 50 | 50', 'hero to the first line or "Table of contents" | 2 Jan 2027 14:12 "make it 50, not 40"'), ('toc-above', '50 | 50 | -', 'hero to "Table of contents" | 2 Jan 2027 14:12 "the number under the hero ... make it 50, not 40"'),
                  ('footer-above', '50 | 50 | 50', 'last line to the blue footer | 2 Jan 2027 14:12 "make it 50, not 40"'), ('toc-label', '20 | 20 | -', '"Table of contents" | 2 Jan 2027 14:05 "make them both 20"'),
                  ('green-above', '50 | 50 | 50', 'above a green heading, after text | 2 Jan 2027 14:06 "always 50"'), ('red-line', '16 | 16 | 16', 'red or green heading\'s letters to its line | 8 Nov, 28 Dec; Resources 12.6 until 2 Jan 2027'),
                  ('beside', '150 | 150 | 150', 'images beside text | 2 Jan 2027 14:07 "that number for all future pages"; his named exceptions stay')):
    s, n = re.subn(r'(?m)^%s \|.*$' % k, lambda _: '%s | %s | %s' % (k, v, why), s); assert n == 1, k
wr(p, s); print('done')
