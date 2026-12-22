#!/bin/bash
# Build command for English Resources 5 (3.5.5), 22 Dec 2026. Usage: bash pages/english-resources-5.build.sh bN
# Hero, menu and section as Resources 1 and 2 (the English Curriculum's live hero and menu).
set -e
cd /home/claude/mm
B=${1:?build name, e.g. b1}
mkdir -p /home/claude/r5/build
python3 tools/build_page.py \
  --docx /home/claude/r5/src/3.5.5.docx --pdf /home/claude/r5/src/3.5.5.pdf \
  --template resources \
  --title "Resources 5 - The Pink, Blue and Green Series" \
  --folder english-resources-5 \
  --menu-from /home/claude/r1/live/the-english-curriculum/index.html \
  --hero /home/claude/r1/src/hero/english-hero.jpg \
  --section-href /the-montessori-curriculum/ \
  --no-faces "online printable cards (Foresight Montessori) and stock pictures, no classroom photos; owner 22 Dec 11:40: image 2 is an online image no blurring needed" \
  --settings pages/english-resources-5.py \
  --out /home/claude/r5/build/$B > /home/claude/r5/build/$B.log 2>&1
tail -5 /home/claude/r5/build/$B.log
