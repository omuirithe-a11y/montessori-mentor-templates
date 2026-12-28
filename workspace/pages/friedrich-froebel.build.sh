#!/bin/bash
# Build command for Friedrich Froebel (7.7), Education template. Usage: bash pages/friedrich-froebel.build.sh bN
# Word: Drive 1IRQM75-B0asyUYxhk9cu_uH0uewYX7QS (e78785f8...); PDF 1Vy14oTJt5-u5HokJhSQJWT1dlKGmF9wZ (93b39de5...)
# menu-ref.html = final-27dec/comenius with John Locke, Jean-Jacques Rousseau, Johann Pestalozzi and Friedrich Fröbel linked. Images not blurred (owner 27 Dec 23:12)
set -e
cd /home/claude/mm
P=friedrich-froebel; B=${1:?build name}; D=/home/claude/fr
mkdir -p $D/build; rm -rf $D/build/$B
[ -f $D/src/7.7-stamp.docx ] || python3 pages/friedrich-froebel-images/swap.py $D/src/7.7.docx $D/src/7.7-stamp.docx   # the stamp he sent 28 Dec 11:25
python3 tools/build_page.py --docx $D/src/7.7-stamp.docx --pdf $D/src/7.7.pdf --template education --title "Friedrich Fröbel: Originator of the Kindergarten" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/education-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -15 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-200 | tail -40
