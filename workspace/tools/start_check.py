#!/usr/bin/env python3
"""start_check.py PAGE [--children yes|no]   (30 Dec 2026, owner 18:49: a question that can stop a page is asked in the first few minutes, always)
Run BEFORE any work on a page. It prints every permission that is still missing and ends ASK HIM NOW (nothing else is started) or START OK.
A permission counts only for the page it was given for: a yes for another page is never written down here.
tools/blur/page.py new refuses a page that has no START OK (records/starts/PAGE.ok)."""
import sys, os, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); page = sys.argv[1]; kids = sys.argv[sys.argv.index('--children') + 1] if '--children' in sys.argv else None
if kids not in ('yes', 'no'): sys.exit('Say whether the page has images of children: --children yes|no (look at the PDF first)')
# 2 Jan 2027 (owner 05:03: a rule in the project files doesn't help if it isn't checked): his settled answers are printed here, at the start of every page
SETTLED = ['HIS WORDS, 2 Jan 2027, 18:55: "add to the rules: photos take by me or of clazsses I\'ve worked in or contaijing me ned to be blurred"',
           'HIS WORDS, 27 Dec 2026, 23:12: "no faces to be blurred in any page in the education section."', 'HIS WORDS, 29 Dec 2026, 08:30, Education: "I\'ve decided not to include any table of contents"',
           'HIS WORDS, 25 Oct 2026, 23:26, on a faces sheet: "all adults", under "No Blurring"', 'HIS WORDS, 2 Jan 2027, 05:01, asked whether three book covers on 2.4.2 could stay as they are: "Unnecessary question"',
           'HIS WORDS, 28 Dec 2026, 19:01, on 7.9 Séguin: "[...] do not ask about quotations again"', 'HIS WORDS, 27 Oct 2026: "correct all typos on every page. do not ask about this again"; 23 Dec 2026, dead links: "If a link doesn\'t work find one that does. Simple at that!"']
print('ALREADY SETTLED - never ask about these. Each line says whose words it is:'); [print(' - ' + x) for x in SETTLED]
print('NOT SETTLED BY HIM: whose faces are blurred in other images with children. BLUR-METHOD-26-oct.md, items 7 and 8, is Claude\'s wording: never call it his rule.')
nb = os.path.join(R, 'pages', page + '-noblur.json')
def noblur():   # 2 Jan 2027: counts only for this page, with his words and their time, and the Word file it was given for named; build_page.py compares that file's fingerprint
    try: r = json.load(open(nb, encoding='utf-8'))
    except Exception: return False
    return r.get('page') == page and bool(str(r.get('words', '')).strip() and str(r.get('said', '')).strip()) and len(str(r.get('docx_sha256', ''))) == 64
if noblur(): print(' - This page: no faces are blurred, recorded in ' + nb)
ask = []; os.makedirs(os.path.join(R, 'records', 'starts'), exist_ok=True); ok = os.path.join(R, 'records', 'starts', page + '.ok')
if kids == 'yes' and not noblur():   # 2 Jan 2027: a page with no blurred faces has no blur to approve, so that question is not asked; until now its answer had to be made up
    f = os.path.join(R, 'pages', page + '-faces-preview.json'); r = json.load(open(f)) if os.path.exists(f) else {}
    if not (r.get('page') == page and str(r.get('words', '')).strip() and r.get('said')): ask.append("May I make the preview from the blurred images before you've approved the faces? (his answer, word for word, with its time, goes into pages/%s-faces-preview.json)" % page)
if ask:
    if os.path.exists(ok): os.remove(ok)
    print('ASK HIM NOW, in this order, before any other work:'); [print(' - ' + a) for a in ask]; sys.exit(1)
open(ok, 'w').write('START OK\n'); print('START OK')
