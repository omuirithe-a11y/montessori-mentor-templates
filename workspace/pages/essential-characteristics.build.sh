#!/bin/bash
# Build command for Essential Characteristics (2.2.2), 24 Dec 2026. Usage: bash pages/essential-characteristics.build.sh bN
# Menu: the live menu without Resources 8, with The Prepared Environment Resources and this page linked (/home/claude/ec2/menu-ref.html). Hero: The Prepared Environment's (live).
set -e
cd /home/claude/mm
B=${1:?build name, e.g. b1}
mkdir -p /home/claude/ec2/build
# five of his seven headings are blue 181EE9, two 0432FF; the converter knows a heading by 0432FF. A working copy with one blue; his file is not touched
python3 - <<'P'
import zipfile
a=zipfile.ZipFile('/home/claude/ec2/src/2.2.2.docx'); b=zipfile.ZipFile('/home/claude/ec2/2.2.2-one-blue.docx','w',zipfile.ZIP_DEFLATED)
for n in a.namelist():
    d=a.read(n); b.writestr(n, d.replace(b'181EE9',b'0432FF') if n=='word/document.xml' else d)
b.close()
P
python3 tools/build_page.py \
  --docx /home/claude/ec2/2.2.2-one-blue.docx --pdf /home/claude/ec2/src/2.2.2.pdf \
  --template essay \
  --title "Essential Characteristics of the Prepared Environment" \
  --folder essential-characteristics \
  --menu-from /home/claude/ec2/menu-ref.html \
  --hero /home/claude/per/src/hero/hero.jpg --hero-pos "center 22%" \
  --section-href /essential-elements/ \
  --no-faces "no images in the Word file" \
  --settings pages/essential-characteristics.py \
  --out /home/claude/ec2/build/$B > /home/claude/ec2/build/$B.log 2>&1
tail -5 /home/claude/ec2/build/$B.log
