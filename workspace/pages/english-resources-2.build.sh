#!/bin/bash
# Build command for English Resources 2 (3.5.2), 21 Dec 2026. Usage: bash pages/english-resources-2.build.sh bN
# Word: Drive sent in the chat 21 Dec 16:24 (bf134800...); PDF: 1vgMz7PGrsvC7ZDiUKO73gD7DRGIyFNLJ
# Hero: The English Curriculum's live hero (images/hero.jpg, sha256 fac3c792...) - Curriculum resources pages take their parent page's hero (curriculum-scope-and-sequence-resources = the-montessori-curriculum)
# Menu: the live The English Curriculum page. No images in the Word file: no faces step.
set -e
cd /home/claude/mm
B=${1:?build name, e.g. b1}
mkdir -p /home/claude/r2/build
python3 tools/build_page.py \
  --docx /home/claude/r2/src/3.5.2.docx --pdf /home/claude/r2/src/3.5.2.pdf \
  --template resources \
  --title "Resources 2 - Oral Language" \
  --folder english-resources-2 \
  --menu-from /home/claude/r1/live/the-english-curriculum/index.html \
  --hero /home/claude/r1/src/hero/english-hero.jpg \
  --section-href /the-montessori-curriculum/ \
  --no-blur pages/english-resources-2-noblur.json \
  --settings pages/english-resources-2.py \
  --out /home/claude/r2/build/$B > /home/claude/r2/build/$B.log 2>&1
tail -5 /home/claude/r2/build/$B.log
