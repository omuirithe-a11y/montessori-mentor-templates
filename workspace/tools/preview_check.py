import sys; sys.exit("RETIRED 28 Dec 2026 (owner 13:00): small faults never delay a page. Use tools/preview_gate.py on the preview and tools/make_upload.py for the upload file (START-HERE section 1b).")
#!/usr/bin/env python3
"""Preview check (21 Dec 2026). A built page is never sent to the owner before this passes.

  python3 workspace/tools/preview_check.py <preview folder or index.html> [build log]

Her words, 21 Dec 2026, after a preview went to her with the captions missing and the signature
drawn 654 px wide: "this can't happen again". A written rule would not have stopped it; this does.
It opens the page at 1440, 1024, 768, 641 and 390 and fails on what she would see:

  0. it writes a picture of the whole page at 1440 and at 390 into /home/claude/preview-check/
     and names them at the end. The page is NOT sent until those pictures have been opened and
     looked at: measurements do not catch everything (21 Dec: a caption measured right but sat
     to the right of its row instead of under it).
  1. script errors on the page
  2. the page scrolls sideways
  3. an image wider than the column it stands in
  4. images in one row not all the same height (her rule: a row's images share one height)
  5. an image in a row taller than 150, or beside text taller than 120 (1 Nov 2026)
  6. one image in a row more than three times the width of the row's smallest - the fault she
     saw on Biography, where a signature strip filled the row and pushed a photo off the edge
  7. a caption the build says it placed that is not on the page (with the build log)
  8. no hero, no menu panel, or a footer without "(c) 2026 Montessori Mentor"

Ends with PREVIEW CHECK FAILED, or PREVIEW CHECK NOT YET PASSED and the pieces to open; preview_looked.py then gives PREVIEW CHECK PASSED (21 Dec 2026).
"""
import json, os, re, subprocess, sys, tempfile

page = sys.argv[1] if len(sys.argv) > 1 else sys.exit(__doc__)
if os.path.isdir(page): page = os.path.join(page, 'index.html')
if not os.path.isfile(page): sys.exit('no page at ' + page)
log = open(sys.argv[2], encoding='utf-8', errors='replace').read() if len(sys.argv) > 2 and os.path.isfile(sys.argv[2]) else ''

want_caps = 0
m = re.search(r'captions - .*? on (\d+) photos', log)
if m: want_caps = int(m.group(1))

JS = r'''
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const out=[];
for(const w of [1440,1024,768,641,390]){
 const c=await b.newContext({viewport:{width:w,height:1000}});
 await c.route(/^https?:/,r=>r.abort());
 const p=await c.newPage();const errs=[];
 p.on('pageerror',e=>errs.push(String(e.message).slice(0,120)));
 await p.goto('file://'+process.argv[2],{waitUntil:'load'});
 await p.waitForTimeout(2600);
 await p.evaluate(async()=>{for(const i of document.querySelectorAll('img')) i.loading='eager';
   window.scrollTo(0,document.body.scrollHeight); await new Promise(r=>setTimeout(r,1200)); window.scrollTo(0,0);});
 await p.waitForTimeout(1200);
 if(w===1440||w===390) await p.screenshot({path:process.argv[3]+'/page-'+w+'.png',fullPage:true});
 const r=await p.evaluate(()=>{
  const rows=[];
  document.querySelectorAll('main .mm-row, main .photo-row, main .mm-imgs').forEach(row=>{
   const rr=row.getBoundingClientRect(); if(rr.width<2) return;        // the phone swipe copy
   const ims=[...row.querySelectorAll('img')].map(i=>{const b=i.getBoundingClientRect();
     return {name:i.getAttribute('data-name')||(i.getAttribute('src')||'').split('/').pop(),
             w:Math.round(b.width),h:Math.round(b.height),right:Math.round(b.right)};}).filter(i=>i.w>0);
   if(ims.length) rows.push({w:Math.round(rr.width),right:Math.round(rr.right),
                             beside:!!row.closest('.mm-float'),
                             swipe:row.scrollWidth>row.clientWidth+1,ims});
  });
  const foot=document.querySelector('.site-foot .site-foot-in span');
  return {scrollW:document.documentElement.scrollWidth,clientW:document.documentElement.clientWidth,
          rows,caps:[...document.querySelectorAll('figcaption')].map(f=>f.textContent.trim()).filter(Boolean),
          hero:!!document.querySelector('.hero'),panel:!!document.getElementById('p-curriculum'),
          foot:foot?foot.textContent.trim():null};
 });
 r.width=w; r.errs=errs; out.push(r);
 await c.close();
}
console.log(JSON.stringify(out));await b.close();})();
'''
js = tempfile.NamedTemporaryFile('w', suffix='.js', delete=False); js.write(JS); js.close()
shots = '/home/claude/preview-check'
os.makedirs(shots, exist_ok=True)
r = subprocess.run(['node', js.name, os.path.abspath(page), shots], capture_output=True, text=True, timeout=1800)
os.unlink(js.name)
if r.returncode: sys.exit('the page could not be opened:\n' + r.stdout + r.stderr)
data = json.loads(r.stdout.strip().splitlines()[-1])

faults = []
for d in data:
    w = d['width']
    for e in d['errs']: faults.append(f'{w}: script error - {e}')
    if d['scrollW'] > d['clientW'] + 1: faults.append(f'{w}: the page scrolls sideways ({d["scrollW"]} wide on a {d["clientW"]} screen)')
    if not d['hero']: faults.append(f'{w}: no hero')
    if not d['panel']: faults.append(f'{w}: no menu panel')
    if d['foot'] != '\u00a9 2026 Montessori Mentor': faults.append(f'{w}: the footer reads "{d["foot"]}"')
    for row in d['rows']:
        # her figures are for computers (831 and wider). From 641 to 830 the template sets 180 (31 Oct 2026),
        # and on phones the images fill the swipe row.
        ims = row['ims']
        lim = (120 if row['beside'] else 150) if w >= 831 else 180 if w >= 641 else None
        for i in ims:
            # a swipe row on phones is meant to run past its edge (16 Oct 2026); the page itself must still not scroll sideways
            if not row['swipe'] and i['right'] > row['right'] + 1: faults.append(f'{w}: {i["name"]} stands {i["right"] - row["right"]} past the right edge of its row')
            if not row['swipe'] and i['w'] > row['w'] + 1: faults.append(f'{w}: {i["name"]} is {i["w"]} wide in a column of {row["w"]}')
            if lim and i['h'] > lim + 1: faults.append(f'{w}: {i["name"]} is {i["h"]} high ({"beside text" if row["beside"] else "in a row"}, at most {lim})')
        if len(ims) > 1:
            hs = {i['h'] for i in ims}
            if max(hs) - min(hs) > 1: faults.append(f'{w}: a row\'s images are not all the same height ({sorted(hs)}): ' + ', '.join(i['name'] for i in ims))
            ws = [i['w'] for i in ims]
            if min(ws) and max(ws) > 3 * min(ws):
                big = max(ims, key=lambda i: i['w'])
                faults.append(f'{w}: {big["name"]} is {big["w"]} wide, more than three times the smallest in its row ({min(ws)})')
    if want_caps and len(d['caps']) != want_caps:
        faults.append(f'{w}: {len(d["caps"])} captions on the page, the build placed {want_caps}')

# Her own words for one page override a height figure (22 Dec 2026: "make them each 250 high" on English Resources 2). The file
# workspace/tools/allowed/<page folder>-preview.txt holds lines "beside-height <n> | her words"; only that height is then accepted
# for images beside text on that page. Nothing else is relaxed.
_al = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'allowed', os.path.basename(os.path.dirname(os.path.abspath(page))) + '-preview.txt')
_bh = set()
if os.path.exists(_al):
    for _l in open(_al, encoding='utf-8'):
        _m = re.match(r'\s*beside-height\s+(\d+)\s*\|\s*\S', _l)
        if _m: _bh.add(int(_m.group(1)))
        _r = re.match(r'\s*beside-height-range\s+(\d+)-(\d+)\s*\|\s*\S', _l)
        if _r: _bh.update(range(int(_r.group(1)), int(_r.group(2)) + 1))
if _bh:
    faults = [f for f in faults if not (re.search(r' is (\d+) high \(beside text, at most \d+\)$', f) and int(re.search(r' is (\d+) high', f).group(1)) in _bh)]
    print('  her heights for images beside text on this page: %d-%d (%s)' % (min(_bh), max(_bh), _al))
# 26 Dec 2026 (The Montessori Materials Resources): a line "row-wide <image file> | source" names one image that his own Word file sets
# more than three times as wide as the smallest in its row (the museum's long label). Only that image, only this test; that the row
# stays inside the page, the shared height and every other test still hold.
if os.path.exists(_al):
    for _l in open(_al, encoding='utf-8'):
        _m = re.match(r'\s*row-wide\s+(\S+)\s*\|\s*\S', _l)
        if _m:
            faults = [f for f in faults if not re.search(r': ' + re.escape(_m.group(1)) + r' is \d+ wide, more than three times', f)]
            print('  wide image in a row, as his Word file: %s (%s)' % (_m.group(1), _al))
seen, keep = set(), []
for f in faults:
    k = re.sub(r'^\d+: ', '', f)
    if k not in seen: seen.add(k); keep.append(f)
print(f'Preview check {page}: 5 widths, {sum(len(d["rows"]) for d in data)} rows read, {len(data[0]["caps"])} captions.')
for f in keep: print('  FAULT ' + f)
for f in sorted(os.listdir(shots)):
    if f.startswith('page-'): print('  LOOK AT ' + os.path.join(shots, f))
print('The page is not sent until those pictures have been opened and looked at.')
# 21 Dec 2026 (owner 18:28: "all resources page should follow the resources template"; 18:31 "why don't you check?"): a page built
# from the Resources template may not carry the Essay pages' one spacing rule.
_html = open(page, encoding='utf-8').read()
# 24 Dec 2026: told apart by mm-res-2nov-i, which only the Resources template has (the Essay template also holds mm-res-extra-js, so an essay page was refused by mistake)
if 'id="mm-res-2nov-i"' in _html and 'id="mm-one-spacing"' in _html:
    keep.append('a Resources page carries the essay spacing rule (mm-one-spacing): Resources pages follow the Resources template')
    print('  FAULT ' + keep[-1])
# 21 Dec 2026 (owner, after Resources 2 went to her half looked at: "why the fuck do i have to fucking ask you again and again to
# fucking check it"): measuring is not looking. The whole page at 1440 and 390 is cut into numbered pieces, and the check passes
# only once looked.txt names every piece, each with a line on what it shows, and the page has not changed since the pieces were cut.
import hashlib, json
from PIL import Image
pdir = os.path.join(shots, 'pieces'); os.makedirs(pdir, exist_ok=True)
for f in os.listdir(pdir): os.remove(os.path.join(pdir, f))
pieces = []
for wdt, step, scale in ((1440, 2400, 0.5), (390, 3300, 2 / 3)):
    im = Image.open(os.path.join(shots, 'page-%d.png' % wdt)); W, H = im.size
    for k, y in enumerate(range(0, H, step)):
        c = im.crop((0, y, W, min(H, y + step))); c = c.resize((int(c.width * scale), int(c.height * scale)))
        nm = '%d-%02d.png' % (wdt, k + 1); c.save(os.path.join(pdir, nm)); pieces.append(nm)
pg_sha = hashlib.sha256(open(page, 'rb').read()).hexdigest()
json.dump({'page': page, 'sha256': pg_sha, 'pieces': pieces}, open(os.path.join(pdir, 'manifest.json'), 'w'), indent=1)
looked = os.path.join(pdir, 'looked.txt')
if keep:
    print(f'PREVIEW CHECK FAILED ({len(keep)})'); sys.exit(1)
print('Measured: no faults. Now open every piece and write ' + looked + ':')
print('  one line per piece - "<piece name>: <what it shows, top to bottom, and any fault seen>" - then run:')
print('  python3 ' + os.path.abspath(__file__).replace('preview_check.py', 'preview_looked.py') + ' ' + page)
for nm in pieces: print('  OPEN ' + os.path.join(pdir, nm))
print('PREVIEW CHECK NOT YET PASSED - the pieces have not been looked at')
sys.exit(2)
