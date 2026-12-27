<script id="mm-now-numbers">/* 27 Dec 2026 (owner 13:10: "add the changes that have been made to the different templates to each of the live pages so they are all up to date"): the numbers of the templates on a page built before them. Distances from the baseline above to the top of the capitals, image or line below. Other spacing scripts may not change what this one sets. */
(function(){var K='@KIND@',KEEP=@KEEP@,cv=document.createElement('canvas').getContext('2d'),own=new WeakSet(),mine=false,RX=/^(margin|padding)-(top|bottom)$/,O=CSSStyleDeclaration.prototype,SP=O.setProperty,RP=O.removeProperty;
O.setProperty=function(k){if(!mine&&RX.test(k)&&own.has(this))return;return SP.apply(this,arguments);};
O.removeProperty=function(k){if(!mine&&RX.test(k)&&own.has(this))return '';return RP.apply(this,arguments);};
['marginTop','marginBottom','paddingTop','paddingBottom'].forEach(function(p){var d=Object.getOwnPropertyDescriptor(O,p);if(!d||!d.set)return;Object.defineProperty(O,p,{configurable:true,enumerable:d.enumerable,get:d.get,set:function(v){if(!mine&&own.has(this))return;d.set.call(this,v);}});});
var CH=0,MC={},CS=getComputedStyle;
function set(e,k,v){own.add(e.style);if(e.style.getPropertyValue(k)===v&&e.style.getPropertyPriority(k)==='important')return;CH++;SP.call(e.style,k,v,'important');}
function met(e){var s=CS(e),f=s.fontStyle+' '+s.fontWeight+' '+s.fontSize+' '+s.fontFamily;if(!MC[f]){cv.font=f;MC[f]=cv.measureText('H');}return MC[f];}
var MAIN=document.querySelector('main');
function flt(e,root){for(;e&&e!==root;e=e.parentElement){var c=CS(e);if(c.cssFloat!=='none'||c.position==='absolute')return true;}return false;}
function edge(el){var t=1e9,b=-1e9,w=document.createTreeWalker(el,4),n,r=document.createRange();
 while((n=w.nextNode())){if(!n.data.trim())continue;var p=n.parentElement;if(p.closest('script,style')||flt(p,el))continue;var c=CS(p);if(c.visibility==='hidden')continue;r.selectNodeContents(n);var q=r.getClientRects(),m=met(p),h=m.fontBoundingBoxAscent+m.fontBoundingBoxDescent;for(var i=0;i<q.length;i++){if(q[i].width<1.5||q[i].height<2)continue;var B=q[i].top+(q[i].height-h)/2+m.fontBoundingBoxAscent;b=Math.max(b,B);t=Math.min(t,B-m.actualBoundingBoxAscent);}}
 [].forEach.call(el.querySelectorAll('.pim,table'),function(x){if(flt(x,el))return;var q=x.getBoundingClientRect();if(q.height>2){t=Math.min(t,q.top);b=Math.max(b,q.bottom);}});return b>-1e9?[t,b]:null;}
function line(e){return e.matches('p.mm-gl,.beige-rule,.mm-org-rule,.mm-line,.mm-tocline,hr');}
function ruled(e){var c=CS(e);return parseFloat(c.borderBottomWidth)>0&&c.borderBottomStyle!=='none'&&!/^rgba.*, 0\)$/.test(c.borderBottomColor);}
function over(e){var b=CS(e,'::before');return b.content!=='none'&&b.display==='block'&&parseFloat(b.height)<4&&!/^rgba.*, 0\)$/.test(b.backgroundColor);}   /* a beige line drawn above a heading */
function col(e){var w=document.createTreeWalker(e,4),n,c=null;while((n=w.nextNode())){if(!n.data.trim()||n.parentElement.closest('a.pdf,.meta'))continue;var k=CS(n.parentElement).color;if(c===null)c=k;else if(c!==k)return 'mixed';}return c;}
function bold(e){var w=document.createTreeWalker(e,4),n,y=false;while((n=w.nextNode())){if(!n.data.trim())continue;if(parseInt(CS(n.parentElement).fontWeight)<600)return false;y=true;}return y;}
var RED='rgb(238, 0, 0)',GRN='rgb(0, 176, 80)',BLU='rgb(4, 50, 255)';
var SOLID='.mm-row,figure,blockquote,table,.mm-table-wrap,.mm-pdf,.mm-bda,.mm-trio,.mm-tiles,details,.mm-albums-c,.mm-form,li,p,h1,h2,h3,h4,.micro-label,.sub-label,.res-item,.res-title';
function vis(e){var c=CS(e);if(c.display==='none'||c.visibility==='hidden'&&!e.textContent.trim())return false;return true;}
function gather(box,S,all){[].forEach.call(box.children,function(c){if(c.matches('script,style,link,.mm-dots,.mm-fspacer,br')||!vis(c))return;var s=CS(c);if(s.cssFloat!=='none'||s.position==='absolute'||s.position==='fixed')return;
  if(line(c)){if(c.getBoundingClientRect().height>0&&s.visibility!=='hidden')S.push({e:c,k:'d'});else S.wrap.push(c);return;}
  if(!c.textContent.trim()&&!c.querySelector('.pim'))return;
  var kids=[].filter.call(c.children,function(x){return /^(DIV|P|SECTION|UL|OL|H2|H3|H4|BLOCKQUOTE|DETAILS|TABLE|FIGURE|ARTICLE)$/.test(x.tagName)&&vis(x);});
  if(!c.matches(SOLID)&&kids.length&&!/grid|flex/.test(s.display)&&!(parseInt(s.columnCount)>1)&&s.display!=='inline'){S.wrap.push(c);gather(c,S,all);return;}
  if(c.matches('ul,ol')&&!/grid|flex/.test(s.display)&&!(parseInt(s.columnCount)>1)){S.wrap.push(c);[].forEach.call(c.children,function(l){if(l.matches('li')&&vis(l))S.push({e:l,k:'li'});});return;}
  if(!c.matches(SOLID)&&/grid|flex/.test(s.display)&&kids.length){S.push({e:c,k:'g'});kids.forEach(function(x){if(!x.matches(SOLID)&&x.children.length>1){var T=[];T.wrap=[];gather(x,T,all);if(T.length>1){T.sub=true;all.push(T);}}});return;}
  S.push({e:c,k:kind(c)});});return S;}
function kind(e){if(e.matches('details,.mm-albums-c,.mm-form'))return 'x';if(e.matches('blockquote'))return 'q';var t=e.textContent.trim();if(!t&&e.querySelector('.pim'))return 'r';if(e.matches('.mm-row,.mm-pdf,.mm-trio,.mm-tiles,figure'))return 'r';if(e.matches('table,.mm-table-wrap'))return 'tb';if(e.matches('.mm-twocap,.mm-cap'))return 'c';
 var c=col(e);if(e.matches('h2,h3,h4')||(e.matches('p,div')&&t.length<120)){if(ruled(e))return 'H';if(e.matches('h2')&&(c===GRN||c===RED))return 'H0';if(c===RED)return 'n';if(c===GRN)return 'H0';if(c===BLU&&!/^https?:/.test(t))return 'b';if(e.matches('h2,h3,h4'))return 'b';if(e.matches('.res-item'))return 'b';if(bold(e)||under(e))return 's';}return 't';}
function under(e){var w=document.createTreeWalker(e,4),n,y=false;while((n=w.nextNode())){if(!n.data.trim())continue;if(!n.parentElement.closest('u')||n.parentElement.closest('a'))return false;y=true;}return y;}
function want(x,y,X,Y){if(x.e.hasAttribute&&KEEP[y.id]!==undefined)return KEEP[y.id];var R=K==='R',D=R?40:30;
 if(x.k==='x'||y.k==='x')return x.k==='H'?30:null;if(x.k==='tb'||y.k==='tb')return x.k==='H'?30:y.k==='H'||y.k==='H0'?want({k:'t',e:x.e},y):y.k==='d'||x.k==='d'?D:null;if(x.k==='d'||y.k==='d')return D;
 if(x.k==='H')return 30;
 if(over(y.e))return D;
 if(y.k==='H'||y.k==='H0'){if(x.k==='H0'||(x.k==='b'&&x.e.matches('h2,h3,h4')))return 30;if(!R)return 50;return col(y.e)===GRN||CS(y.e).color===GRN?60:50;}
 if(y.k==='n'){return x.k==='H0'?22:50;}
 if(x.k==='q'||y.k==='q')return 40;if(x.k==='c'||y.k==='c')return y.k==='c'?null:20;
 if(x.k==='r'||y.k==='r')return /^(H0|n|b|s)$/.test(x.k)?30:40;
 if(y.k==='b'||y.k==='s')return x.k==='H0'||x.k==='n'||(x.k==='b'&&!R)?22:40;
 if(/^(H0|n|b|s)$/.test(x.k))return 22;
 if(x.k==='li'&&y.k==='li')return x.e.querySelector('p')?30:22;
 if(/\b(tight-|grp-)/.test(y.e.className)&&/\b(tight-|grp-)/.test(x.e.className))return 22;var N=@LONG@,a=x.e.textContent.trim().length>=N,b=y.e.textContent.trim().length>=N;return (R?a&&b:a||b)?30:22;}
function top(o){if(o.k==='d'||over(o.e))return o.e.getBoundingClientRect().top;var q=edge(o.e);return q&&q[0];}
function bot(o){if(o.k==='d'||o.k==='H')return o.e.getBoundingClientRect().bottom;var q=edge(o.e);return q&&q[1];}
function streams(){var all=[],S=[];S.wrap=[];gather(MAIN,S,all);all.unshift(S);return all;}
function mt(e,d){set(e,'margin-top',((parseFloat(CS(e).marginTop)||0)+d).toFixed(2)+'px');}
function fit(a,o,w){for(var k=0;k<3;k++){var p=a(),t=top(o);if(p===null||t===null)return;var d=w-(t-p);if(Math.abs(d)<0.4)return;mt(o.e,d);var t2=top(o);if(d>0&&Math.abs(t2-t)<0.2){o.e.__pt=(o.e.__pt||0)+d;mt(o.e,-d);set(o.e,'padding-top',o.e.__pt.toFixed(2)+'px');}}}
function pass(){var A=streams();A.forEach(function(S){S.wrap.forEach(function(w){['margin-top','margin-bottom','padding-top','padding-bottom'].forEach(function(k){set(w,k,'0px');});});
  S.forEach(function(o,i){o.id=i;var e=o.e,pr=S[i-1];if(o.k==='x'&&!(pr&&pr.k==='H')||o.k==='tb'&&!(pr&&/^(H|d)$/.test(pr.k)))return;if(pr&&want(pr,o)===null)return;if(!own.has(e.style))set(e,'margin-top',CS(e).marginTop);if(o.k==='q'){var c1=e.firstElementChild,c2=e.lastElementChild;if(c1)set(c1,'margin-top','0px');if(c2)set(c2,'margin-bottom','0px');}if(S[i+1]&&want(o,S[i+1])!==null){set(e,'margin-bottom','0px');if(o.k!=='H'&&o.k!=='d')set(e,'padding-bottom','0px');}if(o.k!=='d'&&!over(e)&&o.k!=='r')set(e,'padding-top',(e.__pt||0).toFixed(2)+'px');});
  if(K==='E')S.forEach(function(o){if(o.k!=='H')return;for(var k=0;k<3;k++){var q=edge(o.e);if(!q)return;var bw=parseFloat(CS(o.e).borderBottomWidth)||0,d=16-(o.e.getBoundingClientRect().bottom-bw-q[1]);if(Math.abs(d)<0.4)return;var pb=(parseFloat(CS(o.e).paddingBottom)||0)+d;if(pb<0)return;set(o.e,'padding-bottom',pb.toFixed(2)+'px');}});
  for(var i=1;i<S.length;i++){var w=want(S[i-1],S[i]);if(w===null)continue;(function(x,y){var a=bot(x),t=top(y);if(S.sub&&t!==null&&a!==null&&t<a-6)return;fit(function(){var v=bot(x);if(v!==null&&/^(d|r|H|H0)$/.test(y.k)&&innerWidth>640)[].forEach.call(MAIN.querySelectorAll('.mm-float'),function(f){if(CS(f).cssFloat==='none'||!(f.compareDocumentPosition(y.e)&4)||!(x.e.compareDocumentPosition(f)&2||f.previousElementSibling===x.e||x.e.contains(f)||f.nextElementSibling===x.e))return;[].forEach.call(f.querySelectorAll('.pim'),function(i){var z=i.getBoundingClientRect();if(z.height>2)v=Math.max(v,z.bottom);});});return v;},y,w);})(S[i-1],S[i]);}});
 var S=A[0],h=document.querySelector('.hero'),n=document.querySelector('.toc-wrap'),hb=function(){return h.getBoundingClientRect().bottom;};if(!S.length)return;
 if(n&&(!n.getBoundingClientRect().height||!n.textContent.trim()))n=null;
 if(h&&n){var l=n.querySelector('.toc-label')||n,q;for(var k=0;k<3;k++){q=edge(l);if(!q)break;var d=40-(q[0]-hb());if(Math.abs(d)<0.4)break;mt(n,d);}
  var last=function(){var z=edge(n);return z&&z[1];};var f=S[0];if(f.k==='d'||f.k!=='x'){set(MAIN,'padding-top','0px');set(MAIN,'margin-top','0px');fit(last,f,40);}}
 else if(h&&S[0].k!=='x'){set(MAIN,'padding-top','0px');fit(hb,S[0],S[0].k==='d'?40:K==='R'?66:40);}
 var bd=document.querySelector('.mc-band');if(bd){var nx=MAIN.nextElementSibling;while(nx&&nx.matches('script,style'))nx=nx.nextElementSibling;var L=S[S.length-1];if(nx&&(nx===bd||nx.contains(bd)))for(k=0;k<3;k++){var lb=bot(L);if(lb===null)break;d=(K==='R'?(L.k==='r'?60:66):40)-(bd.getBoundingClientRect().top-lb);if(Math.abs(d)<0.4)break;set(MAIN,'padding-bottom','0px');set(MAIN,'margin-bottom','0px');mt(nx,d);}}}
function level(){if(innerWidth<641)return;[].forEach.call(MAIN.querySelectorAll('.mm-float'),function(f){if(f.closest('blockquote')||CS(f).cssFloat==='none')return;var p=f.nextElementSibling;while(p&&p.matches('.mm-float,.mm-fspacer,script'))p=p.nextElementSibling;var i=f.querySelector('.pim');if(!p||!i||!p.textContent.trim())return;for(var k=0;k<3;k++){var q=edge(p);if(!q)return;var d=q[0]-i.getBoundingClientRect().top;if(Math.abs(d)<0.5||Math.abs(d)>60)return;var m=(parseFloat(CS(f).marginTop)||0)+d;set(f,'margin-top',m.toFixed(2)+'px');}});}
function run(){if(run.b)return;run.b=true;mine=true;try{for(var r=0;r<4;r++){CH=0;pass();level();if(!CH)break;}}finally{mine=false;run.b=false;if(MO)MO.takeRecords();}}
/* the older pages' own scripts write margins directly: this one runs again after them, at most 80 times */
var NR=0,MO=window.MutationObserver?new MutationObserver(function(){if(NR++<80)soon(40);}):null;if(MO)MO.observe(MAIN,{subtree:true,attributes:true,attributeFilter:['style']});
addEventListener('resize',function(){NR=0;[].forEach.call(MAIN.querySelectorAll('*'),function(e){if(e.__pt)e.__pt=0;});});
function soon(ms){clearTimeout(run.t);run.t=setTimeout(run,ms);}
window.__mmNow=function(){var o=[];streams().forEach(function(S,j){for(var i=0;i<S.length;i++)o.push([j,S[i].k,i?want(S[i-1],S[i]):null,i&&top(S[i])!==null&&bot(S[i-1])!==null?+(top(S[i])-bot(S[i-1])).toFixed(1):null,S[i].e.textContent.trim().slice(0,30)]);});return o;};
addEventListener('DOMContentLoaded',function(){run();soon(200);});addEventListener('load',function(){run();[400,1200,2500,4500].forEach(function(m){setTimeout(run,m);});});
addEventListener('resize',function(){soon(120);setTimeout(run,900);setTimeout(run,2200);});if(document.fonts)document.fonts.ready.then(function(){MC={};run();});
var pl=window.__mmAfterLayout;window.__mmAfterLayout=function(){if(pl)pl();soon(40);};if(window.ResizeObserver)new ResizeObserver(function(){soon(80);}).observe(MAIN);
})();</script>
