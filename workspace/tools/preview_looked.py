import sys; sys.exit("RETIRED 28 Dec 2026 (owner 13:00): small faults never delay a page. Use tools/preview_gate.py on the preview and tools/make_upload.py for the upload file (START-HERE section 1b).")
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
# 23 Dec 2026 (owner 21:06-21:07): the page is also held against his Word file, page by page (word_check.py)
wd = '/home/claude/preview-check/word'; wm = os.path.join(wd, 'manifest.json')
if not os.path.exists(wm): bad.append('no Word comparison: run word_check.py <page> <Word PDF> and look at every sheet')
else:
    w = json.load(open(wm))
    if hashlib.sha256(open(page, 'rb').read()).hexdigest() != w['sha256']: bad.append('the Word comparison is of another version of the page: run word_check.py again')
    wl = os.path.join(wd, 'looked.txt'); ws = {}
    if os.path.exists(wl):
        for l in open(wl, encoding='utf-8'):
            if ':' in l: k, v = l.split(':', 1); ws[k.strip()] = v.strip()
        if os.path.getmtime(wl) < os.path.getmtime(wm): bad.append('word/looked.txt is older than the Word sheets')
    for nm in w['sheets']:
        if len(ws.get(nm, '')) < 15: bad.append('Word page not compared (no line of what differs): ' + nm)
# 23 Dec 2026 (owner 21:35-21:39 "why 14? where did you get that number from?"): no hand-set size without a source
_pn = os.path.basename(os.path.dirname(os.path.abspath(page))); _ps = '/home/claude/mm/pages/%s.py' % _pn
if os.path.exists(_ps):
    import subprocess
    _r = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'numbers_gate.py'), _ps], capture_output=True, text=True)
    if _r.returncode != 0: bad.append('numbers set by hand with no source (numbers_gate.py):\n' + _r.stdout.strip())
else: bad.append('no page settings found at ' + _ps + ' for the numbers check')
_o = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'overlap_check.py'), page], capture_output=True, text=True)   # 23 Dec 2026: text under an image
if _o.returncode != 0: bad.append('text covered by an image (overlap_check.py):\n' + _o.stdout.strip())
_o = subprocess.run([sys.executable, os.path.join(os.path.dirname(os.path.abspath(__file__)), 'row_space.py'), page], capture_output=True, text=True)   # 26 Dec 2026 (owner 20:14 "ensure it doesn't happen again"): the space above and below image rows
if _o.returncode != 0: bad.append('space above and below image rows not the same (row_space.py):\n' + _o.stdout.strip())
for b in bad: print('  FAULT ' + b)
# 24 Dec 2026 (owner 12:01 "Implement 1 and 2"): the preview must already have passed the full send gate (preview_full.sh), for this exact page
_fg = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(page))), os.path.basename(os.path.dirname(os.path.abspath(page))) + '.fullgate.ok')
import hashlib
if not os.path.exists(_fg) or open(_fg).read().strip() != hashlib.sha256(open(page,'rb').read()).hexdigest():
    bad.append('the final checks (height, speed, code, format, lines, place, links) have not passed on this exact preview - run preview_full.sh first')
print('PREVIEW CHECK PASSED' if not bad else 'PREVIEW CHECK FAILED (%d)' % len(bad))
sys.exit(1 if bad else 0)
