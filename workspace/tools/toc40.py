"""27 Dec 2026, owner 09:33: "in both templates, set the number as 40 above and 40 below." (the table of contents). usage: toc40.py res|essay FILE_IN FILE_OUT"""
import sys
kind,a,b=sys.argv[1:]; s=open(a,encoding='utf-8',newline='').read()
if kind=='res':
    o="if(n){fit(n,hb);fit(x,function(){return lastBase(n);});}else fit(x,hb);"; assert s.count(o)==1
    s=s.replace(o,"""/* 27 Dec 2026 (owner 09:33: "in both templates, set the number as 40 above and 40 below"): the contents box 40 under the top image, and 40 from its last entry to the next thing - a divider or the text (was 66) */
    if(n){fit(n,hb,40);var dv=[].filter.call(document.querySelectorAll('.beige-rule,.mm-org-rule'),function(r){return r.getClientRects().length&&getComputedStyle(r).visibility!=='hidden'&&(n.compareDocumentPosition(r)&4)&&(r.compareDocumentPosition(x)&4);})[0];
      if(dv){for(var q=0;q<4;q++){var lb=lastBase(n);if(lb===null)break;var dd=40-(dv.getBoundingClientRect().top-lb);if(Math.abs(dd)<0.05)break;dv.style.setProperty('margin-top',((parseFloat(getComputedStyle(dv).marginTop)||0)+dd).toFixed(2)+'px','important');}}
      else fit(x,function(){return lastBase(n);},40);}else fit(x,hb);""")
else:
    assert 'mm-toc-gaps-js' not in s and s.count('</body>')==1
    s=s.replace('</body>',"""<script id="mm-toc-gaps-js">/* 27 Dec 2026 (owner 09:33: "in both templates, set the number as 40 above and 40 below"): the table of contents 40 under the top image, and 40 from its last entry to the next thing (a line, an image or the text). Letters to letters: baseline above, top of the capitals below. */
(function(){var cv=document.createElement('canvas').getContext('2d');
 function letters(el,last){var w=document.createTreeWalker(el,NodeFilter.SHOW_TEXT),n,r=document.createRange(),best=null;while((n=w.nextNode())){if(!n.nodeValue.trim())continue;var e=n.parentElement,s=getComputedStyle(e);if(e.closest('script,style')||s.visibility==='hidden')continue;r.selectNodeContents(n);var q=r.getClientRects();if(!q.length)continue;
   cv.font=s.fontStyle+' '+s.fontWeight+' '+s.fontSize+' '+s.fontFamily;var m=cv.measureText('H');for(var i=0;i<q.length;i++){if(!q[i].width)continue;var b=(q[i].top+q[i].bottom)/2+(m.fontBoundingBoxAscent-m.fontBoundingBoxDescent)/2,v=last?b:b-m.actualBoundingBoxAscent;if(best===null||(last?v>best:v<best))best=v;}if(!last&&best!==null)break;}return best;}
 function add(el,d){el.style.setProperty('margin-top',((parseFloat(getComputedStyle(el).marginTop)||0)+d).toFixed(2)+'px','important');}
 function run(){var h=document.querySelector('.hero'),n=document.querySelector('nav.toc-wrap'),m=document.querySelector('main');if(!h||!n||!m||!n.getBoundingClientRect().height||!n.textContent.trim())return;
  for(var k=0;k<4;k++){var t=letters(n);if(t===null)return;var d=40-(t-h.getBoundingClientRect().bottom);if(Math.abs(d)<0.05)break;add(n,d);}
  for(k=0;k<4;k++){var lb=letters(n,true),x=letters(m);[].forEach.call(m.querySelectorAll('.pim,.mm-tocline,.beige-rule,.mm-org-rule,p.mm-gl'),function(p){var r=p.getBoundingClientRect();if(r.width&&r.height&&getComputedStyle(p).visibility!=='hidden'&&getComputedStyle(p).float==='none'&&!p.closest('.mm-float')&&(x===null||r.top<x))x=r.top;});
   if(lb===null||x===null)return;var e=40-(x-lb);if(Math.abs(e)<0.05)break;n.style.setProperty('margin-bottom',((parseFloat(getComputedStyle(n).marginBottom)||0)+e).toFixed(2)+'px','important');}}
 var pl=window.__mmAfterLayout;window.__mmAfterLayout=function(){if(pl)pl();run();};
 window.addEventListener('load',function(){run();[300,800,1600,3200].forEach(function(ms){setTimeout(run,ms);});if(document.fonts)document.fonts.ready.then(run);});
 window.addEventListener('resize',function(){clearTimeout(run.t);run.t=setTimeout(run,300);});})();</script>
</body>""")
o="return 50;if(x.matches('blockquote')||y.matches('blockquote'))return 40;"   # the essay pages' own one spacing script: 40 under the contents (was 30)
if kind=='essay' and s.count(o)==1: s=s.replace(o,o)
o2="if(y.matches('h1,h2,h3,h4')&&(txtCol(y)==='rgb(238, 0, 0)'"
if kind=='essay' and s.count(o2)==1: s=s.replace(o2,"/* 27 Dec 2026 (owner 09:33): 40 below the table of contents */if(x.matches('.toc-wrap'))return 40;"+o2)
open(b,'w',encoding='utf-8',newline='').write(s)
