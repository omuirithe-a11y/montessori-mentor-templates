"""After the build of Loose Parts: 22 under a red name without its line (Play KX, 2 Jan 2027, 21:07), as on 7.6 Pestalozzi (28 Dec 2026, 07:59). usage: loose-parts-post.py PREVIEW_DIR"""
import sys
f = sys.argv[1] + '/index.html'; h = open(f, encoding='utf-8', newline='').read()
N = "if(x.matches('h2:is(.mm-hc-EE0000,.mm-hc-00B050):not(.mm-noline)'))return 30;"; assert h.count(N) == 1
open(f, 'w', encoding='utf-8', newline='').write(h.replace(N, N + "/* 2 Jan 2027: 22 under a red name without its line, as on 7.6 */if(x.matches('h2.mm-noline'))return 22;"))
