#!/bin/bash
# Build command for English Resources 7 (3.5.7), 21 Dec 2026. Usage: bash pages/english-resources-7.build.sh bN
# Word: Drive 1NtYYQgmDAFXBcO8_Z0QPnARlz6ybldEE (be758e8d...); PDF: 1Fx9nhmQb6ZCIznszPqych38wfhxc6U1s (4b908fd7...)
# Hero: The English Curriculum's live hero (images/hero.jpg, sha256 fac3c792...) - Curriculum resources pages take their parent page's hero (curriculum-scope-and-sequence-resources = the-montessori-curriculum)
# Menu: the live The English Curriculum page. No images in the Word file: no faces step.
set -e
cd /home/claude/mm
B=${1:?build name, e.g. b1}
mkdir -p /home/claude/r7/build
python3 tools/build_page.py \
  --docx /home/claude/r7/src/3.5.7.docx --pdf /home/claude/r7/src/3.5.7.pdf \
  --template resources \
  --title "Resources 7 - Research" \
  --folder english-resources-7 \
  --menu-from /home/claude/r1/live/the-english-curriculum/index.html \
  --hero /home/claude/r1/src/hero/english-hero.jpg \
  --section-href /the-montessori-curriculum/ \
  --no-faces "no images in the Word file" \
  --no-toc \
  --settings pages/english-resources-7.py \
  --out /home/claude/r7/build/$B > /home/claude/r7/build/$B.log 2>&1
tail -5 /home/claude/r7/build/$B.log
