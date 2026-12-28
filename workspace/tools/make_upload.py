#!/usr/bin/env python3
"""make_upload.py PAGE BUILD_DIR OUT_DIR   (28 Dec 2026, owner 13:00 "go") - THE ONLY WAY TO MAKE AN UPLOAD FILE.
Run it when he says "prepare for hostinger". It compares, and nothing else: the build's zip must be the approved preview (BUILD_DIR/preview,
the version last put online for him) plus the two copy-protection blocks, with the same images. No height, speed, spacing or internet tests here:
those belong to tools/preview_gate.py, on the preview. BUILD_DIR/preview must have its pass from preview_gate.py (PASS file with the page's sha256)."""
import sys, os, re, zipfile, hashlib, shutil
page, bd, out = sys.argv[1:4]; pv = os.path.join(bd, 'preview'); zp = os.path.join(bd, page + '.zip')
def stop(m): print('STOPPED: ' + m); sys.exit(1)
a = open(os.path.join(pv, 'index.html'), encoding='utf-8', newline='').read(); sha = hashlib.sha256(a.encode()).hexdigest()
ok = os.path.join(bd, 'preview-gate.ok')
if '--first' not in sys.argv and (not os.path.exists(ok) or open(ok).read().split()[0] != sha): stop('this exact preview has no pass from tools/preview_gate.py; run it first')
z = zipfile.ZipFile(zp); names = set(z.namelist())
if {n.split('/')[0] for n in names} != {page}: stop('the zip must hold one folder, ' + page)
b = z.read(page + '/index.html').decode('utf-8')
for p in (r'<style id="mm-protect">.*?</style>', r'<script id="mm-protect-js">.*?</script>'):
    m = re.findall(p, b, re.S)
    if len(m) != 1: stop('copy protection: %d of %s' % (len(m), p[:26]))
    if re.search(p, a, re.S): stop('the preview has copy protection; it must not')
    b = b.replace(m[0], '', 1)
if a != b: stop('the zip is not the approved preview')
used = set(re.findall(r'(?<![A-Za-z0-9/.])images/[A-Za-z0-9_.-]+', a)); n = 0
for i in sorted(used):
    f = os.path.join(pv, i)
    if not os.path.exists(f) or page + '/' + i not in names: stop('missing image ' + i)
    if open(f, 'rb').read() != z.read(page + '/' + i): stop('different image ' + i)
    n += 1
os.makedirs(out, exist_ok=True); o = os.path.join(out, page + '-UPLOAD.zip'); shutil.copyfile(zp, o)
print('UPLOAD FILE READY: %s  %.1f MB  sha256 %s\n%d images identical, copy protection on, page identical to the approved preview' % (o, os.path.getsize(o) / 1e6, hashlib.sha256(open(o, 'rb').read()).hexdigest()[:8], n))
