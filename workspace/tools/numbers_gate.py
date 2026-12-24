"""numbers_gate.py <page settings .py> (23 Dec 2026, owner 21:35-21:39: "why 14? where did you get that number from?",
"STOP MAKING THESE DECISIONS THAT ARE COMPLETELY INCONSISTENT WITH EVERYTHING ELSE ON MY SITE", "how can we make that happen in future?").
Every size or space a page's settings set by hand (data-gap values, px / em sizes in CSS or scripts) must be listed in
allowed/<page>-numbers.txt with where it comes from: his words with the date, or the template's own value. A number with no
source is refused. Settings files a page loads (runpy) are read too. Ends NUMBERS CHECK PASSED or NUMBERS CHECK FAILED."""
import sys, os, re
page_py = os.path.abspath(sys.argv[1]); name = os.path.basename(page_py)[:-3]
here = os.path.dirname(os.path.abspath(__file__))
allowed = os.path.join(here, 'allowed', name + '-numbers.txt')
files = [page_py]
src_ = open(page_py, encoding='utf-8').read()
for v, m in re.findall(r"(\w+)\s*=\s*runpy\.run_path\([^\n]*'([\w.-]+\.py)'", src_):
    f = os.path.join(os.path.dirname(page_py), m)   # only settings whose layout this page runs (POST_MAIN or CSS), not helpers
    if re.search(re.escape(v) + r"\[['\"](POST_MAIN|CSS)['\"]\]", src_) and os.path.exists(f) and f not in files: files.append(f)
found = []
for f in files:
    for n, line in enumerate(open(f, encoding='utf-8'), 1):
        code = line.split('  # ')[0] if not line.lstrip().startswith('#') else ''
        if not code.strip(): continue
        for m in re.finditer(r"data-gap'\]\s*=\s*'(\d+)'", code): found.append((os.path.basename(f), 'data-gap ' + m.group(1), code.strip()))
        for m in re.finditer(r"([a-z-]+)\s*:\s*(-?\d+(?:\.\d+)?)(px|em)\b", code):
            if m.group(1) in ('min-width', 'max-width'): continue   # the template's own widths (641, 768, 900 ...)
            found.append((os.path.basename(f), '%s:%s%s' % m.groups(), code.strip()))
ok = {}
if os.path.exists(allowed):
    for l in open(allowed, encoding='utf-8'):
        if l.strip() and not l.startswith('#') and l.count('|') >= 2:
            k, ctx, src = [x.strip() for x in l.split('|', 2)]
            if len(src) >= 12: ok.setdefault(k, []).append(ctx)
bad = []
for f, k, code in found:
    if not any(c and c in code for c in ok.get(k, [])): bad.append((f, k, code[:140]))
seen = set()
for f, k, c in bad:
    if (f, k, c) in seen: continue
    seen.add((f, k, c)); print('  NO SOURCE %s  %s  in: %s' % (f, k, c))
print('%d numbers set by hand, %d without a source' % (len(found), len(seen)))
print('NUMBERS CHECK PASSED' if not seen else 'NUMBERS CHECK FAILED')
sys.exit(1 if seen else 0)
