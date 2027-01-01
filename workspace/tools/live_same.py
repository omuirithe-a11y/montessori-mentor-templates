#!/usr/bin/env python3
"""live_same.py PAGE UPLOAD.zip  (28 Dec 2026): the live page against the file sent: index.html byte for byte, every image answers. Then the links that did not answer before are tested again."""
import sys, zipfile, subprocess, os, json, hashlib, time
from concurrent.futures import ThreadPoolExecutor
p = sys.argv[1]; B = 'https://montessorimentor.co.uk/' + p + '/'
class _Rec:   # 2 Jan 2027: no zip (a new chat): live_same.py PAGE INDEX.html.gz FILES.txt - the saved copy of the file sent and its list of files
    def __init__(s, g, l): import gzip; s.h = gzip.open(g).read(); s.n = [x.split('  ', 1)[1].strip() for x in open(l) if '  ' in x]
    def read(s, n): return s.h
    def namelist(s): return s.n
z = _Rec(*sys.argv[2:4]) if len(sys.argv) > 3 else zipfile.ZipFile(sys.argv[2])
get = lambda u: subprocess.run(['curl', '-s', '-L', '-m', '40', '-A', 'Mozilla/5.0 Chrome/131.0', u], capture_output=True).stdout
a = z.read(p + '/index.html'); b = get(B + '?v=%d' % time.time())
print('index.html identical' if a == b else 'index.html DIFFERENT (%d / %d)' % (len(a), len(b)))
def img(n):
    r = subprocess.run(['curl', '-s', '-L', '-m', '60', '-o', '/dev/null', '-w', '%{http_code} %{content_type}', '-A', 'Mozilla/5.0 Chrome/131.0', B + n], capture_output=True, text=True).stdout
    return n, r
bad = []; N = [n.split('/', 1)[1] for n in z.namelist() if '/images/' in n and not n.endswith('/')]
with ThreadPoolExecutor(8) as x:
    for n, r in x.map(img, N):
        if not r.startswith('200 image'): bad.append((n, r))
print('%d images, %d do not answer' % (len(N), len(bad)), bad[:5])
f = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), 'records', 'links', p + '.json')
if os.path.exists(f):
    L = json.load(open(f))
    for u, c in L.items():
        if c[0] not in '23':
            r = subprocess.run(['curl', '-s', '-L', '-m', '25', '-o', '/dev/null', '-w', '%{http_code}', '-A', 'Mozilla/5.0 (Macintosh) Chrome/131.0', u], capture_output=True, text=True).stdout; print('link again', r, u); L[u] = r or '000'
    json.dump(L, open(f, 'w'), indent=0)
