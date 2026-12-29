#!/bin/bash
# Build command for Édouard Séguin (7.9), Education template. Usage: bash pages/edouard-seguin.build.sh bN
# Word: Drive 1bvPenRGuJm3p0SIzqJaJb6uV62Su5aZ6 (19764b25...); PDF 1aktB7dhHIpq4Oz0KBUWDUJDEWCOe7fBP (7b0128b9...) into /home/claude/se/src as 7.9.docx, 7.9.pdf
# menu-ref.html: pages/edouard-seguin-menu.py. Images not blurred (owner 27 Dec 23:12)
set -e
cd /home/claude/mm
P=edouard-seguin; B=${1:?build name}; D=/home/claude/se
mkdir -p $D/build; rm -rf $D/build/$B
[ -f $D/menu-ref.html ] || python3 pages/$P-menu.py
python3 tools/build_page.py --docx $D/src/7.9.docx --pdf $D/src/7.9.pdf --template education --title "Édouard Séguin: Pioneer of Special Education" --folder $P \
  --menu-from $D/menu-ref.html --no-blur pages/education-noblur.json --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
grep -v "^photo\|Warning\|warn" $D/build/$B.log | cut -c1-220 | tail -50
