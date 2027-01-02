#!/usr/bin/env python3
"""all_links.py PAGE [INDEX.html.gz]  (2 Jan 2027, his words 17:31: "when it's on hostinger test all links").
Tests EVERY link of the live page (or of the saved file), nothing from memory. OPENS: 200. REFUSES: 401/403/405/429/5xx or no answer, not dead: confirm with WebSearch (extended).
DEAD: 404/410. MOVED: opens, but at another address: look whether it is still the right page. Changes nothing, saves nothing."""
import sys, re, html, gzip, subprocess
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import urljoin, urlsplit, unquote
p = sys.argv[1]; B = 'https://montessorimentor.co.uk/' + p + '/'
UA = 'Mozilla/5.0 Chrome/131.0'
if len(sys.argv) > 2: t = gzip.open(sys.argv[2]).read().decode('utf-8')
else:
    r = subprocess.run(['curl', '-s', '-L', '-m', '40', '-A', UA, '-w', '\n%{http_code}', B], capture_output=True).stdout.decode('utf-8', 'replace')
    t, c = r.rsplit('\n', 1)
    if c != '200': sys.exit('STOPPED: the live page answers ' + c)
H = [html.unescape(x).strip() for x in re.findall(r'<a\b[^>]*?\bhref\s*=\s*["\']([^"\']*)["\']', t)]
ids = set(re.findall(r'\bid=["\']([^"\']+)["\']', t))
badid = sorted({h for h in H if h.startswith('#') and len(h) > 1 and unquote(h[1:]) not in ids})
U = sorted({urljoin(B, h) for h in H if h and not h.startswith(('#', 'mailto:', 'tel:', 'javascript:'))})
def one(u):
    for a in (['-A', UA], []):
        r = subprocess.run(['curl', '-s', '-L', '-m', '45', '-o', '/dev/null', '-w', '%{http_code} %{url_effective}', *a, u.split('#')[0]], capture_output=True, text=True).stdout
        c, _, e = r.partition(' ')
        if c == '200': break
    return u, c, e
n = lambda x: (urlsplit(x).netloc.lower().removeprefix('www.'), unquote(urlsplit(x).path).rstrip('/'), urlsplit(x).query)
with ThreadPoolExecutor(10) as x: R = list(x.map(one, U))
dead = [r for r in R if r[1] in ('404', '410')]; ok = [r for r in R if r[1] == '200']; ref = [r for r in R if r not in dead and r not in ok]
for r in dead: print('DEAD   ', r[1], r[0])
for r in ref: print('REFUSES', r[1], r[0])
for r in ok:
    if n(r[0]) != n(r[2]): print('MOVED  ', r[0], '->', r[2])
for b in badid: print('NO PLACE ON THE PAGE', b)
print('%d links: %d open, %d refuse or do not answer, %d dead' % (len(R), len(ok), len(ref), len(dead)))
