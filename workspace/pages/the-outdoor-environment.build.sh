#!/bin/bash
# Build command for The Outdoor Environment (2.2.3), 24 Dec 2026. Usage: bash pages/the-outdoor-environment.build.sh bN
# Faces approved 24 Dec 23:15 ("approved. no edits").
set -e
cd /home/claude/mm
B=${1:?build name}
python3 tools/build_page.py \
  --docx /home/claude/oe/src/2.2.3.docx --pdf /home/claude/oe/src/2.2.3.pdf \
  --template resources --title "The Outdoor Environment" --folder the-outdoor-environment \
  --menu-from /home/claude/oe/menu-ref.html \
  --hero /home/claude/oe/hero.jpg --hero-pos "center 50%" --section-href /essential-elements/ \
  --photos /home/claude/oe/ff/faces/photos-final \
  --settings pages/the-outdoor-environment.py --out /home/claude/oe/build/$B > /home/claude/oe/build/$B.log 2>&1 || true
tail -5 /home/claude/oe/build/$B.log
