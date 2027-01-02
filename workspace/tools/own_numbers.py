#!/usr/bin/env python3
"""own_numbers.py PAGE - 2 Jan 2027, 14:52-14:53, his words: "you have numbers", "uou have rules", "you ignore all of them".
Every size or space in a page's own settings (pages/PAGE.py: its CSS and its *_COL values) must have a source in pages/PAGE-numbers.txt, one line each:
   number | HIS, TEMPLATE or WORD | where it comes from (his words with their time, the line of numbers.txt, or the measurement in his PDF)
A number without a source stops the build (build_page.py runs this first). Claude never puts a number of its own in a page, not even for a try: if none of the three gives one, ask him.
Only the widths at which a layout changes (inside @media) are not listed. Ends OWN NUMBERS OK or STOPPED."""
import sys, os, re
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
def check(page):
    f = os.path.join(R, 'pages', page + '.py'); s = open(f, encoding='utf-8').read()
    s = re.sub(r'@media[^{]*\{', '', s); s = re.sub(r'/\*.*?\*/', '', s, flags=re.S); s = '\n'.join(re.sub(r"(?<=[',)])\s+#.*$", '', l) for l in s.split('\n') if not l.lstrip().startswith('#'))
    n = set(re.findall(r'-?\d*\.?\d+(?:px|vw|vh|em|rem|%)(?![\w-])', s)) | {g + ' (data-gap)' for g in re.findall(r'data-gap=\\?"(\d+)', s)}
    n = {x for x in n if float(re.match(r'-?[\d.]+', x)[0]) != 0}
    nf = os.path.join(R, 'pages', page + '-numbers.txt'); have = {}
    for l in (open(nf, encoding='utf-8') if os.path.exists(nf) else []):
        q = [x.strip() for x in l.split('|')]
        if len(q) >= 3 and not l.startswith('#') and q[1] in ('HIS', 'TEMPLATE', 'WORD') and len(q[2]) > 8: have[q[0]] = q[1] + ': ' + q[2]
    return sorted(n), have
if __name__ == '__main__':
    n, have = check(sys.argv[1]); bad = [x for x in n if x not in have]
    for x in n: print('  %-16s %s' % (x, have.get(x, 'NO SOURCE  <- not his, not the template\'s, not Word\'s')))
    print('OWN NUMBERS STOPPED: %d without a source. Take them out, or ask him.' % len(bad) if bad else 'OWN NUMBERS OK'); sys.exit(1 if bad else 0)
