#!/bin/bash
# Build command for The Three-Hour Cycle Resources (2.3.1), 25 Dec 2026. Usage: bash pages/the-three-hour-cycle-resources.build.sh bN
# Word: Drive 1tqr_EPev3ec3_wTm5sGsAiVLsCwIVi4o (ebfaa4cc...); PDF 1ujFbxdbEImjs2EsAbRKLKVPRGcdbooxw (4002d7c0...) as /home/claude/tr/src/2.3.1.docx/.pdf
# Menu: the live The Three-Hour Cycle page's with this page linked (/home/claude/tr/menu-ref.html). Hero: Montessori's diagram, Drive 1-Mjz8FHP5uLz3fjvNStXk6o59ufDnbT7 (src/hero.jpeg), as its parent page
# Images: the Word file's only picture is a divider line (623 x 2); it needs his word, pages/the-three-hour-cycle-resources-noblur.json
set -e
cd /home/claude/mm
P=the-three-hour-cycle-resources; B=${1:?build name}; D=/home/claude/tr
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/2.3.1.docx --pdf $D/src/2.3.1.pdf --template resources --title "The Uninterrupted Three-Hour Cycle Resources" --folder $P \
  --menu-from $D/menu-ref.html --hero $D/src/hero.jpeg --hero-pos "center 50%" --section-href /essential-elements/ --no-blur pages/$P-noblur.json \
  --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
tail -5 $D/build/$B.log
