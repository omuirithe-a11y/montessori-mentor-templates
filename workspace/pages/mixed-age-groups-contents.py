#!/usr/bin/env python3
"""His picture of the table of contents, 30 Dec 2026 19:58: "have the table of contents look like this". Run on the built index.html; after any rebuild too."""
import sys,re
f=sys.argv[1]; h=open(f,encoding='utf-8',newline='').read()
L=lambda i,t:'<li><a href="#%s">%s</a></li>'%(i,t)
a=[('ways-of-learning-1-observing','1 - Observing'),('ways-of-learning-2-helping-or-receiving-help','2 - Helping or receiving help'),('ways-of-learning-3-mentoring-or-being-mentored','3 - Mentoring or being mentored'),('ways-of-learning-4-collaborating','4 - Collaborating'),('ways-of-learning-5-teaching-or-being-taught','5 - Teaching or being taught')]
b=[('the-home-of-children','The Home of Children'),('continuity','Continuity'),('social-development','Social Development'),('summary','Summary'),('research-on-mixed-age-groups','Research')]
for i,_ in a+b+[('ways-of-learning','')]: assert h.count('id="%s"'%i)==1,(i,h.count('id="%s"'%i))
n=('<p class="toc-label">Table of contents</p><div class="toc-grid toc-lead"><ul class="toc-groups">'+L('ways-of-learning','Ways of Learning')+'</ul></div><div class="toc-grid"><ul class="toc-groups">'+''.join(L(*x) for x in a)+'</ul><ul class="toc-groups">'+''.join(L(*x) for x in b)+'</ul></div></nav>')
h,k=re.subn(r'<p class="toc-label">Table of contents</p>.*?</nav>',lambda m:n,h,flags=re.S); assert k==1
C='<style id="mm-contents-even">/* his picture: every line of the contents the same distance from the next, the title included */html:not(#mm-q):not(#mm-w) body .toc-wrap .toc-label{line-height:36px !important;margin:0 !important;padding:0 !important}html:not(#mm-q):not(#mm-w) body .toc-wrap .toc-grid{row-gap:0 !important;margin:0 !important}html:not(#mm-q):not(#mm-w) body .toc-wrap .toc-grid ul{margin:0 !important;padding:0 !important}html:not(#mm-q):not(#mm-w) body .toc-wrap .toc-grid li{line-height:36px !important;margin:0 !important;padding:0 !important}html:not(#mm-q):not(#mm-w) body .toc-wrap .toc-grid li a{line-height:36px !important;margin:0 !important;padding:0 !important}</style>'
h=re.sub(r'<style id="mm-contents-even">.*?</style>','',h,flags=re.S); i=h.index('</head>'); h=h[:i]+C+h[i:]
open(f,'w',encoding='utf-8',newline='').write(h); print('contents set')
