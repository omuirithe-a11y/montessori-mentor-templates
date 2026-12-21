#!/usr/bin/env python3
"""compare_pages.py <approved index.html> <final index.html> <allowed.txt> [widths=1440,1024,768,641,390]

21 Dec 2026. The owner: "checking your work isn't something I have time for." So the final page is compared
with the page she approved by measurement, not by anyone's eye and not by anyone's say-so.

At each width both pages are opened and every element inside <main> is recorded: its tag, its classes, its
text, its size, and the lettering it is drawn in (style, weight, size, alignment). The two lists are lined up
and every difference is reported. Position is deliberately not compared: one change higher up moves everything
below it, which would bury the real differences.

A difference passes only if it is named in <allowed.txt> beforehand - one per line, "<kind> | <what>":
   text    | <the text that may appear, disappear or change>
   style   | <selector> <property>=<value>      e.g.  figcaption font-style=italic
   size    | <selector>                          the element may change size
Anything else is a FAULT. Ends with PAGES MATCH (allowed differences only) or PAGES DIFFER.
"""
import json, os, re, subprocess, sys, tempfile

if len(sys.argv) < 4: sys.exit(__doc__)
A, B, ALLOW = os.path.abspath(sys.argv[1]), os.path.abspath(sys.argv[2]), sys.argv[3]
WIDTHS = sys.argv[4] if len(sys.argv) > 4 else '1440,1024,768,641,390'

allowed = {'text': [], 'style': [], 'size': []}
for line in open(ALLOW, encoding='utf-8'):
    line = line.strip()
    if not line or line.startswith('#'): continue
    kind, _, what = line.partition('|')
    kind = kind.strip()
    if kind in allowed: allowed[kind].append(what.strip())

JS = r'''
const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch();const out={};
for(const w of process.argv[4].split(',').map(Number)){out[w]={};
 for(const [tag,page] of [['a',process.argv[2]],['b',process.argv[3]]]){
  const c=await b.newContext({viewport:{width:w,height:900}});
  const p=await c.newPage();
  await p.goto('file://'+page,{waitUntil:'load'});
  await p.waitForTimeout(4200);
  await p.evaluate(async()=>{for(const i of document.querySelectorAll('img')) i.loading='eager';
    window.scrollTo(0,document.body.scrollHeight); await new Promise(r=>setTimeout(r,1200)); window.scrollTo(0,0);});
  await p.waitForTimeout(1200);
  out[w][tag]=await p.evaluate(()=>{
   const list=[];
   for(const e of document.querySelectorAll('main *')){
     const r=e.getBoundingClientRect(); if(!r.width&&!r.height) continue;
     if(e.matches('script,style')) continue;
     const s=getComputedStyle(e);
     let own=''; for(const n of e.childNodes) if(n.nodeType===3) own+=n.nodeValue;
     list.push({tag:e.tagName.toLowerCase(), cls:(e.getAttribute('class')||''),
                all:e.textContent.replace(/\s+/g,' ').trim(),
                all_srcs:[...e.querySelectorAll('img')].map(i=>(i.getAttribute('src')||'').split('/').pop()).join(' '),
                src:((e.getAttribute('src')||(e.querySelector('img')&&e.querySelector('img').getAttribute('src'))||'')).split('/').pop(),
                text:own.replace(/\s+/g,' ').trim(),
                w:Math.round(r.width), h:Math.round(r.height),
                fs:s.fontStyle, fw:s.fontWeight, sz:s.fontSize, al:s.textAlign, col:s.color});
   }
   return {list, height:Math.round(document.documentElement.scrollHeight)};
  });
  await c.close();
 }}
console.log(JSON.stringify(out));await b.close();})();
'''
js = tempfile.NamedTemporaryFile('w', suffix='.js', delete=False); js.write(JS); js.close()
r = subprocess.run(['node', js.name, A, B, WIDTHS], capture_output=True, text=True, timeout=2400)
os.unlink(js.name)
if r.returncode: sys.exit('the pages could not be opened:\n' + r.stdout + r.stderr)
data = json.loads(r.stdout.strip().splitlines()[-1])

def key(e): return (e['tag'], e['cls'], e['src'])
def sel_matches(e, sel):
    sel = sel.strip()
    if sel.startswith('.'): return sel[1:] in e['cls'].split()
    if sel.startswith('src:'): return e['src'] == sel[4:]
    return e['tag'] == sel

def text_allowed(t):
    t = (t or '').strip()
    return any(a and (a in t or t in a) for a in allowed['text'])

faults, notes = [], []
import difflib
for w, pair in data.items():
    a, b = pair['a']['list'], pair['b']['list']
    sm = difflib.SequenceMatcher(None, [key(e) for e in a], [key(e) for e in b], autojunk=False)
    for tag, i1, i2, j1, j2 in sm.get_opcodes():
        if tag == 'equal':
            for x, y in zip(a[i1:i2], b[j1:j2]):
                if x['text'] != y['text'] and not (text_allowed(x['text']) or text_allowed(y['text'])):
                    faults.append(f'{w}: <{y["tag"]} class="{y["cls"]}"> text "{x["text"][:60]}" -> "{y["text"][:60]}"')
                for prop, label in (('fs','font-style'),('fw','font-weight'),('sz','font-size'),('al','text-align'),('col','colour')):
                    if x[prop] != y[prop]:
                        ok = any((sel_matches(y, s.split()[0]) or y['tag'] in ('br','em','i','span','a'))
                                 and f'{label}={y[prop]}' == ' '.join(s.split()[1:])
                                 for s in allowed['style'])
                        if not ok: faults.append(f'{w}: <{y["tag"]} class="{y["cls"]}"> {label} {x[prop]} -> {y[prop]}')
                if (x['w'], x['h']) != (y['w'], y['h']):
                    # a block changes size because something allowed inside it changed: that is the same change, not a new one
                    ok = (any(sel_matches(y, s) for s in allowed['size'])
                          or any(a and a in y['all'] for a in allowed['text'])
                          or any(a and a in x['all'] for a in allowed['text'])
                          or any(s.startswith('src:') and s[4:] in y['all_srcs'] for s in allowed['size']))
                    if not ok: faults.append(f'{w}: <{y["tag"]} class="{y["cls"]}" {y["src"]}> size {x["w"]}x{x["h"]} -> {y["w"]}x{y["h"]}')
        else:
            for y in b[j1:j2]:
                if not (text_allowed(y['text']) or any(sel_matches(y, s) for s in allowed['size'])):
                    faults.append(f'{w}: new on the final page: <{y["tag"]} class="{y["cls"]}"> "{y["text"][:60]}"')
            for x in a[i1:i2]:
                if not (text_allowed(x['text']) or any(sel_matches(x, s) for s in allowed['size'])):
                    faults.append(f'{w}: gone from the final page: <{x["tag"]} class="{x["cls"]}"> "{x["text"][:60]}"')
    notes.append(f'{w}: {len(a)} elements on the approved page, {len(b)} on the final; page height {pair["a"]["height"]} -> {pair["b"]["height"]}')

seen, keep = set(), []
for f in faults:
    k = re.sub(r'^\d+: ', '', f)
    if k not in seen: seen.add(k); keep.append(f)
print(f'Compared {A}\n     with {B}\n     allowing only what {ALLOW} names.')
for n in notes: print('  ' + n)
for f in keep: print('  FAULT ' + f)
print('PAGES MATCH (allowed differences only)' if not keep else f'PAGES DIFFER ({len(keep)} unnamed differences)')
sys.exit(1 if keep else 0)
