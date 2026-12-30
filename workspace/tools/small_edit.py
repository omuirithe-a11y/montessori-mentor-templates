#!/usr/bin/env python3
"""small_edit.py - an edit made in the built page itself, in seconds (30 Dec 2026, owner 19:49-19:50: four images took eight minutes because the whole page was rebuilt).
  small_edit.py lock PAGE BUILD_DIR          the preview is with him: from now on build_page.py refuses to build PAGE again
  small_edit.py text PAGE "old words" "new"  the words must stand in the page exactly once
  small_edit.py image PAGE NNN FILE          image NNN replaced by FILE (faces already blurred); its shape on the page follows
Prints the files that changed: publish those and nothing else. Write the edit in pages/PAGE.py too, for a later rebuild."""
import sys, os, re, json
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); cmd, page = sys.argv[1:3]; L = os.path.join(R, 'records', 'starts', page + '.preview.json')
if cmd == 'lock': json.dump({'build': os.path.abspath(sys.argv[3])}, open(L, 'w')); print('LOCKED: edits go into', sys.argv[3]); sys.exit()
d = os.path.join(json.load(open(L))['build'], 'preview'); f = os.path.join(d, 'index.html'); h = open(f, encoding='utf-8', newline='').read(); ch = []
if cmd == 'text':
    a, b = sys.argv[3:5]; n = h.count(a)
    if n != 1: sys.exit('REFUSED: the words stand in the page %d times; give a longer piece' % n)
    h = h.replace(a, b); ch = ['index.html']
elif cmd == 'image':
    from PIL import Image, ImageOps
    no, src = sys.argv[3:5]; i = ImageOps.exif_transpose(Image.open(src)).convert('RGB')
    m = list(re.finditer(r'aspect-ratio:\s*([\d.]+)([^<]*<img[^>]*images/%s-480\.jpg)' % no, h))
    if not m: sys.exit('REFUSED: image %s not found in the page' % no)
    big = i.copy(); big.thumbnail((2900, 2900), Image.LANCZOS); big.save(os.path.join(d, 'images', no + '.jpg'), quality=90, optimize=True)
    i.thumbnail((480, 480), Image.LANCZOS); i.save(os.path.join(d, 'images', no + '-480.jpg'), quality=88, optimize=True)
    h = re.sub(r'aspect-ratio:\s*([\d.]+)([^<]*<img[^>]*images/%s-480\.jpg)' % no, lambda k: 'aspect-ratio:%.5f' % (big.width / big.height) + k[2], h); ch = ['index.html', 'images/%s.jpg' % no, 'images/%s-480.jpg' % no]
else: sys.exit(__doc__)
open(f, 'w', encoding='utf-8', newline='').write(h); print('CHANGED, publish only these:', *ch)
