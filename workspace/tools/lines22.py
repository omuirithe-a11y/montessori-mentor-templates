"""27 Dec 2026, owner 10:02: "use 22 everywhere. and 30 between paragraphs" (lines of text 22 apart on every page, paragraphs 30). usage: lines22.py IN OUT; also used by fix_week_27dec.py"""
import sys, re
W = 'owner 27 Dec 2026 10:02 "use 22 everywhere. and 30 between paragraphs"'
SEL = 'p:not(.mm-gl):not(.mm-cap),li,div.micro-label,.res-item,.res-title,h3.material-name,table td,table th'
def css():
    f = lambda px: ','.join('html body main ' + x for x in SEL.split(',')) + '{line-height:%spx !important}' % px
    return '<style id="mm-lines22">/* ' + W + ': 22 between lines of text (quotations keep their own 20) */' + f(34) + '@media (max-width:640px){' + f(33) + '}html body main li>p{margin-top:8px !important;margin-bottom:8px !important}</style>'
def set22(s):
    if 'id="mm-lines22"' in s: return s
    i = s.index('</head>'); s = s[:i] + css() + s[i:]
    if '<script id="mm-kind-gaps-js">' in s: s = s.replace('</head>', '<style id="mm-toc22">/* agents 27 Dec 2026: a contents entry on two lines has 22 between them too; the entries keep their places */@media (min-width:641px){html body .toc-wrap .toc-grid li,html body .toc-wrap .toc-grid li a{line-height:34px !important}html body .toc-wrap .toc-grid li{margin-bottom:%s !important}}</style></head>' % ('5.7px' if 'id="mm-org-rule-js"' in s else '1.7px'), 1)
    if '<script id="mm-kind-gaps-js">' in s:                      # Resources
        a = s.index('<script id="mm-kind-gaps-js">'); b = s.index('</script>', a); k = s[a:b]
        k, n = re.subn(r'(set\((?:next\([a-z]+\)|k|li),)25\)', r'\g<1>22)', k)
        o = "    [].forEach.call(m.querySelectorAll('.res-entry'),function(en){var kids="
        k = k.replace(o, """    /* """ + W + """: 30 between paragraphs - two paragraphs of text (80 letters or more each) one after the other in an entry, and any two outside an entry; short lines of one entry stay 22 */
    function para(e){return e&&e.matches('p')&&!e.matches('.mm-gl,.mm-hanglab,.mm-twocap,.mm-tlist')&&!onlyBlue(e)&&share(e,bold)<0.9&&share(e,under)<0.9&&nz(e.textContent);}
    function blueFirst(e){var w=document.createTreeWalker(e,4),n;while((n=w.nextNode()))if(n.data.trim())return getComputedStyle(n.parentElement).color==='rgb(4, 50, 255)';return false;}   /* agents 27 Dec: a paragraph that opens with its blue title keeps the 40 it was given */
    function onlyBlue(e){return share(e,function(x){return getComputedStyle(x).color==='rgb(4, 50, 255)';})>=0.9;}
    [].forEach.call(m.querySelectorAll('p'),function(e){if(e.closest('blockquote,figure,.mm-float,table'))return;var pv=e.previousElementSibling;while(pv&&pv.matches('.mm-float,script'))pv=pv.previousElementSibling;if(!para(e)||!para(pv))return;var g=parseFloat(e.getAttribute('data-gap'));
      if(e.closest('.res-entry')){if(nz(e.textContent).length<80||nz(pv.textContent).length<80)return;if((g===40&&blueFirst(e))||e.matches('.mm-cl')&&pv.matches('.mm-cl')){if(e.matches('.mm-cl'))e.setAttribute('data-gap','22');return;}if(isNaN(g)||g<46)e.setAttribute('data-gap','30');}else if(e.matches('.mm-cl')&&pv.matches('.mm-cl'))e.setAttribute('data-gap','22');else if(isNaN(g)||(g>30&&g<46))e.setAttribute('data-gap',nz(e.textContent).length<80&&nz(pv.textContent).length<80?'22':'30');/* agents 27 Dec: short lines one under the other are lines (22), not paragraphs */});
    /* agents 27 Dec 2026: between entries 40 (owner 3 Nov 19:32) also where an entry opens with a blue title or follows a plain paragraph; blue lines on their own outside an entry 40 (25 Dec 07:40) */
    [].forEach.call(m.querySelectorAll('.res-entry > .res-item:first-child,.res-entry > p:first-child'),function(e){var pv=e.parentElement.previousElementSibling;if(pv&&(pv.matches('.res-entry')||(pv.matches('p:not(.mm-gl)')&&nz(pv.textContent))))set(e,pv.matches('p.mm-ul')?22:40);});
    [].forEach.call(m.querySelectorAll('section > p + p'),function(e){if(onlyBlue(e)&&nz(e.textContent)&&nz(e.previousElementSibling.textContent)&&!e.previousElementSibling.matches('.mm-gl'))set(e,40);});
""" + o); k = k.replace("if(b&&b.matches('.mm-row,.mm-float,figure'))continue;", "if(b&&(b.matches('.mm-row,figure')||(b.matches('.mm-float')&&getComputedStyle(b).float==='none')))continue;/* agents 27 Dec 2026: a line after an image that stands beside the text keeps the 22 to the line above */"); s = s[:a] + k + s[b:]
        a = s.find('<main'); s = s[:a] + s[a:].replace(' data-gap="25"', ' data-gap="22"')
    s, n = re.subn(r"(\(function\(\)\{var G=)36(,cv=)", r"\g<1>30\2", s)      # Education: 36 between paragraphs until now
    s = s.replace('!imgOnly(y))return 18;', '!imgOnly(y))return 22;')           # essays: under a blue sub-heading, as between the lines of text
    return s
if __name__ == '__main__':
    s = open(sys.argv[1], encoding='utf-8', newline='').read(); t = set22(s); open(sys.argv[2], 'w', encoding='utf-8', newline='').write(t); print('set' if t != s else 'same', sys.argv[2])
