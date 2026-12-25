"""link_gate.py <upload zip> <allowed links file> - every link on the page is tested before the owner sees the page.
23 Dec 2026, owner 14:56 "Make changes so that this stops happening" (a link check was put to him and waited hours, when
WebFetch answered it in seconds; his rule 14:54: "If a link doesn't work find one that does").

Each http(s) link in the page is fetched from the shell (curl, browser user agent, 4 at a time). A link passes when it answers
2xx/3xx. Any other link FAILS the gate unless the allowed file has a line for that exact address:
    <url> | <how it was confirmed, by the worker, with a tool: e.g. "cloud browser 24 Dec: title Le bureau typographique | BnF Essentiels">
    24 Dec 2026: never confirmed with WebFetch - it asks the owner for approval each time ("This has to fucking stop"); such a line does not count.
A dead link is never put to the owner: the worker finds a working link for the same thing, puts it on the page, and the
gate passes on the next run. Last line: LINKS OK (...) or LINKS NOT OK (...), read by send_gate_res.sh."""
import sys, re, zipfile, subprocess, concurrent.futures as cf, html

zp, allowed = sys.argv[1], sys.argv[2]
z = zipfile.ZipFile(zp)
idx = [n for n in z.namelist() if n.endswith('/index.html')][0]
page = z.read(idx).decode('utf-8', 'replace')
main = page[page.find('<main'):page.find('</main>')] if '<main' in page else page
urls = sorted(set(html.unescape(u) for u in re.findall(r'href="(https?://[^"#]+[^"]*)"', main)))
ok_by_hand = {}
try:
    for line in open(allowed, encoding='utf-8'):
        if line.strip() and not line.startswith('#') and ' | ' in line:
            u, how = line.rstrip('\n').split(' | ', 1)
            if re.search(r'web ?fetch', how, re.I) and '23 Dec' not in how: print('NOT ACCEPTED (confirmed with WebFetch, which asks the owner for approval): ' + u); continue
            ok_by_hand[u.strip()] = how.strip()
except FileNotFoundError:
    pass
UA = 'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124 Safari/537.36'
def test(u):   # 24 Dec 2026: a 429 (site rate limit) is retried twice, 8 s apart, before it counts as a failure
    for _ in range(3):
        u2, code = test1(u)
        if code not in ('429', '000'): return u2, code   # 25 Dec 2026: no answer at all (000) is retried too; working sites failed by turns
        __import__('time').sleep(8)
    return u2, code
def test1(u):
    try:
        r = subprocess.run(['curl', '-s', '-L', '-m', '25', '-A', UA, '-o', '/dev/null', '-w', '%{http_code} %{url_effective}', u],
                           capture_output=True, text=True, timeout=40)
        code = r.stdout.split(' ')[0] if r.stdout else '000'
    except Exception:
        code = '000'
    return u, code
bad = []
with cf.ThreadPoolExecutor(4) as ex:
    for u, code in ex.map(test, urls):
        good = code[:1] in '23' and code != '000'
        if good: print('OK   %s %s' % (code, u))
        elif u in ok_by_hand: print('OK*  %s %s  (confirmed by the worker: %s)' % (code, u, ok_by_hand[u]))
        else: print('FAIL %s %s' % (code, u)); bad.append(u)
if bad:
    print('Each failed link: check it yourself with a browser run in the workspace, the Internet Archive or WebSearch - never WebFetch, it asks the owner for approval. If it works, add "<url> | <how confirmed>" to '
          + allowed + '. If it is dead, find a working link for the same thing and put it on the page. Never ask the owner.')
print('LINKS OK (%d links, %d confirmed by hand)' % (len(urls), sum(1 for u in urls if u in ok_by_hand)) if not bad
      else 'LINKS NOT OK (%d of %d links unresolved)' % (len(bad), len(urls)))
