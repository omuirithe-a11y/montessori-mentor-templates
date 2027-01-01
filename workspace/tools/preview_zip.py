#!/usr/bin/env python3
"""preview_zip.py PAGE BUILD_DIR - the build's zip made from the approved preview itself (30 Dec 2026: a page edited in place has no zip from the builder).
The preview plus the two copy-protection blocks, and only the images it uses. Needs BUILD_DIR/faces-final-check.txt beginning PASSED (the separate check of the final images), or the words NO FACES.
Then: tools/make_upload.py PAGE BUILD_DIR OUT_DIR."""
import sys,os,re,zipfile
R=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); page,bd=sys.argv[1:3]; pv=os.path.join(bd,'preview')
c=os.path.join(bd,'faces-final-check.txt')
if not os.path.exists(c) or not re.match(r'PASSED|NO FACES',open(c).read()): sys.exit('STOPPED: no passed separate check of the final images ('+c+')')
t=open(os.path.join(pv,'index.html'),encoding='utf-8',newline='').read(); pr=open(os.path.join(R,'templates','copy-protection.html'),encoding='utf-8').read()
css=re.search(r'<style id="mm-protect">.*?</style>',pr,re.S)[0]; js=re.search(r'<script id="mm-protect-js">.*?</script>',pr,re.S)[0]
i=t.index('</head>'); t2=t[:i]+css+t[i:]; i=t2.rindex('</body>'); t2=t2[:i]+js+t2[i:]
used=sorted(set(re.findall(r'(?<![A-Za-z0-9/.])images/[A-Za-z0-9_.-]+',t)))
with zipfile.ZipFile(os.path.join(bd,page+'.zip'),'w',zipfile.ZIP_DEFLATED) as z:
    z.writestr(page+'/index.html',t2)
    for f in used: z.write(os.path.join(pv,f),page+'/'+f)
print('ZIP MADE',len(used),'images')
