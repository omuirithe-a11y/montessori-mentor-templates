#!/usr/bin/env python3
"""plan_gate.py PAGE new|check|count|report   (2 Jan 2027, 15:51, his "yes" to: a check that refuses to build until the plan and his answers
are recorded, and refuses a third build unless the reason is written down)
build_page.py runs it for every page that is not in records/plans/OLD-PAGES.txt (finished or started before this check).
  new     writes records/plans/PAGE.txt, empty, to be filled in
  check   PLAN OK, or STOPPED with everything that is missing. Also stops the 3rd and every later build without a BUILD line for it.
  count   (build_page.py) writes down one more build
  report  the line that goes to him with the first link: how many builds, and why
Lines of PAGE.txt, parts divided by | :
  READ | file | what in it matters for this page          one for every file in MUST, and one for the record of the newest finished page
  TEMPLATE | essay, resources or education | why
  SECTIONS | the order of the sections, from the PDF
  LINKS | how many, and which are dead or doubtful
  CHILDREN | yes or no | which images
  NOT COVERED | what in the PDF the template doesn't cover | the rule, his words or the earlier page that settles it, or ASKED      (or: NOT COVERED | NONE | how that was checked)
  PLAN SHOWN | time | the plan went to him in the chat
  QUESTION | the question | his answer, word for word | time                                     (or: QUESTION | NONE | why the files answer everything)
  GO | his words to start building | time
  BUILD 3 | why a third build is needed, and why it couldn't be put in build 2                     (then BUILD 4 and so on)
Only his own words of this chat go into QUESTION and GO. Silence, or a yes for another page, is not an answer."""
import sys, os, re, json, time
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); D = os.path.join(R, 'records', 'plans')
MUST = ['START-HERE.md', 'preferences.md', 'to-do.md', 'site-facts.md', 'play-plan.md or education-plan.md', 'BLUR-METHOD-26-oct.md', 'numbers.txt',
        'preview_gate.py', 'check_pages.py', 'check_numbers.py', 'row_space.py', 'word_check.py', 'own_numbers.py', 'AGENTS-BRIEF.md', 'EDITS record']
TM = r'\b\d{1,2}:\d{2}\b'
def old(p):
    f = os.path.join(D, 'OLD-PAGES.txt'); return os.path.exists(f) and p in open(f).read().split()
def builds(p):
    f = os.path.join(D, p + '-builds.json'); return json.load(open(f)) if os.path.exists(f) else []
def lines(p):
    f = os.path.join(D, p + '.txt')
    return [[x.strip() for x in l.split('|')] for l in open(f, encoding='utf-8') if '|' in l and not l.startswith('#')] if os.path.exists(f) else None
def check(p):
    L = lines(p); bad = []
    if L is None: return ['there is no plan: python3 tools/plan_gate.py %s new, fill it in, show it to him' % p]
    get = lambda k: [q[1:] for q in L if q[0] == k]
    full = lambda q, n, size=3: len(q) >= n and all(len(x) >= size for x in q[:n])
    for m in MUST:
        if not any(len(q) > 1 and q[0] == m and len(q[1]) >= 20 for q in get('READ')): bad.append('READ: nothing noted from ' + m)
    if not any(len(q) > 1 and q[0].lower() in ('essay', 'resources', 'education') and len(q[1]) >= 10 for q in get('TEMPLATE')): bad.append('TEMPLATE: which, and why')
    for k in ('SECTIONS', 'LINKS'):
        if not any(full(q, 1, 10) for q in get(k)): bad.append(k + ': empty')
    if not any(len(q) > 1 and q[0].lower() in ('yes', 'no') and len(q[1]) >= 5 for q in get('CHILDREN')): bad.append('CHILDREN: yes or no, and which images')
    nc = get('NOT COVERED')
    if not nc: bad.append('NOT COVERED: empty (or NONE, with how that was checked)')
    for q in nc:
        if len(q) < 2 or len(q[1]) < 5: bad.append('NOT COVERED: no source for: ' + (q[0] if q else '')[:60])
    if not any(q and re.search(TM, q[0]) for q in get('PLAN SHOWN')): bad.append('PLAN SHOWN: he has not seen the plan (time)')
    qs = get('QUESTION')
    if not qs: bad.append('QUESTION: none recorded (or NONE, with why the files answer everything)')
    for q in qs:
        if q and q[0] == 'NONE':
            if len(q) < 2 or len(q[1]) < 20: bad.append('QUESTION: NONE needs its reason')
        elif len(q) < 3 or not q[1] or not re.search(TM, q[2]): bad.append('QUESTION: not answered yet: ' + (q[0] if q else '')[:80])
    if any(len(q) > 1 and q[1] == 'ASKED' for q in nc) and not any(q and q[0] != 'NONE' for q in qs): bad.append('NOT COVERED says ASKED, but there is no QUESTION')
    if not any(len(q) > 1 and q[0] and re.search(TM, q[1]) for q in get('GO')): bad.append('GO: his words to start building, with the time')
    if not os.path.exists(os.path.join(R, 'records', 'starts', p + '.ok')): bad.append('no START OK: python3 tools/start_check.py %s --children yes|no' % p)
    n = len(builds(p)) + 1
    if n >= 3 and not any(full(q, 1, 30) for q in get('BUILD %d' % n)): bad.append('this would be build %d: write why in a line "BUILD %d | ..." (a small change is made in the built page, not by building again)' % (n, n))
    return bad
def main():
    p, what = sys.argv[1], sys.argv[2]; f = os.path.join(D, p + '.txt')
    if what == 'new':
        if os.path.exists(f): sys.exit('there is a plan already: ' + f)
        open(f, 'w', encoding='utf-8').write('# plan of %s (tools/plan_gate.py explains each line)\n' % p + ''.join('READ | %s | \n' % m for m in MUST) + 'TEMPLATE |  | \nSECTIONS | \nLINKS | \nCHILDREN |  | \nNOT COVERED |  | \nPLAN SHOWN | \nQUESTION |  |  | \nGO |  | \n'); print('fill in ' + f); return
    if what == 'report':
        b = builds(p); print('TELL HIM: built %d time%s.' % (len(b), '' if len(b) == 1 else 's')); [print('  ' + ' | '.join(q)) for q in (lines(p) or []) if re.match(r'BUILD \d', q[0])]; return
    if old(p): print('PLAN OK (a page from before this check)'); return
    if what == 'count':
        b = builds(p); b.append([time.strftime('%Y-%m-%d %H:%M'), os.path.abspath(sys.argv[3]) if len(sys.argv) > 3 else '']); json.dump(b, open(os.path.join(D, p + '-builds.json'), 'w')); print('build %d of %s' % (len(b), p)); return
    bad = check(p); [print('  ' + x) for x in bad]
    print('PLAN STOPPED: %d missing' % len(bad) if bad else 'PLAN OK'); sys.exit(1 if bad else 0)
if __name__ == '__main__': main()
