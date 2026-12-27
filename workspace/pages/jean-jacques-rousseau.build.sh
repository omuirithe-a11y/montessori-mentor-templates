#!/bin/bash
# Build command for Jean-Jacques Rousseau (7.5), Education template. Usage: bash pages/jean-jacques-rousseau.build.sh bN
# Word: Drive 1HLipZ00WUOG1tuInWkySgcxILmxSW69n (a5d4d994...); PDF 1EHCEX1IYxmy06YJQE39jF371k8AbbCv8 (4db66a3b...)
# menu-ref.html = final-27dec/comenius with John Locke and Jean-Jacques Rousseau linked. Images not blurred (owner 27 Dec 21:43 "yes")
set -e
cd /home/claude/mm
P=jean-jacques-rousseau; B=${1:?build name}; D=/home/claude/jr
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/7.5.docx --pdf $D/src/7.5.pdf --template education --title "Jean-Jacques Rousseau: A Revolutionary Approach to Education" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/$P-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
