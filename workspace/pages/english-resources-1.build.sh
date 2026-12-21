#!/bin/bash
# Build command for English Resources 1 (3.5.1), 21 Dec 2026. Usage: bash pages/english-resources-1.build.sh bN
# Word: Drive 1EAr5tAFTAhr2Hf1HzNr07nJMnD3gGPHP (c25801a0...); PDF: 1khYAJLjuM92mKPkEkmKRJ3qSOAGahCMM (a1de4bbe...)
# Hero: The English Curriculum's live hero (images/hero.jpg, sha256 fac3c792...) - Curriculum resources pages take their parent page's hero (curriculum-scope-and-sequence-resources = the-montessori-curriculum)
# Menu: the live The English Curriculum page. No images in the Word file: no faces step.
set -e
cd /home/claude/mm
B=${1:?build name, e.g. b1}
mkdir -p /home/claude/r1/build
python3 tools/build_page.py \
  --docx /home/claude/r1/src/3.5.1.docx --pdf /home/claude/r1/src/3.5.1.pdf \
  --template resources \
  --title "Resources 1 - Curriculum/Scope and Sequence, Montessori" \
  --folder english-resources-1 \
  --menu-from /home/claude/r1/live/the-english-curriculum/index.html \
  --hero /home/claude/r1/src/hero/english-hero.jpg \
  --section-href /the-montessori-curriculum/ \
  --no-faces "no images in the Word file" \
  --settings pages/english-resources-1.py \
  --out /home/claude/r1/build/$B > /home/claude/r1/build/$B.log 2>&1
tail -5 /home/claude/r1/build/$B.log
