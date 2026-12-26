#!/usr/bin/env python3
"""space_audit.py <width> <index.html> [...]  (26 Dec 2026, owner 20:20-20:22: "list all other measurements that haven't been rigorously enforced", "correct all pages made this week so they match the rules/measurements")
Every space between two neighbours down the text column, measured from letters to letters (lowest descender of the line above, top of the capitals below) or to
the edge of an image, line or band; grouped by what stands above and below (a row's captions count as part of the row; 'beside-end' = an image beside the text reaches lower than the text). Also: gaps inside image rows, image heights, divider widths, line pitch, list indents, PDF badge gaps.
Prints JSON per page."""
import sys, os, json
from playwright.sync_api import sync_playwright
JS = r"""()=>{const cv=document.createElement('canvas').getContext('2d');const M=document.querySelector('main');
const col=(e)=>{const c=getComputedStyle(e).color.match(/\d+/g).map(Number);const [r,g,b]=c;if(r>190&&g<90&&b<90)return 'red';if(b>150&&r<90)return 'blue';if(g>120&&r<90&&b<140)return 'green';return 'black'};
const vis=e=>{const s=getComputedStyle(e);return s.display!=='none'&&s.visibility!=='hidden'};
const lines=e=>{const w=document.createTreeWalker(e,NodeFilter.SHOW_TEXT);let n;const L=[];while(n=w.nextNode()){if(!n.data.trim()||!vis(n.parentElement)||n.parentElement.closest('script,style,a.pdf,.pdf'))continue;const r=document.createRange();r.selectNodeContents(n);const s=getComputedStyle(n.parentElement);cv.font=s.fontStyle+' '+s.fontWeight+' '+s.fontSize+' '+s.fontFamily;const m=cv.measureText('H'),g=cv.measureText('g');
 for(const q of r.getClientRects()){if(q.width<1)continue;const b=q.top+(q.height-(m.fontBoundingBoxAscent+m.fontBoundingBoxDescent))/2+m.fontBoundingBoxAscent;L.push({t:b-m.actualBoundingBoxAscent,b:b+g.actualBoundingBoxDescent,base:b,l:q.left,r:q.right,c:col(n.parentElement),fs:parseFloat(s.fontSize)})}}return L};
const F=[];const add=(k,t,b,x,extra)=>F.push(Object.assign({k,t:t+scrollY,b:b+scrollY,x:(x||'').trim().replace(/\s+/g,' ').slice(0,45)},extra||{}));
const hero=document.querySelector('.hero');if(hero){const q=hero.getBoundingClientRect();add('hero',q.top,q.bottom,'')}

const walk=e=>{for(const c of e.children){if(!vis(c)||c.matches('script,style'))continue;const q=c.getBoundingClientRect();
 if(c.matches('.mm-row,.mm-hcrow')||(c.matches('.mm-imgs')&&!c.closest('.mm-float'))){const P=[...c.querySelectorAll('.pim')].map(i=>i.getBoundingClientRect()).filter(z=>z.width>2);if(P.length)add('row',Math.min(...P.map(z=>z.top)),Math.max(...P.map(z=>z.bottom)),(c.querySelector('img')?.getAttribute('src')||'').split('/').pop(),{gaps:P.slice(1).map((z,i)=>Math.round((z.left-P[i].right)*10)/10),h:[...new Set(P.map(z=>Math.round(z.height)))]});const cl=[...c.querySelectorAll('figcaption')].flatMap(lines);if(cl.length&&P.length)F[F.length-1].b=Math.max(F[F.length-1].b,Math.max(...cl.map(z=>z.b))+scrollY);continue}
 if(c.matches('.mm-rowcaption')){const L=lines(c),l=F.filter(z=>z.k==='row').pop();if(L.length&&l)l.b=Math.max(l.b,Math.max(...L.map(z=>z.b))+scrollY);continue}
 if(c.matches('.mm-float')){const fl=getComputedStyle(c).cssFloat!=='none';const P=[...c.querySelectorAll('.pim')].map(i=>i.getBoundingClientRect()).filter(z=>z.width>2);if(P.length){if(fl)F.push({k:'beside',t:P[0].top+scrollY,b:P[0].bottom+scrollY,x:(c.querySelector('img')?.getAttribute('src')||'').split('/').pop(),h:P.map(z=>Math.round(z.height))});else add('image',Math.min(...P.map(z=>z.top)),Math.max(...P.map(z=>z.bottom)),'')}continue}
 if(c.matches('.beige-rule,hr,.mm-org-rule')||(c.matches('p.mm-gl')&&!c.textContent.trim()&&q.height>=1)){add('divider',q.top,q.bottom,'',{w:Math.round(q.width)});continue}
 if(c.matches('.mm-dots')){add('dots',q.top,q.bottom,'');continue}
 if(c.matches('table')){add('table',q.top,q.bottom,c.textContent);continue}
 if(c.matches('p,ul,ol,h1,h2,h3,h4,h5,blockquote,.res-item')){const L=lines(c);if(L.length){const f=L[0];let k=c.matches('blockquote')||c.closest('blockquote')?'quote':c.matches('ul,ol')?'list':c.matches('h2')?'h2-'+f.c:c.matches('h3,h4,h5')?'head-'+f.c:c.matches('.res-item')?'title':'text';
   const B=[...new Set(L.map(z=>Math.round(z.base)))].sort((a,b)=>a-b);const pitch=[...new Set(B.slice(1).map((z,i)=>z-B[i]).filter(z=>z>5))];
   let bb=Math.max(...L.map(z=>z.b));const cs=getComputedStyle(c);const line=parseFloat(cs.borderBottomWidth)>0;
   add(k,Math.min(...L.map(z=>z.t)),line?q.bottom:bb,c.textContent,{pitch,line:line?Math.round((q.bottom-parseFloat(cs.borderBottomWidth)-bb)*10)/10:null,indent:c.matches('ul,ol')?Math.round(Math.min(...L.map(z=>z.l))-M.querySelector('p')?.getBoundingClientRect().left):null});
   const pd=[...c.querySelectorAll('a.pdf')].map(a=>{const z=a.getBoundingClientRect();const lf=L.filter(y=>y.t<z.bottom&&y.b>z.top&&y.r<=z.left+1);return lf.length?Math.round(z.left-Math.max(...lf.map(y=>y.r))):null}).filter(z=>z!==null);if(pd.length)F[F.length-1].pdf=pd}continue}
 if([...c.childNodes].some(z=>z.nodeType===3&&/[\p{L}\d]/u.test(z.data))){const L=lines(c);if(L.length){add('text',Math.min(...L.map(z=>z.t)),Math.max(...L.map(z=>z.b)),c.textContent);continue}}
 walk(c)}};walk(M);
const bq=[...document.querySelectorAll('.quote-band,.site-quote,.band,.footer-quote,.pull')].map(e=>e.getBoundingClientRect()).filter(q=>q.height>40);const ft=document.querySelector('.site-foot');const mb=M.getBoundingClientRect().bottom;
let band=null;for(const e of document.querySelectorAll('body *')){const c=getComputedStyle(e).backgroundColor;const q=e.getBoundingClientRect();if(q.height>100&&q.width>innerWidth*.9&&c.startsWith('rgb(3')&&q.top+scrollY>1000){band=q.top;break}}
if(band===null&&ft)band=ft.getBoundingClientRect().top;add('band',band,band,'');
F.sort((a,b)=>a.t-b.t);const P=F.filter(f=>f.k!=='beside');const G=[];for(let i=1;i<P.length;i++)G.push([F.some(z=>z.k==='beside'&&z.t<P[i].t&&z.b>P[i-1].b+1)?'beside-end':P[i-1].k,P[i].k,Math.round((P[i].t-P[i-1].b)*10)/10,P[i-1].x,P[i].x]);
return {gaps:G,rows:F.filter(f=>f.k==='row').map(f=>[f.x,f.h,f.gaps]),beside:F.filter(f=>f.k==='beside').map(f=>[f.x,f.h]),div:F.filter(f=>f.k==='divider').map(f=>f.w),pitch:F.filter(f=>f.pitch).map(f=>[f.k,f.pitch,f.x]),line:F.filter(f=>f.line!==null&&f.line!==undefined).map(f=>[f.k,f.line,f.x]),indent:F.filter(f=>f.indent!==null&&f.indent!==undefined).map(f=>[f.indent,f.x]),pdf:F.filter(f=>f.pdf).map(f=>[f.pdf,f.x]),col:Math.round(M.querySelector('p')?.getBoundingClientRect().width||0)}}"""
if __name__ == '__main__':
    w = int(sys.argv[1])
    with sync_playwright() as p:
        b = p.chromium.launch()
        for f in sys.argv[2:]:
            f = os.path.join(f, 'index.html') if os.path.isdir(f) else f
            g = b.new_page(viewport={'width': w, 'height': 900}); g.goto('file://' + os.path.abspath(f)); g.wait_for_timeout(4500)
            print(json.dumps({'page': os.path.basename(os.path.dirname(os.path.abspath(f))), **g.evaluate(JS)}), flush=True); g.close()
