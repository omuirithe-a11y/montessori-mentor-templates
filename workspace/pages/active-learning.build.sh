#!/bin/bash
# Build command for Active Learning (7.1.2). Usage: bash pages/active-learning.build.sh bN
# 25 Dec 2026 22:45: built from the Education template (his words 22:42: the four pages together, "quick formatting changes")
# Word: Drive 1_a6R4L6c3Wa06QxLi9HUrDy6GJwpIfl_ (16b8b74f...); PDF 1UVq9pXTzkU5DRxzsMxN6Lr_ZPo7xlvkq (409d55f9...)
# Menu: menu-ref.html is this page's own live index.html
# Images: not blurred (owner 25 Dec 11:42 "confirmed. no blurring needed on this page")
set -e
cd /home/claude/mm
P=active-learning; B=${1:?build name}; D=/home/claude/al
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/7.1.2.docx --pdf $D/src/7.1.2.pdf --template education --title "Active Learning" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/$P-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
