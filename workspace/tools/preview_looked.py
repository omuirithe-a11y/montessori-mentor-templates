"""preview_looked.py <page index.html>: the second half of the preview check (21 Dec 2026, owner: "why the fuck do i have to
fucking ask you again and again to fucking check it"). Passes only when looked.txt names every piece the check cut, each with a line
of what it shows, and the page is byte for byte the page the pieces were cut from. Ends PREVIEW CHECK PASSED or PREVIEW CHECK FAILED."""
import sys, os, json, hashlib
page = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
if os.path.isdir(page): page = os.path.join(page, 'index.html')
pdir = '/home/claude/preview-check/pieces'
m = json.load(open(os.path.join(pdir, 'manifest.json')))
bad = []
if os.path.abspath(m['page']) != os.path.abspath(page): bad.append('the pieces are of ' + m['page'] + ', not this page')
if hashlib.sha256(open(page, 'rb').read()).hexdigest() != m['sha256']: bad.append('the page changed after the pieces were cut: run preview_check.py again')
lk = os.path.join(pdir, 'looked.txt')
lines = [l.strip() for l in open(lk, encoding='utf-8')] if os.path.exists(lk) else []
said = {}
for l in lines:
    if ':' in l: k, v = l.split(':', 1); said[k.strip()] = v.strip()
for nm in m['pieces']:
    if len(said.get(nm, '')) < 15: bad.append('piece not looked at (no line of what it shows): ' + nm)
if os.path.exists(lk) and os.path.getmtime(lk) < os.path.getmtime(os.path.join(pdir, 'manifest.json')): bad.append('looked.txt is older than the pieces')
for b in bad: print('  FAULT ' + b)
print('PREVIEW CHECK PASSED' if not bad else 'PREVIEW CHECK FAILED (%d)' % len(bad))
sys.exit(1 if bad else 0)
