"""Round 1 blurred images -> /home/claude/ma/photos-r1 under the Word names (as page.py handoff does), and the blurred hero. Originals are never changed."""
import os,json,shutil
from PIL import Image
M='/home/claude/mm/blur2/m_mag'; D='/home/claude/ma/photos-r1'; shutil.rmtree(D,ignore_errors=True); os.makedirs(D); n=t=0
F=json.load(open(M+'/faces.json'))
for f in os.listdir(M+'/media'):
    if f.endswith('.wdp'): continue
    if not any(not x.get('skipped') for x in F.get(f,{}).get('faces',[])): shutil.copyfile(M+'/media/'+f,D+'/'+f); continue
    s=M+'/images/'+os.path.splitext(f)[0]+'.jpg'; o=Image.open(M+'/media/'+f).getexif().get(274,1); e=os.path.splitext(f)[1].lower(); n+=1
    if o in (3,6,8) or e=='.png':
        b=Image.open(s).convert('RGB')
        if o in (3,6,8): b=b.transpose({3:Image.ROTATE_180,6:Image.ROTATE_90,8:Image.ROTATE_270}[o]); t+=1
        b.save(D+'/'+f,'PNG' if e=='.png' else 'JPEG',**({} if e=='.png' else {'quality':95}))
    else: shutil.copyfile(s,D+'/'+f)
    a,c=Image.open(D+'/'+f).size,Image.open(M+'/media/'+f).size
    if a!=c: print('size differs',f,a,c)
shutil.copyfile('/home/claude/mm/blur2/m_maghero/images/image1.jpg','/home/claude/ma/src/hero/hero.jpg'); print(n,'blurred',t,'turned back',len(os.listdir(D)),'files')
