/* owner 25 Dec 21:50 "Line 1 full name, Line 2 Sub-title": a title written on two lines stays on two lines; it is made smaller only where the screen is too narrow */
(function(){var h=document.querySelector('.hero h1');if(!h||!h.querySelector('br'))return;var n=h.querySelectorAll('br').length+1;
function fit(){h.style.removeProperty('font-size');var f=parseFloat(getComputedStyle(h).fontSize);for(var k=0;k<60&&f>14;k++){var l=parseFloat(getComputedStyle(h).lineHeight);if(h.getBoundingClientRect().height<=l*(n+.5))break;f-=.5;h.style.setProperty('font-size',f+'px','important');}}
fit();if(document.fonts&&document.fonts.ready)document.fonts.ready.then(fit);addEventListener('load',fit);addEventListener('resize',fit);})();
