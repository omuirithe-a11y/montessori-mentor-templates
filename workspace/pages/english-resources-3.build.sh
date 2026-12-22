#!/bin/bash
# Build command for English Resources 3 (3.5.3), 22 Dec 2026. Usage: bash pages/english-resources-3.build.sh bN
# Word and PDF: Drive 3.5.3 Resources 3 - Keys to Literacy (1EIKZ6-ZifxRkiWpzjBzX9dd8kNf-tt3c)
# Hero, menu and section as Resources 1 and 2 (the English Curriculum's live hero and menu).
# Faces: blurred by the agreed method; owner 22 Dec 10:28 "approved" (no changes); separate pixel check after her answer 10:37 (pass).
set -e
cd /home/claude/mm
B=${1:?build name, e.g. b1}
mkdir -p /home/claude/r3/build
python3 tools/build_page.py \
  --docx /home/claude/r3/src/3.5.3.docx --pdf /home/claude/r3/src/3.5.3.pdf \
  --template resources \
  --title "Resources 3 - Keys to Literacy" \
  --folder english-resources-3 \
  --menu-from /home/claude/r1/live/the-english-curriculum/index.html \
  --hero /home/claude/r1/src/hero/english-hero.jpg \
  --section-href /the-montessori-curriculum/ \
  --photos /home/claude/r3/faces/photos-final \
  --settings pages/english-resources-3.py \
  --out /home/claude/r3/build/$B > /home/claude/r3/build/$B.log 2>&1
tail -5 /home/claude/r3/build/$B.log
