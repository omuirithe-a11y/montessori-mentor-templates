"""Round 1 blurred image -> /home/claude/op/photos-r1 under the Word names: image31.JPG blurred (set opgirl, three faces), the others as they are. Originals are never changed."""
import shutil
from PIL import Image
D='/home/claude/op/photos-r1'; shutil.rmtree(D,True); shutil.copytree('/home/claude/op/media',D); Image.open('/home/claude/mm/blur2/m_op/images/image31.jpg').convert('RGB').save(D+'/image31.JPG','JPEG',quality=95)
