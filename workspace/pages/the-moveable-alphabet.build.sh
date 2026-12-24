#!/bin/bash
# Build command for 3.5.8 The Moveable Alphabet, 22 Dec 2026. Usage: bash pages/the-moveable-alphabet.build.sh bN
# 23 Dec 2026 16:48 (owner "yes"): title "Resources 8 - The Evolution of the Moveable Alphabet"; folder english-resources-8 (16:18 "I meant 8")
# Hero, menu and section as the English Resources pages (the English Curriculum's live hero and menu).
set -e
cd /home/claude/mm
B=${1:?build name, e.g. b1}
mkdir -p /home/claude/r8/build
python3 tools/build_page.py \
  --docx /home/claude/r8/src/3.5.8.docx --pdf /home/claude/r8/src/3.5.8.pdf \
  --template essay \
  --title "Resources 8 - The Evolution of the Moveable Alphabet" \
  --folder english-resources-8 \
  --menu-from /home/claude/r1/live/the-english-curriculum/index.html \
  --hero /home/claude/r1/src/hero/english-hero.jpg \
  --section-href /the-montessori-curriculum/ \
  --photos /home/claude/r8/faces/photos-final \
  --settings pages/the-moveable-alphabet.py \
  --out /home/claude/r8/build/$B > /home/claude/r8/build/$B.log 2>&1
tail -5 /home/claude/r8/build/$B.log
