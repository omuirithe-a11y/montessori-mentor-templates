#!/bin/bash
# Build command for English Resources 3 (3.5.4), 22 Dec 2026. Usage: bash pages/english-resources-4.build.sh bN
# Word and PDF: Drive 3.5.4 Resources 4 - Reading (1SnQMiNrx3AzJN6UHWAV96wPD-AYI2aVk)
# Hero, menu and section as Resources 1 and 2 (the English Curriculum's live hero and menu).
# Faces: blurred by the agreed method; owner 22 Dec 15:09 "Resources 4 blurring approved. No need for further agents to check this".
set -e
cd /home/claude/mm
B=${1:?build name, e.g. b1}
mkdir -p /home/claude/r4/build
python3 tools/build_page.py \
  --docx /home/claude/r4/src/3.5.4.docx --pdf /home/claude/r4/src/3.5.4.pdf \
  --template resources \
  --title "Resources 4 - Reading" \
  --folder english-resources-4 \
  --menu-from /home/claude/r1/live/the-english-curriculum/index.html \
  --hero /home/claude/r1/src/hero/english-hero.jpg \
  --section-href /the-montessori-curriculum/ \
  --photos /home/claude/r4/faces/photos-final \
  --settings pages/english-resources-4.py \
  --out /home/claude/r4/build/$B > /home/claude/r4/build/$B.log 2>&1
tail -5 /home/claude/r4/build/$B.log
