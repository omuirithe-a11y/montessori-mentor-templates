#!/bin/bash
# Build command for English Resources 6 (3.5.6), 22 Dec 2026. Usage: bash pages/english-resources-6.build.sh bN
# Hero, menu and section as Resources 1 and 2 (the English Curriculum's live hero and menu).
set -e
cd /home/claude/mm
B=${1:?build name, e.g. b1}
mkdir -p /home/claude/r6/build
python3 tools/build_page.py \
  --docx /home/claude/r6/src/3.5.6.docx --pdf /home/claude/r6/src/3.5.6.pdf \
  --template resources \
  --title "Resources 6 - Handwriting and Cursive" \
  --folder english-resources-6 \
  --menu-from /home/claude/r1/live/the-english-curriculum/index.html \
  --hero /home/claude/r1/src/hero/english-hero.jpg \
  --section-href /the-montessori-curriculum/ \
  --no-faces "a diagram and two stock pictures, no people" \
  --settings pages/english-resources-6.py \
  --out /home/claude/r6/build/$B > /home/claude/r6/build/$B.log 2>&1
tail -5 /home/claude/r6/build/$B.log
