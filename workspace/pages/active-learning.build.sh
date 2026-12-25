#!/bin/bash
# Build command for Active Learning (7.1.2), 25 Dec 2026. Usage: bash pages/active-learning.build.sh bN
# Word: Drive 1_a6R4L6c3Wa06QxLi9HUrDy6GJwpIfl_ (16b8b74f...); PDF 1UVq9pXTzkU5DRxzsMxN6Lr_ZPo7xlvkq (409d55f9...)
# Menu: the live menu (The Intellectual Roots, 25 Dec) with this page linked. Hero: the Education section's six rotating images, from the live The History of Education (heroes/education)
# Images: not blurred (owner 25 Dec 11:42 "confirmed. no blurring needed on this page")
set -e
cd /home/claude/mm
P=active-learning; B=${1:?build name}; D=/home/claude/al; H=heroes/education
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/7.1.2.docx --pdf $D/src/7.1.2.pdf --template essay --title "Learning by Doing: The Foundations of Active Learning" --folder $P \
  --menu-from $D/menu-ref.html --hero $H/hero.jpg --hero-pos "center 50%" --section-href /the-history-of-education/ --no-blur pages/$P-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
cp $H/hero*.jpg $D/build/$B/preview/images/; cp $H/hero*.jpg $D/build/$B/hostinger/$P/images/
rm $D/build/$B/$P.zip; (cd $D/build/$B/hostinger && zip -qr ../$P.zip $P)
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
