#!/usr/bin/env python3
"""preview_gate.py PAGE BUILD_DIR   (28 Dec 2026, owner 13:00 "go") - THE ONE CHECK OF A PAGE, on the preview, on every version of it.
Only four things stop a page: a missing image, covered text, cut-off text or images, a dead link. Everything else is a small fault: it is
listed (records/small-faults/PAGE.txt), stops nothing, and is fixed in the template between pages, never while his page is waiting.
The whole page is looked at at 1440, 1024, 768, 641 and 390 each time, because an edit in one place can move things in another.
Links: a dead link is one whose page is gone (404, 410, or no such site), twice, and not confirmed by hand in tools/allowed/PAGE-links.txt.
A site that refuses, limits or does not answer is a small fault: test it again when the page is live. Results are kept in records/links/PAGE.json; only new
links are tested, and those that did not answer. Speed is tested once, and again only when the images or scripts change; it never stops a page.
A pass writes BUILD_DIR/preview-gate.ok for exactly this index.html; tools/make_upload.py refuses a page without it. Options: --no-speed"""
import sys, os, re, json, html, time, hashlib, subprocess, zipfile
from concurrent.futures import ProcessPoolExecutor, ThreadPoolExecutor
T = os.path.dirname(os.path.abspath(__file__)); R = os.path.dirname(T)
page, bd = sys.argv[1], os.path.abspath(sys.argv[2]); pv = os.path.join(bd, 'preview'); idx = os.path.join(pv, 'index.html')
COVER = re.search(r'^J="""(.*?)"""', open(os.path.join(T, 'check_pages.py'), encoding='utf-8').read(), re.S | re.M).group(1)
CUT = """()=>{const W=document.documentElement.clientWidth,o=[],M=document.querySelector('main');
const sw=e=>{for(let a=e;a&&a!==document.body;a=a.parentElement)if(/auto|scroll/.test(getComputedStyle(a).overflowX))return true;return false};
const box=e=>{for(let a=e;a&&a!==M;a=a.parentElement){const c=getComputedStyle(a);if(c.overflowY==='hidden'||c.overflowX==='hidden')return a}return null};
const w=document.createTreeWalker(M,4),r=document.createRange();let n;while(n=w.nextNode()){const p=n.parentElement;if(!n.data.trim()||p.closest('script,style,.mm-dots,details:not([open])'))continue;const c=getComputedStyle(p);if(c.visibility==='hidden'||c.fontSize==='0px')continue;r.selectNodeContents(n);const b=box(p),z=b&&b.getBoundingClientRect();
for(const q of r.getClientRects()){if(q.width<2)continue;const t=n.data.trim().slice(0,40);if(!sw(p)&&(q.left<-2||q.right>W+2))o.push('text runs off the page: '+t);else if(z&&z.height>4&&!sw(p)&&(q.right>z.right+3||q.left<z.left-3||q.top+q.height/2>z.bottom||q.top+q.height/2<z.top))o.push('text cut off: '+t)}}
M.querySelectorAll('.pim').forEach(e=>{const q=e.getBoundingClientRect();if(q.width>4&&!sw(e)&&(q.left<-2||q.right>W+2))o.push('image runs off the page: '+((e.querySelector('img')||{}).getAttribute?.('src')||'').slice(-14))});return [...new Set(o)]}"""
def look(w):
    from playwright.sync_api import sync_playwright
    stop, small = [], []
    with sync_playwright() as p:
        b = p.chromium.launch(); g = b.new_page(viewport={'width': w, 'height': 1000}); g.goto('file://' + idx, wait_until='domcontentloaded')
        g.evaluate("document.querySelectorAll('img').forEach(i=>i.loading='eager')"); g.wait_for_timeout(9000)
        M = "document.querySelector('main').getBoundingClientRect().height"; h0 = g.evaluate(M)
        for y in range(0, int(h0) + 2000, 900): g.evaluate("y=>scrollTo({top:y,behavior:'instant'})", y); g.wait_for_timeout(40)
        g.wait_for_timeout(1500); h1 = g.evaluate(M); g.evaluate('scrollTo(0,0)')
        if abs(h1 - h0) > 0.5: small.append('%d: the page is %.0f px longer or shorter after scrolling' % (w, abs(h1 - h0)))
        for x in g.evaluate(COVER): (stop if re.match('TEXT on|IMAGES', x) else small).append('%d: %s' % (w, x))
        for x in g.evaluate(CUT): stop.append('%d: %s' % (w, x))
        for s in g.evaluate("[...document.querySelectorAll('img')].filter(i=>i.getAttribute('src')&&!i.naturalWidth).map(i=>i.getAttribute('src'))"): stop.append('%d: missing image %s' % (w, s))
        sc = g.evaluate('document.documentElement.scrollWidth')
        if sc > w: stop.append('%d: the page scrolls sideways (%d)' % (w, sc))
        b.close()
    return stop, small
UA = 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36'
def code(u):
    try: r = subprocess.run(['curl', '-s', '-L', '-m', '20', '-A', UA, '-o', '/dev/null', '-w', '%{http_code}', u], capture_output=True, text=True, timeout=30); return (r.stdout or '000') + ('x' if r.returncode == 6 else '')
    except Exception: return '000'
def link(u):
    c = code(u)
    if c[0] not in '23': time.sleep(6); c = code(u)
    return u, c
def main():
    t0 = time.time(); src = open(idx, encoding='utf-8', newline='').read(); sha = hashlib.sha256(src.encode()).hexdigest(); stop, small = [], []
    m = src[src.find('<main'):src.find('</main>')]
    for f in sorted(set(re.findall(r'(?<![A-Za-z0-9/.])images/[A-Za-z0-9_.-]+', src))):
        if not os.path.exists(os.path.join(pv, f)): stop.append('missing image ' + f)
    lf = os.path.join(R, 'records', 'links', page + '.json'); L = json.load(open(lf)) if os.path.exists(lf) else {}
    af = os.path.join(T, 'allowed', page + '-links.txt'); hand = {l.split(' | ')[0].strip() for l in open(af, encoding='utf-8') if ' | ' in l and l[0] != '#'} if os.path.exists(af) else set()
    U = sorted(set(html.unescape(u) for u in re.findall(r'href="((?:https?|file)://[^"]*)"', m)))
    todo = [u for u in U if u not in hand and L.get(u, '0')[0] not in '23' and u.startswith('http')]
    import multiprocessing as mp   # 'spawn': the browser processes never share the link threads (a fork hung on the first run, 28 Dec 13:02)
    px = ProcessPoolExecutor(2, mp_context=mp.get_context('spawn')); lx = ThreadPoolExecutor(8)
    lr = [lx.submit(link, u) for u in todo]
    for w, j in [(w, px.submit(look, w)) for w in (1440, 1024, 768, 641, 390)]:
        try: a, b = j.result(timeout=300); stop += a; small += b
        except Exception as e: stop.append('%d: the check itself did not finish (%s): run it again' % (w, type(e).__name__))
    end = time.time() + 120   # links never hold a page up: what has not answered by then is listed
    for u, j in zip(todo, lr):
        try: L[u] = j.result(timeout=max(1, end - time.time()))[1]
        except Exception: L[u] = '000'
    px.shutdown(wait=False, cancel_futures=True); lx.shutdown(wait=False, cancel_futures=True)
    for u in U:
        c = '200' if u in hand else L.get(u, '000')
        if u.startswith('file:') or c[:3] in ('404', '410') or c.endswith('x'): stop.append('dead link (%s) %s' % (c, u))
        elif c[0] not in '23': small.append('link did not answer (%s), test it when the page is live: %s' % (c, u))
    # 2 Jan 2027: every number of his, and dividers equally thick at every zoom; until then these two checks had to be remembered, and were not (46 above quotations; lines of 1 and 2)
    import tempfile; td = tempfile.mkdtemp(); lk = os.path.join(td, page); os.symlink(os.path.abspath(pv), lk)
    if '--old-page' not in sys.argv:   # --old-page: a finished page built before 2 Jan
        runs = [(['check_numbers.py', lk], 'NUMBERS OK')] + [(['line_thickness.py', lk, z], 'LINES OK') for z in ('.75', '.9', '1.1', '1.25')]
        def run(a):
            try: return subprocess.run([sys.executable, os.path.join(T, a[0])] + a[1:], capture_output=True, text=True, timeout=200).stdout.strip().split('\n')
            except Exception: return ['']
        with ThreadPoolExecutor(5) as ex: res = list(ex.map(lambda q: run(q[0]), runs))
        for (a, good), r in zip(runs, res):
            if r[-1].strip() != good: stop += [a[0] + ': ' + x.strip()[:200] for x in r if 'FAULT' in x and not x.startswith('LINES')] or [a[0] + ' did not finish: run it again']
    json.dump({u: L[u] for u in U if u in L}, open(lf, 'w'), indent=0)
    ok = os.path.join(bd, 'preview-gate.ok')
    if os.path.exists(ok): os.remove(ok)
    sf = os.path.join(R, 'records', 'small-faults', page + '.txt')
    def write(): open(sf, 'w', encoding='utf-8').write('# %s, %s: small faults, they stop nothing; fix in the template between pages\n' % (page, os.path.basename(bd)) + ''.join(x + '\n' for x in small))
    write()
    for x in stop: print('STOP  ' + x)
    for x in small[:12]: print('small ' + x[:170])
    if len(small) > 12: print('small ... %d more in %s' % (len(small) - 12, sf))
    print('%d links (%d tested now), %d s' % (len(U), len(todo), time.time() - t0))
    if stop: print('PREVIEW STOPPED: %d' % len(stop)); sys.exit(1)
    open(ok, 'w').write(sha + '\n'); print('PREVIEW PASSED ' + sha[:8], flush=True)
    if '--no-speed' in sys.argv: return
    key = hashlib.sha256(''.join(re.findall(r'<script.*?</script>', src, re.S) + sorted(set(re.findall(r'images/[A-Za-z0-9_.-]+', src)))).encode()).hexdigest()
    kf = os.path.join(R, 'records', 'small-faults', page + '.speed'); zp = os.path.join(bd, page + '.zip')
    if os.path.exists(kf) and open(kf).read().split()[0] == key: print('speed: already tested, images and scripts unchanged'); return
    G = '/home/claude/montessori-mentor-templates/handover-2026-10-29-evening/tools-v5-fixA/speed_check.py'
    r = subprocess.run(['python3', '-I', G, zp, '1440,390'], capture_output=True, text=True).stdout.strip(); open(kf, 'w').write(key + '\n' + r + '\n')
    if 'SPEED OK' not in r: small.append('speed: ' + r.replace('\n', ' ')[:300]); write()
    print('speed: ' + r.split('\n')[-1])
if __name__ == '__main__': main()
