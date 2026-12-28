"""28 Dec 2026, owner 10:47: "no exceptions. 30 above/under every line." (his answer on red, green and beige lines). usage: lines30.py res|essay|edu FILE_IN FILE_OUT
Resources: beige lines 30/30, was 40/40. Essay and Education: 30 under a green line also when a red heading follows (was 50); a beige line 30/30 whatever stands beside it, the table of contents included."""
import sys
kind, a, b = sys.argv[1:]; s = open(a, encoding='utf-8', newline='').read(); N = '/* 28 Dec 2026 (owner 10:47): 30 above and under every line, no exceptions */'
def one(o, w, k=1):
    global s
    assert s.count(o) == k, (o[:70], s.count(o)); s = s.replace(o, w)
if kind == 'res':
    one("(mt+40-(rr.top-up)).toFixed(2)", "(mt+30-(rr.top-up)).toFixed(2)"); one("(mb+40-(dn-rr.bottom)).toFixed(2)", "(mb+30-(dn-rr.bottom)).toFixed(2)")
    one("dividers 40 above / 40 below (was 30 / 30) */", "dividers 40 above / 40 below (was 30 / 30) */" + N)
    one("r.setAttribute('data-rule-gap','40');", "r.setAttribute('data-rule-gap','30');" + N)
    one("pv.setAttribute('data-rule-gap-below','40');", "pv.setAttribute('data-rule-gap-below','30');")
    one("var dd=40-(dv.getBoundingClientRect().top-lb)", "var dd=30-(dv.getBoundingClientRect().top-lb)")
    one("beige lines 40 / 40 (3 Nov 2026, owner 19:46; was 30 / 30) */", "beige lines 30 / 30 (28 Dec 2026, owner 10:47; was 40 / 40) */")
else:
    one("if(x.matches('h2.mm-hc-EE0000,h2.mm-hc-00B050')&&!y.matches('h2.mm-hc-EE0000,h2.mm-hc-00B050'))return 30;",
        N + "if(x.matches('p.mm-gl')||y.matches('p.mm-gl'))return 30;if(x.matches('h2:is(.mm-hc-EE0000,.mm-hc-00B050):not(.mm-noline)'))return 30;")
    one("if(x.matches('.toc-wrap'))return 40;", "if(x.matches('.toc-wrap'))return y.matches('p.mm-gl')?30:40;")
    if "mm-toc-gaps-js" in s and kind == 'essay':
        one("&&(x===null||r.top<x))x=r.top;});", "&&(x===null||r.top<x)){x=r.top;ln=p.matches('.mm-tocline,.beige-rule,.mm-org-rule,p.mm-gl');}});")
        one("for(k=0;k<4;k++){var lb=letters(n,true),x=letters(m);", "for(k=0;k<4;k++){var ln=false,lb=letters(n,true),x=letters(m);")
        one("var e=40-(x-lb);", "var e=(ln?30:40)-(x-lb);" + N)
open(b, 'w', encoding='utf-8', newline='').write(s)
