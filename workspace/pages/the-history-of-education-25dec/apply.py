import re,os,shutil
s=open('/home/claude/e4/live/the-history-of-education/index.html',encoding='utf8').read()
st='''<style id="mm-education">/* Education section (owner 25 Dec 2026 21:29, 21:30, 22:42) */
/* the green line under green headings, 16 below the letters, as on the essays */
html body main p:is(#resources,#recommended-reading){border-bottom:1px solid #00B050 !important;padding-bottom:3.8px !important}
/* images beside text 150 */
@media (min-width:641px){html body main .mm-pdf{--h:150px !important}
/* the first cover sits below the green line, its top level with the first name */
html body main #resources~.mm-pdf{transform:none !important;padding-top:32px !important}}
/* 40 between the numbered lines */
@media (max-width:640px){html:not(#mm-s) body main ol.mm-res>li+li{margin-top:16px !important}
html body main #resources+.mm-pdf{padding-top:16px !important}}
/* tablets: two columns of names, so each educator's dates stay on one line */
@media (min-width:641px) and (max-width:939px){html body main .mm-edu3{display:block !important;columns:2;column-gap:40px}html body main .mm-edu3 p.mm-edu{break-inside:avoid}}
/* owner 26 Dec 06:56: the top of an image beside text level with the capitals of the first line beside it */
@media (min-width:641px){html body main .mm-edimg{float:right;clear:right;margin:11px 0 0 24px !important}html body main .mm-edimg.mm-edfirst{margin-top:11px !important;margin-bottom:29px !important}html body main section.mm-entry:has(>.mm-edfirst){display:block !important;overflow:visible !important;contain:none !important}html body main section.mm-entry:has(>.mm-edfirst)+p{clear:right !important}html body main .mm-edimg .pim{height:150px !important;width:auto !important}}
@media (max-width:640px){html body main .mm-edimg{display:flex !important;justify-content:center;margin:29px 0 !important}html body main .mm-edimg .pim{width:44vw !important;height:auto !important}html body main section.mm-entry:has(>.mm-edfirst){display:flow-root !important}html body main .mm-edimg.mm-edfirst{float:left;width:100%;margin:29px 0 !important}html body main .mm-edfirst~p{clear:both !important}}
html body main .mm-edimg .pim img{width:100%;height:100%;display:block;border-radius:6px}
/* owner 26 Dec 06:45: 22 between lines of text (was 25) */
html body main p:not(.mm-gl),html body main li,html body main div.micro-label{line-height:34px !important}
@media (max-width:640px){html body main p:not(.mm-gl),html body main li,html body main div.micro-label{line-height:33px !important}}
</style>'''
assert s.count('</head>')==1 or s.rindex('</head>')
n=s.count('class="mm-ph6" data-src-step="43"');s=s.replace('class="mm-ph6" data-src-step="43"','class="mm-ph6" data-src-step="52"')
m=s.count('mm-ph18" data-src-step="56"');s=s.replace('mm-ph18" data-src-step="56"','mm-ph18" data-src-step="61"');print(n,m)
# owner 26 Dec 06:55 "remove the divider above Resources"; the green heading 50 below the names, as red and green headings on the essays
a='<p class="mm-gl" data-space="30"> </p><section class="mm-entry"><p class="mm-name mm-noline" data-space="30" id="resources"';a=a if a in s else a.replace('> </p>','>\u00a0</p>');assert s.count(a)==1
s=s.replace(a,'<section class="mm-entry"><p class="mm-name mm-noline" data-space="39" id="resources"')
# owner 26 Dec 06:57 "Recommended Reading - remove the divider above it and all dividers below it": the heading 50 below the list, the books 40 apart, as in the resources on the essays
G='<p class="mm-gl" data-space="30">\u00a0</p>';h=G+'<p class="mm-name mm-res" data-space="30" data-tpl="ABOVE_HEADING_SPACE" id="recommended-reading"'
if h not in s:G=G.replace('\u00a0',' ');h=G+h.split('</p>',1)[1]
assert s.count(h)==1;s=s.replace(h,'<p class="mm-name mm-res" data-space="39" data-tpl="ABOVE_HEADING_SPACE" id="recommended-reading"')
a=s.index('id="recommended-reading"');b=s.index('</main>');k=s[a:b]
k,c=re.subn(r'<p class="mm-gl mm-res-gl" data-space="30">[^<]*</p>','',k);assert c==5,c
k=k.replace('<p class="mm-res" data-space="30">','<p class="mm-res" data-space="29">');s=s[:a]+k+s[b:]
# owner 26 Dec 06:56 "make the top of those images level with the first line of the text" (Elkind and Peter Gray; the third image beside text follows the same rule)
def lift(img,before,cls):
    global s
    i=s.index('data-full="images/%s"'%img);a=s.rindex('<div class="mm-pdf mm-pdf-r"',0,i);b=s.index('</figure></div></div>',i)+len('</figure></div></div>');d=s[a:b];assert d.count('<div class="mm-pdf ')==1 and b-a<6000,(img,b-a)
    p=re.search(r'<div class="pim".*?</div>',d,re.S).group(0);p=re.sub(r' style="[^"]*"',lambda m:' style="aspect-ratio:'+re.search(r'aspect-ratio:([\d.]+)',m.group(0)).group(1)+'"',p,1)
    s=s[:a]+s[b:];k=s.index(before,a-3000 if a>3000 else 0);k=s.rindex('<p ',0,k+1);assert abs(k-a)<4000,(k,a)
    s=s[:k]+'<div class="mm-pdfsp mm-edimg '+cls+'">'+p+'</div>'+s[k:]
lift('003.jpg','David Elkind, Ph.D. is currently','');lift('004.jpg','Post # 81' if 'Post # 81</a>' in s else 'Post','');lift('005.jpg','Philosophical Foundations of Education</span>','mm-edfirst')
# 26 Dec 2026 06:45-06:46 (owner): 22 between lines, 36 between paragraphs
for a in('37','33'):s=s.replace('data-src-step="%s"'%a,'data-src-step="34"')
# 26 Dec 08:00, two dead links: the publisher moved the booklet; themontessorian.com.au is suspended, its article is kept by the Internet Archive (copy of 9 Feb 2026, which its own record gives as good)
for a,b in(('https://www.communityplaythings.com/~/media/files/cpus/library/training-resources/booklets/wisdom-of-play.pdf','https://www.communityplaythings.com/-/media/files/cpus/library/literature/booklets/wisdom-of-play.ashx'),('https://themontessorian.com.au/theories-of-developmental-stages/','https://web.archive.org/web/20260209195205/https://themontessorian.com.au/theories-of-developmental-stages/')):
    assert s.count('href="'+a+'"')==1,a;s=s.replace('href="'+a+'"','href="'+b+'"')
# owner 26 Dec 07:50 "yes": Meyer's book is from 1939 (library catalogues and the Internet Archive page of the linked PDF), not 1900
assert s.count('by Adolph E Meyer, 1900.')==1;s=s.replace('by Adolph E Meyer, 1900.','by Adolph E Meyer, 1939.')
# 26 Dec: booklets 2 and 3 had each other's address (the UNESCO page is "Curriculum alignment", Lorin W. Anderson; the PDF is Alejandra Mizala's)
A='http://www.iaoed.org/images/Promoting-gender-equity-in-and-through-education_Alejandra-Mizala.pdf';B='https://unesdoc.unesco.org/ark:/48223/pf0000397143'
assert s.count(A)==1 and s.count(B)==1 and s.index(A)<s.index(B);s=s.replace(A,'@@').replace(B,A).replace('@@',B)
i=s.rindex('</body>');s=s[:i]+st+s[i:]
os.makedirs('/home/claude/e4/hist/the-history-of-education',exist_ok=True);open('/home/claude/e4/hist/the-history-of-education/index.html','w',encoding='utf8').write(s)

# the preview: the same page without copy protection
for a,b in(('<style id="mm-protect">','</style>'),('<script id="mm-protect-js">','</script>')):
    i=s.index(a);j=s.index(b,i)+len(b);s=s[:i]+s[j:]
open('/home/claude/e4/hist/pv/the-history-of-education/index.html','w',encoding='utf8').write(s)
