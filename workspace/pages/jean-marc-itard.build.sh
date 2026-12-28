#!/bin/bash
# Build command for Jean-Marc Itard (7.8), Education template. Usage: bash pages/jean-marc-itard.build.sh bN
# Word: Drive 155HuMTU-QFcixBfw0hLRKE1J63XcWUR3 (5e52bfbd...); PDF 1LpUNJg8IZEYMRwoMX0AgVz6vernnkloa (208732f0...) into /home/claude/it/src as 7.8.docx, 7.8.pdf
# The full text of Adrienne Rich's poem (1973, in copyright) is left out: pages/jean-marc-itard-cut.py; told him 28 Dec
# menu-ref.html: pages/jean-marc-itard-menu.py. Images not blurred (owner 27 Dec 23:12)
set -e
cd /home/claude/mm
P=jean-marc-itard; B=${1:?build name}; D=/home/claude/it
mkdir -p $D/build; rm -rf $D/build/$B
[ -f $D/menu-ref.html ] || python3 pages/$P-menu.py
[ -f $D/src/7.8-cut.docx ] || python3 pages/$P-cut.py $D/src/7.8.docx $D/src/7.8-cut.docx
python3 tools/build_page.py --docx $D/src/7.8-cut.docx --pdf $D/src/7.8.pdf --template education --title "Jean-Marc Itard: The Father of Special Education" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/education-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-220 | tail -50
