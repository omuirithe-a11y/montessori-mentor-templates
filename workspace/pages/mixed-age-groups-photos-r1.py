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
# 30 Dec 19:41: his larger copies of four images (Word's were 28 to 160 KB), under the names the Word file uses; the three with children blurred (set magadd)
A='/home/claude/mm/blur2/m_magadd/images/'
for src,name in ((A+'image77.jpg','image77.png'),(A+'image79.jpg','image79.png'),(A+'image80.jpg','image80.jpeg'),('/mnt/user-data/uploads/c4898423-image.jpg','image1.jpeg')):
    i=Image.open(src).convert('RGB'); i.save(D+'/'+name,'PNG' if name.endswith('.png') else 'JPEG',**({} if name.endswith('.png') else {'quality':95})); print('his larger copy',name,i.size)
