import re,os,shutil
s=open('/home/claude/e4/live/the-history-of-education/index.html',encoding='utf8').read()
st='''<style id="mm-education">/* Education section (owner 25 Dec 2026 21:29, 21:30, 22:42) */
/* the green line under green headings, 16 below the letters, as on the essays */
html body main p:is(#resources,#recommended-reading){border-bottom:1px solid #00B050 !important;padding-bottom:3.8px !important}
/* images beside text 150 */
@media (min-width:641px){html body main .mm-pdf{--h:150px !important}
/* the first cover sits below the green line, its top level with the first name */
html body main #resources~.mm-pdf{transform:none !important;padding-top:29px !important}}
/* 40 between the numbered lines */
@media (max-width:640px){html:not(#mm-s) body main ol.mm-res>li+li{margin-top:16px !important}
html body main #resources+.mm-pdf{padding-top:16px !important}}
/* tablets: two columns of names, so each educator's dates stay on one line */
@media (min-width:641px) and (max-width:939px){html body main .mm-edu3{display:block !important;columns:2;column-gap:40px}html body main .mm-edu3 p.mm-edu{break-inside:avoid}}
</style>'''
assert s.count('</head>')==1 or s.rindex('</head>')
n=s.count('class="mm-ph6" data-src-step="43"');s=s.replace('class="mm-ph6" data-src-step="43"','class="mm-ph6" data-src-step="52"')
m=s.count('mm-ph18" data-src-step="56"');s=s.replace('mm-ph18" data-src-step="56"','mm-ph18" data-src-step="61"');print(n,m)
i=s.rindex('</body>');s=s[:i]+st+s[i:]
os.makedirs('/home/claude/e4/hist/the-history-of-education',exist_ok=True);open('/home/claude/e4/hist/the-history-of-education/index.html','w',encoding='utf8').write(s)
