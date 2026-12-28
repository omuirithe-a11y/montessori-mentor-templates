"""His Word file with the stamp he sent on 28 Dec 2026, 11:25 ("use that stamp"); the settings then put his whole picture, two-stamps.jpg, there (11:37) in place of image82.jpg (the Alamy one). usage: swap.py IN.docx OUT.docx"""
import sys, os, zipfile
a, b = sys.argv[1:]; new = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'image82.jpg'), 'rb').read(); k = 0
with zipfile.ZipFile(a) as z, zipfile.ZipFile(b, 'w', zipfile.ZIP_STORED) as o:
    for n in z.namelist():
        d = z.read(n)
        if n == 'word/media/image82.jpg': d = new; k += 1
        o.writestr(n, d)
assert k == 1
