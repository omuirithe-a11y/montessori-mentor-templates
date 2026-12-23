"""live_check.py <upload zip> - is every page in the zip live on montessorimentor.co.uk, byte for byte?
23 Dec 2026 (owner 19:07): Claude reported "all 51 right" when its loop had silently skipped the home page, which he had
not uploaded. This check counts: it fetches EVERY index.html in the zip (the zip's root index.html is the home page, /),
and its last line says LIVE CHECK PASSED only when the number of pages checked equals the number of index.html files
in the zip and every one matches. Anything else is LIVE CHECK FAILED with the pages named. Report its last line as it is.
Images are compared by picture (Hostinger re-compresses JPEGs): same size, mean difference under 4 of 255."""
import sys, zipfile, subprocess, time, io, random

zp = sys.argv[1]
z = zipfile.ZipFile(zp)
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/124 Safari/537.36'
def get(path):
    for t in range(3):
        r = subprocess.run(['curl', '-s', '-m', '30', '-A', UA, '-w', '\n%{http_code}',
                            'https://montessorimentor.co.uk/%s?nc=%d' % (path, random.randrange(10**9))], capture_output=True)
        body, _, code = r.stdout.rpartition(b'\n')
        if code == b'200': return body, 200
        time.sleep(20)
    return body, int(code or 0)
pages = sorted(n for n in z.namelist() if n == 'index.html' or n.endswith('/index.html'))
images = sorted(n for n in z.namelist() if '/images/' in n and not n.endswith('/'))
bad, checked = [], 0
for n in pages:
    path = n[:-len('index.html')]                     # '' for the home page
    body, code = get(path)
    checked += 1
    if body != z.read(n): bad.append('/%s (HTTP %s) differs from the zip' % (path, code))
    time.sleep(1.2)
ichecked = 0
if images:
    from PIL import Image
    import numpy as np
    for n in images:
        body, code = get(n.split('?')[0]) if False else (subprocess.run(['curl', '-s', '-m', '30', '-A', UA,
                     'https://montessorimentor.co.uk/' + n], capture_output=True).stdout, 200)
        ichecked += 1
        try:
            a = Image.open(io.BytesIO(z.read(n))).convert('RGB'); b = Image.open(io.BytesIO(body)).convert('RGB')
            s = (200, int(200 * a.height / a.width) + 1)
            if a.size != b.size or float(np.abs(np.asarray(a.resize(s), float) - np.asarray(b.resize(s), float)).mean()) > 4:
                bad.append('/' + n + ' differs')
        except Exception:
            bad.append('/' + n + ' missing or not an image')
        time.sleep(0.7)
for b in bad: print('FAULT: ' + b)
ok = not bad and checked == len(pages) and ichecked == len(images)
print('LIVE CHECK %s: %d of %d pages and %d of %d images checked, %d faults' % (
    'PASSED' if ok else 'FAILED', checked, len(pages), ichecked, len(images), len(bad)))
