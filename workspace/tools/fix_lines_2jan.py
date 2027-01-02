"""2 Jan 2027: the correction of the three templates (his screenshot of 11:08, dividers of two thicknesses; and the 46 above quotations, 10:02). patch(text) is used on the templates and, for the test, on finished pages.
1. dividers are real lines (border-top), which a browser rounds the same way at every zoom; a box 2 high was 1 or 2 thick.
2. Resources: a quotation without a number of its own gets the template's (30)."""
import sys
CSS='''<style id="mm-real-lines">/* 2 Jan 2027: dividers as real lines, equally thick at every zoom */html body main :is(.beige-rule,.mm-org-rule){height:0 !important;background:none !important;border:0 !important;border-top:2px solid #D9C9AB !important}html body main p.mm-gl{background:none !important}html body main p.mm-gl::before{content:"";display:block;height:0;border-top:2px solid #D9C9AB}</style>'''
A="    [].forEach.call(m.querySelectorAll('.mm-org-rule,p.mm-gl'),function(r){if(!r.hasAttribute('data-rule-gap'))"
Q="    /* 2 Jan 2027: a quotation without a number gets 30 above (28 Dec 2026, 08:27), not the old 46; after a divider or images their own rules hold */[].forEach.call(m.querySelectorAll('blockquote'),function(q){if(q.closest('figure,.mm-float,td'))return;var p=q.previousElementSibling;if(!p||rule(p)||p.matches('.pim,figure,.mm-row'))return;var l=p.lastElementChild;if(l&&(l.matches('.pim,figure')||l.querySelector('.pim')))return;set(q,40);});\n"
def patch(t):
    assert 'mm-real-lines' not in t
    i=t.rindex('</head>');t=t[:i]+CSS+t[i:]
    if t.count(A)==1: t=t.replace(A,Q+A)
    return t
if __name__=='__main__':
    for f in sys.argv[1:]:
        s=open(f,encoding='utf-8',newline='').read();open(f,'w',encoding='utf-8',newline='').write(patch(s));print('corrected',f)
