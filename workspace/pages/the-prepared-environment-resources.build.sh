#!/bin/bash
# Build command for The Prepared Environment Resources (2.2.1), 24 Dec 2026. Usage: bash pages/the-prepared-environment-resources.build.sh bN
# Word: Drive 1CbREEfJOFbGdBiYdluuwPOP_uQplh5Kh (40177091...); PDF: 13mIzN0MuJiDIXTl5YvwVn6gKR7I78Arw (9541d3b1...)
# Menu: the live menu without Resources 8 (his menu update of 24 Dec), with this page linked (/home/claude/per/menu-ref.html).
# Hero and menu: the live The Prepared Environment page (its parent page). Faces: none blurred, owner 24 Dec 15:46 (pages/the-prepared-environment-resources-noblur.json)
set -e
cd /home/claude/mm
B=${1:?build name, e.g. b1}; S=${2-pages/the-prepared-environment-resources.py}
mkdir -p /home/claude/per/build
python3 tools/build_page.py \
  --docx /home/claude/per/src/2.2.1.docx --pdf /home/claude/per/src/2.2.1.pdf \
  --template resources \
  --title "The Prepared Environment Resources" \
  --folder the-prepared-environment-resources \
  --menu-from /home/claude/per/menu-ref.html \
  --hero /home/claude/per/src/hero/hero.jpg --hero-pos "center 22%" \
  --section-href /essential-elements/ \
  --no-blur pages/the-prepared-environment-resources-noblur.json \
  ${S:+--settings $S} \
  --out /home/claude/per/build/$B > /home/claude/per/build/$B.log 2>&1
tail -5 /home/claude/per/build/$B.log
