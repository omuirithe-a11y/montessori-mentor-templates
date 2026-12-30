#!/usr/bin/env python3
"""start_check.py PAGE [--children yes|no]   (30 Dec 2026, owner 18:49: a question that can stop a page is asked in the first few minutes, always)
Run BEFORE any work on a page. It prints every permission that is still missing and ends ASK HIM NOW (nothing else is started) or START OK.
A permission counts only for the page it was given for: a yes for another page is never written down here.
tools/blur/page.py new refuses a page that has no START OK (records/starts/PAGE.ok)."""
import sys, os, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); page = sys.argv[1]; kids = sys.argv[sys.argv.index('--children') + 1] if '--children' in sys.argv else None
if kids not in ('yes', 'no'): sys.exit('Say whether the page has images of children: --children yes|no (look at the PDF first)')
ask = []; os.makedirs(os.path.join(R, 'records', 'starts'), exist_ok=True); ok = os.path.join(R, 'records', 'starts', page + '.ok')
if kids == 'yes':
    f = os.path.join(R, 'pages', page + '-faces-preview.json'); r = json.load(open(f)) if os.path.exists(f) else {}
    if not (r.get('page') == page and str(r.get('words', '')).strip() and r.get('said')): ask.append("May I make the preview from the blurred images before you've approved the faces? (his answer, word for word, with its time, goes into pages/%s-faces-preview.json)" % page)
if ask:
    if os.path.exists(ok): os.remove(ok)
    print('ASK HIM NOW, in this order, before any other work:'); [print(' - ' + a) for a in ask]; sys.exit(1)
open(ok, 'w').write('START OK\n'); print('START OK')
