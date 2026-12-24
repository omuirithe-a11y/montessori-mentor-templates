"""word_check.py <page index.html> <Word PDF> (23 Dec 2026, owner 21:06 "many mistakes on this page. you didn't check it properly",
21:07 "address this recurring issue so it doesn't recur").
The preview check looked at the page alone: overlaps, widths, image sizes. It never held the page against his Word file, so text,
headings, images, lines and order that differ from Word reached him. This cuts every page of his Word PDF next to the stretch of the
built page (1440) that holds the same text, into /home/claude/preview-check/word/. preview_looked.py now refuses PREVIEW CHECK PASSED
until word/looked.txt has one line per Word page: "wNN.png: <what differs from Word on that page, or 'same as Word'>"."""
import sys, os, json, hashlib, io, re, subprocess
page, pdf = sys.argv[1], sys.argv[2]
if os.path.isdir(page): page = os.path.join(page, 'index.html')
import fitz
from PIL import Image
out = '/home/claude/preview-check/word'; os.makedirs(out, exist_ok=True)
for f in os.listdir(out): os.remove(os.path.join(out, f))
doc = fitz.open(pdf)
# where each Word page's first and last words sit on the built page (1440)
from playwright.sync_api import sync_playwright
heads = []
for p in doc:
    words = re.findall(r"[A-Za-z]{4,}", p.get_text())
    heads.append((' '.join(words[:6]), ' '.join(words[-6:])))
with sync_playwright() as pw:
    b = pw.chromium.launch(); pg = b.new_page(viewport={'width': 1440, 'height': 900}); pg.goto('file://' + os.path.abspath(page))
    H = pg.evaluate('document.body.scrollHeight')
    for y in range(0, H, 800): pg.evaluate(f'scrollTo(0,{y})'); pg.wait_for_timeout(50)
    pg.evaluate('scrollTo(0,0)'); pg.wait_for_timeout(5000)
    shot = os.path.join(out, '_page.png'); pg.screenshot(path=shot, full_page=True)
    blocks = pg.evaluate("""()=>[...document.querySelectorAll('main p, main h2, main h3, main li, main div.res-item, main div.res-entry > *')].map(e=>[e.getBoundingClientRect().top+scrollY,e.getBoundingClientRect().bottom+scrollY,e.textContent])""")
    def norm(t): return ' '.join(re.findall(r"[a-z]{4,}", t.lower().replace('’', "'")))
    nb = [(a, z, norm(t)) for a, z, t in blocks]
    def where(words, last=False, after=0):
        key = ' '.join(norm(words).split()[:3] if not last else norm(words).split()[-3:])
        hits = [(a, z) for a, z, t in nb if key and key in t and a >= after - 5]
        return (hits[0][1] if last else hits[0][0]) if hits else None
    pos = []; prev = 0
    for h0, h1 in heads:
        a = where(h0, after=prev); z = where(h1, last=True, after=a or prev)
        pos.append([a, z]); prev = a or prev
    b.close()

full = Image.open(shot); names = []
for i, p in enumerate(doc):
    wim = Image.open(io.BytesIO(p.get_pixmap(dpi=90).tobytes('png'))).convert('RGB')
    a, z = pos[i]
    prev_end = max([x[1] or 0 for x in pos[:i]] + [0])
    a = a if a is not None else prev_end
    z = z if z is not None else a + 1800
    top, bot = max(0, int(a) - 120), min(full.height, int(max(z, a)) + 260)
    if bot - top < 400: bot = min(full.height, top + 1400)
    sl = full.crop((0, top, 1440, bot)).convert('RGB'); sl = sl.resize((wim.width * 1440 // 1100, int(sl.height * (wim.width * 1440 // 1100) / 1440)))
    sheet = Image.new('RGB', (wim.width + sl.width + 20, max(wim.height, sl.height)), 'black')
    sheet.paste(wim, (0, 0)); sheet.paste(sl, (wim.width + 20, 0))
    nm = 'w%02d.png' % (i + 1); sheet.save(os.path.join(out, nm)); names.append(nm)
json.dump({'page': os.path.abspath(page), 'sha256': hashlib.sha256(open(page, 'rb').read()).hexdigest(), 'pdf': os.path.abspath(pdf), 'sheets': names},
          open(os.path.join(out, 'manifest.json'), 'w'), indent=1)
for n in names: print('  OPEN ' + os.path.join(out, n))
print('Now write /home/claude/preview-check/word/looked.txt: one line per sheet, "wNN.png: <every difference from Word: text, heading, colour, image, line, order - or same as Word>".')
print('WORD CHECK NOT YET PASSED - the sheets have not been looked at')
