"""Round 1 blurred images -> /home/claude/pr/photos-r1 under the Word names: image1.jpg blurred (set play), the other nine as they are. Originals are never changed."""
import os,shutil
from PIL import Image
M='/home/claude/mm/blur2/m_play'; D='/home/claude/pr/photos-r1'; shutil.rmtree(D,ignore_errors=True); shutil.copytree(M+'/media',D)
i=Image.open(M+'/images/image1.jpg').convert('RGB'); assert i.size==Image.open(M+'/media/image1.jpg').size; i.save(D+'/image1.jpg','JPEG',quality=95); print(sorted(os.listdir(D)))
