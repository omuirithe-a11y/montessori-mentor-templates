"""compare_bytes.py <approved page folder (index.html + images/)> <final upload zip>
23 Dec 2026 (owner 07:49 "Yes" to "replace the slow preview-vs-final render check with a byte check"):
the upload zip is made from the approved preview by make_final.py, which only puts back the two copy-protection blocks
(<style id="mm-protect"> and <script id="mm-protect-js">). So instead of rendering both pages at 5 widths, this proves:
  1. the final index.html with exactly those two blocks taken out is byte for byte the approved index.html;
  2. the two blocks are each there exactly once;
  3. every image the approved page uses is in the zip with the same bytes.
Last line: PAGES MATCH (byte check: ...) or PAGES DIFFER (...), read by send_gate_res.sh like compare_pages.py's."""
import sys, os, re, zipfile, hashlib

apr, zp = sys.argv[1], sys.argv[2]
a = open(os.path.join(apr, 'index.html'), 'rb').read()
z = zipfile.ZipFile(zp)
names = z.namelist()
idx = [n for n in names if n.endswith('/index.html')]
bad = []
if len(idx) != 1:
    print('FAULT: the zip has %d index.html files' % len(idx)); print('PAGES DIFFER (zip layout)'); sys.exit(1)
f = z.read(idx[0])
root = idx[0][:-len('index.html')]
stripped = f
for pat in (rb'<style id="mm-protect">.*?</style>', rb'<script id="mm-protect-js">.*?</script>'):
    n = len(re.findall(pat, stripped, re.S))
    if n != 1: bad.append('copy protection block %s found %d times (should be 1)' % (pat[:28].decode(), n))
    stripped = re.sub(pat, b'', stripped, count=1, flags=re.S)
print('approved: %s (%d bytes, sha256 %s)' % (os.path.join(apr, 'index.html'), len(a), hashlib.sha256(a).hexdigest()[:12]))
print('final:    %s:%s (%d bytes; without the two protection blocks %d bytes, sha256 %s)' % (
    zp, idx[0], len(f), len(stripped), hashlib.sha256(stripped).hexdigest()[:12]))
if stripped != a:
    i = next((k for k in range(min(len(a), len(stripped))) if a[k] != stripped[k]), min(len(a), len(stripped)))
    bad.append('index.html differs from the approved page at byte %d: approved ...%r... final ...%r...' % (
        i, a[max(0, i - 60):i + 60], stripped[max(0, i - 60):i + 60]))
used = sorted(set(m.decode() for m in re.findall(rb'(?:src|href|data-full|srcset)="(images/[^"\s,]+)', a)))
checked = 0
for u in used:
    p = os.path.join(apr, u)
    if not os.path.exists(p): bad.append('approved page uses %s but the approved folder has no such file' % u); continue
    zn = root + u
    if zn not in names: bad.append('%s missing from the zip' % u); continue
    if z.read(zn) != open(p, 'rb').read(): bad.append('%s differs from the approved file' % u); continue
    checked += 1
print('images the approved page uses: %d; same bytes in the zip: %d' % (len(used), checked))
for b in bad: print('FAULT: ' + b)
print('PAGES MATCH (byte check: final = approved + copy protection; %d images identical)' % checked if not bad
      else 'PAGES DIFFER (%d faults)' % len(bad))
