#!/bin/bash
# Build command for The Intellectual Roots of the Montessori Method (7.1.1), 25 Dec 2026. Usage: bash pages/the-intellectual-roots-of-the-montessori-method.build.sh bN
# Word: Drive 1QcAjYmpGccgExDh3qQ4hZQrbVMiwGhnd (a47115df...); PDF 1ceskO0ax5ZdfEt5qIwWZcInED_Utek5r (10725623...)
# Menu: the live menu (Anji Play, 25 Dec) with this page linked. Hero: the Education section's six rotating images, from the live The History of Education (heroes/education)
# Images: not blurred (owner 25 Dec 10:13 "confirmed")
set -e
cd /home/claude/mm
P=the-intellectual-roots-of-the-montessori-method; B=${1:?build name}; D=/home/claude/roots; H=heroes/education
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/7.1.1.docx --pdf $D/src/7.1.1.pdf --template essay --title "The Intellectual Roots of the Montessori Method" --folder $P \
  --menu-from $D/menu-ref.html --hero $H/hero.jpg --hero-pos "center 50%" --section-href /the-history-of-education/ --no-blur pages/$P-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
cp $H/hero*.jpg $D/build/$B/preview/images/; cp $H/hero*.jpg $D/build/$B/hostinger/$P/images/
rm $D/build/$B/$P.zip; (cd $D/build/$B/hostinger && zip -qr ../$P.zip $P)
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
