#!/bin/bash
# Build command for Johann Heinrich Pestalozzi (7.6), Education template. Usage: bash pages/johann-heinrich-pestalozzi.build.sh bN
# Word: Drive 1J7JWo7eDquMKp-FSd3o_JtYA4WdeuryW (133e3696...); PDF 1aSRWgGAKXu7drtWGfqUOjmblNA2h2XPE (ff378bda...)
# menu-ref.html = final-27dec/comenius with John Locke, Jean-Jacques Rousseau and Johann Pestalozzi linked. Images not blurred (owner 27 Dec 23:12)
set -e
cd /home/claude/mm
P=johann-heinrich-pestalozzi; B=${1:?build name}; D=/home/claude/pz
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/7.6.docx --pdf $D/src/7.6.pdf --template education --title "Johann Heinrich Pestalozzi: The Father of Pedagogy" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/education-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
