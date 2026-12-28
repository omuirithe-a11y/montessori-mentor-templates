# 7.8: the poem (a copyrighted work) is left out of the build; its introduction, title, note and the statue image stay
import docx,sys
from docx.oxml.ns import qn
d=docx.Document(sys.argv[1]); ps=list(d.element.body.iter(qn('w:p'))); T=lambda p:''.join(t.text or '' for t in p.iter(qn('w:t'))).strip()
a=[i for i,p in enumerate(ps) if T(p).startswith('(The prose passages')][0]; b=[i for i,p in enumerate(ps) if T(p)=='Photo Credits'][0]
n=0
for p in ps[a+1:b]:
    if p.getparent() is None: continue
    if p.find('.//'+qn('a:blip')) is not None:
        for r in list(p.iter(qn('w:r'))):
            if r.find('.//'+qn('a:blip')) is None and r.getparent() is not None: r.getparent().remove(r)
        continue
    if p.find('.//'+qn('w:sectPr')) is not None:
        for r in list(p.iter(qn('w:r'))): r.getparent().remove(r)
        continue
    p.getparent().remove(p); n+=1
d.save(sys.argv[2]); print('removed',n)
