#!/bin/bash
# Build command for The Intellectual Roots of the Montessori Method (7.1.1). Usage: bash pages/the-intellectual-roots-of-the-montessori-method.build.sh bN
# 25 Dec 2026 22:45: built from the Education template (his words 22:42: the four pages together, "quick formatting changes")
# Word: Drive 1QcAjYmpGccgExDh3qQ4hZQrbVMiwGhnd (a47115df...); PDF 1ceskO0ax5ZdfEt5qIwWZcInED_Utek5r (10725623...)
# Menu: menu-ref.html is this page's own live index.html
# Images: not blurred (owner 25 Dec 10:13 "confirmed")
set -e
cd /home/claude/mm
P=the-intellectual-roots-of-the-montessori-method; B=${1:?build name}; D=/home/claude/ir
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/7.1.1.docx --pdf $D/src/7.1.1.pdf --template education --title "The Intellectual Roots of the Montessori Method" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/$P-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
