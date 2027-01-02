"""His edits of 2 Jan 2027 (10:50-10:56), made in the built page after the preview was locked. Run after a rebuild: python3 pages/play-resources-edits-2jan.py IN.html OUT.html
dividers round the centred quotations (none below one that stands before a green heading); the PDFs of the three countries in one column; images on the right margin 180 high; the five covers centred in the empty space beside the reading lists."""
import re,sys
s=open(sys.argv[1],encoding='utf8',newline='').read()
D='<div class="beige-rule mm-org-rule mm-asked"></div>'
i=s.index('<main');h,m=s[:i],s[i:]
def f(k):
    q=re.sub(r'<blockquote[^>]*>','<blockquote class="pullquote mm-centred">',k[1]);nx=k[2]
    if '<h2' in nx: return D+q+nx
    return D+q+(D.replace('mm-asked','mm-asked mm-lastrule') if nx.startswith('</section>') else D)+nx.replace(' data-gap="50"','').replace(' data-gap="40"','')
m,n=re.subn(r'(<blockquote class="pullquote mm-centred.*?</blockquote>)((?:</section><section[^>]*>)?(?:<div class="res-entry">)?<(?:h2|h3|div|script|/section)[^>]*>)',f,m,flags=re.S);assert n==12,n
c='html body main .mm-tc{white-space:nowrap}';assert h.count(c)==1
h=h.replace(c,c+'''@media (min-width:740px){html body main .mm-trio > .mm-tc:last-child > .mm-blue{display:inline-block;min-width:262.4px}}
@media (max-width:640px){html:not(#mm-q) body .mc-band{border-top:21.8px solid BGCOL !important}}
@media (min-width:641px){html:not(#mm-q) body main .mm-float .pim{height:180px !important;max-height:none !important}}
html:not(#mm-q):not(#mm-r) body main .mm-asked{height:0 !important;background:none !important;border:0 !important;border-top:2px solid #D9C9AB !important}
html:not(#mm-q):not(#mm-r) body main .mm-float .pim:has(img[src*="001-480"]){height:140px !important;width:auto !important}
@media (min-width:740px){html body main .res-entry:has(> .mm-rowleft){position:relative;padding-bottom:0 !important;margin-bottom:0 !important}html:not(#mm-q) body main .res-entry > .mm-rowleft{position:absolute !important;margin:0 !important;width:243px !important;left:calc((397px + 100%)/2 - 121.5px);bottom:50px}}
@media (min-width:900px){html:not(#mm-q) body main .res-entry > .mm-rowleft{width:309px !important;left:calc((397px + 100%)/2 - 154.5px);bottom:34px}}''')
h=h.replace('BGCOL','rgb(245, 238, 227)')
g='G=ph?40:60;';assert (h+m).count(g)==1   # the last divider: 30 above the blue footer
m=m.replace(g,'G=ph?40:56;')
open(sys.argv[2],'w',encoding='utf8',newline='').write(h+m)
