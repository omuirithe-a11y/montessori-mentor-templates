#!/usr/bin/env python3
"""start_check.py PAGE [--children yes|no]   (30 Dec 2026, owner 18:49: a question that can stop a page is asked in the first few minutes, always)
Run BEFORE any work on a page. It prints every permission that is still missing and ends ASK HIM NOW (nothing else is started) or START OK.
A permission counts only for the page it was given for: a yes for another page is never written down here.
tools/blur/page.py new refuses a page that has no START OK (records/starts/PAGE.ok)."""
import sys, os, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); page = sys.argv[1]; kids = sys.argv[sys.argv.index('--children') + 1] if '--children' in sys.argv else None
if kids not in ('yes', 'no'): sys.exit('Say whether the page has images of children: --children yes|no (look at the PDF first)')
# 2 Jan 2027 (owner 05:03: a rule in the project files doesn't help if it isn't checked): his settled answers are printed here, at the start of every page
SETTLED = ['Covers of published books: never blurred ("Unnecessary question", 2 Jan 2027)', 'ALWAYS BLURRED: the children in images he took, of classes he has worked in, or that he is in (2 Jan 2027, 18:55)',
           'Children in the classroom OR ON SCHOOL ACTIVITIES are blurred; a face that cannot be decided is blurred and named on the sheet (BLUR-METHOD-26-oct.md, items 7 and 8)',
           'Adults, blindfolded children, historical or freely-online images, drawings, objects: never blurred (21-25 Oct)',
           'Education pages: no faces blurred, no table of contents (27 and 29 Dec)', 'Quotations: no questions about them (28 Dec)', 'Typos and dead links: correct them, don\'t ask (27 Oct, 23 Dec)']
print('ALREADY SETTLED BY HIM - never ask about these:'); [print(' - ' + x) for x in SETTLED]
nb = os.path.join(R, 'pages', page + '-noblur.json')
if os.path.exists(nb): print(' - This page: blurring is answered, in ' + nb)
ask = []; os.makedirs(os.path.join(R, 'records', 'starts'), exist_ok=True); ok = os.path.join(R, 'records', 'starts', page + '.ok')
if kids == 'yes':
    f = os.path.join(R, 'pages', page + '-faces-preview.json'); r = json.load(open(f)) if os.path.exists(f) else {}
    if not (r.get('page') == page and str(r.get('words', '')).strip() and r.get('said')): ask.append("May I make the preview from the blurred images before you've approved the faces? (his answer, word for word, with its time, goes into pages/%s-faces-preview.json)" % page)
if ask:
    if os.path.exists(ok): os.remove(ok)
    print('ASK HIM NOW, in this order, before any other work:'); [print(' - ' + a) for a in ask]; sys.exit(1)
open(ok, 'w').write('START OK\n'); print('START OK')
