"""After the build: the Play section's five turning hero images, as on 4.1 Types of Play (its own divs, style and script). usage: outdoor-play-varieties-hero.py PREVIEW_DIR"""
import sys, re, gzip, shutil, os
d = sys.argv[1]; f = d + '/index.html'; h = open(f, encoding='utf-8', newline='').read(); s = gzip.open('/home/claude/mm/pages/final-27dec/play-varieties-and-characteristics.html.gz', 'rt', encoding='utf-8').read()
dv = ''.join(re.findall(r'<div class="mm-hs"[^>]*></div>', s)); assert dv.count('mm-hs') == 4
css = ''.join(re.findall(r'\.hero>\.mm-hs(?:\.on)?\{[^}]*\}', s)); js = next(x for x in re.findall(r'<script>.*?</script>', s, re.S) if ".hero>.mm-hs'" in x and len(x) < 900)
assert '<div class="mm-hs"' not in h; m = re.search(r'<div class="hero"[^>]*>', h); h = h[:m.end()] + dv + h[m.end():]
h = h.replace('</head>', '<style id="mm-hero-turn">' + css + '</style></head>', 1); i = h.rindex('</body>'); h = h[:i] + js + h[i:]
open(f, 'w', encoding='utf-8', newline='').write(h)
for n in ('hero', 'hero-2', 'hero-3', 'hero-4', 'hero-5'): shutil.copyfile('/home/claude/mm/heroes/play/%s.jpg' % n, d + '/images/%s.jpg' % n)
print('hero: five images')
