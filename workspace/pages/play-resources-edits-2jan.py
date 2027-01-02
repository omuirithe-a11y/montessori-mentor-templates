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

@media (min-width:641px){html:not(#mm-q) body main .mm-float .pim{height:180px !important;max-height:none !important}}
html:not(#mm-q):not(#mm-r) body main .mm-asked{height:0 !important;background:none !important;border:0 !important;border-top:2px solid #D9C9AB !important}
html:not(#mm-q):not(#mm-r) body main .mm-float .pim:has(img[src*="001-480"]){height:140px !important;width:auto !important}
@media (min-width:740px){html body main .res-entry:has(> .mm-rowleft){position:relative;padding-bottom:0 !important;margin-bottom:0 !important}html:not(#mm-q) body main .res-entry > .mm-rowleft{position:absolute !important;margin:0 !important;width:243px !important;left:calc((397px + 100%)/2 - 121.5px);bottom:50px}}
@media (min-width:900px){html:not(#mm-q) body main .res-entry > .mm-rowleft{width:309px !important;left:calc((397px + 100%)/2 - 154.5px);bottom:34px}}''')
h=h.replace('BGCOL','rgb(245, 238, 227)')
g='G=ph?40:60;';assert (h+m).count(g)==1   # the last divider: 30 above the blue footer
pass
# 11:25 and 11:26 "stack those pdfs": two groups, each in one column, 24 after its longest title (641 and wider; on phones each label follows its own title)
for t,px in (('Creating Environments For Children',6.2),('Best Play - What Play Provision should do',19),('The Powerful Role of Play in Early',70.4)):
    k=re.compile(r'<div class="res-item"([^>]*)>(<span class="res-title">'+re.escape(t)+')');assert len(k.findall(m))==1,t
    m=k.sub(lambda q:'<div class="res-item mm-shift" style="--sh:%gpx"%s>%s'%(px,q[1],q[2]),m)
e='</style>';h=h[:h.rindex(e)]+'@media (min-width:641px){main .mm-shift a.pdf{position:relative;left:var(--sh)}}@media (min-width:700px){main .mm-shift .meta{position:relative;left:var(--sh)}}'+h[h.rindex(e):]
# 11:29: "including the following:", a divider above that line and one below the "Adventurous play" text
for o,n in (('that are free to download.</p>','that are free to download, including the following:</p>'),
  ('<div class="res-entry"><p class="res-desc"><span class="mm-hc-EE0000">The National Institute for Play</span> have hundreds',D+'<div class="res-entry"><p class="res-desc"><span class="mm-hc-EE0000">The National Institute for Play</span> have hundreds'),
  ('facilitators of adventurous play in schools.</p></div>','facilitators of adventurous play in schools.</p></div>'+D)):
    assert m.count(o)==1,o;m=m.replace(o,n)
# 11:30 "remove those dividers": the two round the Johan Huizinga quotation
k=re.compile(re.escape(D)+r'<blockquote class="pullquote mm-centred">((?:(?!</blockquote>).)*Ritual grew up(?:(?!</blockquote>).)*</blockquote>)<div class="[^"]*mm-lastrule"></div>',re.S)
assert len(k.findall(m))==1;m=k.sub(lambda q:'<blockquote class="pullquote mm-centred" data-gap="40">'+q[1],m)
open(sys.argv[2],'w',encoding='utf8',newline='').write(h+m)
