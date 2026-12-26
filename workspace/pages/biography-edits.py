#!/usr/bin/env python3
"""biography-edits.py <build preview index.html> <out index.html>

Her edits on the Biography preview, 21 Dec 2026, in order, and the page's one spacing rule.
Her words are in records/biography-EDITS.md; the page's own lines are listed in tools/allowed/biography-code.txt.
Run on a fresh build to get the approved page again, so the page never depends on hand edits.
"""
import re, sys
from bs4 import BeautifulSoup

src, out = sys.argv[1], sys.argv[2]
ONE = '/home/claude/montessori-mentor-templates/workspace/pages/pe-final/mm-one-spacing.js'
s = BeautifulSoup(open(src, encoding='utf-8').read(), 'html.parser')

# edit 1 (10:16): "The row of india photos: use one caption for that set, and have the caption read:
#                  1939 - 1940 (69/70), India."
row = next(r for r in s.select('div.mm-row')
           if any('017-960' in (i.get('src') or '') for i in r.select('img')))
gone = [c.get_text(strip=True) for c in row.select('figcaption')]
for c in row.select('figcaption'): c.decompose()
box = s.new_tag('div'); box['class'] = ['mm-rowcap']
row.insert_before(box); box.append(row.extract())
cap = s.new_tag('div'); cap['class'] = ['mm-rowcaption']; cap.string = '1939 - 1940 (69/70), India.'
box.append(cap)

# edit 2 (10:16): "Insert a divider before "This biography of Maria Montessori is""
t = next(x for x in s.select('p.mm-pdfline') if x.get_text().startswith('This biography of Maria Montessori is'))
gl = s.new_tag('p'); gl['class'] = ['mm-gl']; t.insert_before(gl)

# edit 3 (10:16): "The last row of photos ("50km north is Amsterdam,")  - reduce the space between the photos by 50%"
row3 = next(r for r in s.select('div.mm-row')
            if any('030-960' in (i.get('src') or '') for i in r.select('img')))
row3['data-gaps'] = '0.5'

# edit 4 (10:42): the San Francisco caption on four lines
sf = next(c for c in s.select('figcaption') if 'Adelia Pyle' in c.get_text())
sf.clear()
for i, line in enumerate(['1915 (45), ', 'San Francisco. ', 'Adelia Pyle ', 'translating.']):
    if i: sf.append(s.new_tag('br'))      # a space ends each line, so copied text reads as words, not "Pyletranslating"
    sf.append(line)

head = s.find('head')
# the page's own styles: the row caption, and captions in the lettering her Word file and PDF use (Cochin italic)
st = s.new_tag('style'); st['id'] = 'mm-rowcap-css'
st.string = ("/* 21 Dec 2026 (her edit: \"use one caption for that set\"): one caption under a whole row, centred, "
             "6 below the images like every other caption. Its own class, because the template's spacing scripts set "
             "an inline margin on .mm-cap and would push it 34 below. */"
             ".mm-rowcap>.mm-row{margin-bottom:0 !important}"
             ".mm-rowcap>.mm-rowcaption{margin:6px 0 0 !important;text-align:center;"
             "font-family:'EB Garamond',Georgia,serif;font-size:16px;line-height:1.3;color:var(--ink)}"
             "/* 21 Dec 2026 (format check against the Word file): her captions are italic in Word and in the PDF */"
             "html body main .ph figcaption,html body main .mm-rowcap>.mm-rowcaption{font-style:italic !important}"
             "/* 21 Dec 2026 (122-width check: \"images/034-960.jpg shown 865 of 571\"): the signature is a line picture "
             "571 px wide in her Word file. It is never drawn wider than that, so it stays sharp; in her PDF it spans "
             "about three quarters of the column, and at 760 and narrower it still does. */"
             "html body main figure.ph:has(img[src$='034-960.jpg']){max-width:571px}"
             "html body main figure.ph:has(img[src$='034-960.jpg']) .pim{max-width:571px;--mh:99 !important;"
             "height:calc(var(--mh) * 1px) !important}")
head.append(st)

sc = s.new_tag('script'); sc['id'] = 'mm-rowcap-js'
sc.string = ("/* 21 Dec 2026: the template's own spacing scripts rewrite margins for about 9 seconds after the page "
             "opens and push this caption 36 below the images; it is held at 6, like every other caption. */"
             "(function(){function fix(){var c=document.querySelector('.mm-rowcap>.mm-rowcaption');"
             "if(c)c.style.setProperty('margin-top','6px','important');}"
             "var n=0,t=setInterval(function(){fix();if(++n>48)clearInterval(t);},250);"
             "addEventListener('resize',function(){fix();setTimeout(fix,300);});fix();})();")
s.find('body').append(sc)

one = s.new_tag('script'); one['id'] = 'mm-one-spacing'
one.string = open(ONE, encoding='utf-8').read()
head.append(one)

# 26 Dec 2026 (owner 20:19-20:27, the week's corrections): images beside text 150 as on the live page and his newest rule
# (25 Dec 21:30 "also have photos beside text @150"); on phones each caption under its own image (they were centred on the whole column)
wk = s.new_tag('style'); wk['id'] = 'mm-week-26dec'
wk.string = ("@media (min-width:831px){html body main#content .section .mm-float .pim{height:150px !important;width:auto !important}}"
             "@media (max-width:640px){html body main .mm-float figure.ph{width:fit-content !important;flex:0 0 auto !important}html body main .mm-rowcap{margin-bottom:-20px !important}}")
head.append(wk)

open(out, 'w', encoding='utf-8').write(str(s))
print('edits applied: India row caption (was %s), divider, last row gaps, San Francisco caption on four lines, '
      'captions italic, one spacing rule' % ' + '.join(gone))
