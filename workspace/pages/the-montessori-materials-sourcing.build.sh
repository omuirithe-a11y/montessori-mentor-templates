#!/bin/bash
# Build command for The Montessori Materials Sourcing (2.5.3), 26 Dec 2026. Usage: bash pages/the-montessori-materials-sourcing.build.sh bN
# Word: Drive 1gIN5PKeUWw4Ksw7LdU_HHc3UdSAMVc5P (5b32f651); PDF 10L05zDKiFXM4qCF963__f5su4qehuTYp (d2880f78), as /home/claude/ms/src/2.5.3.docx/.pdf
# Menu: the live Comenius page's (26 Dec) with The Montessori Materials and this page linked (/home/claude/ms/menu-ref.html).
# Hero: its parent page's (The Montessori Materials), decided 18 Oct, Drive 1hPTyeojMuDCxkCLbJxtZv_e_9syGIOa0. Faces: none blurred, owner 26 Dec 15:39
set -e
cd /home/claude/mm
P=the-montessori-materials-sourcing; B=${1:?build name}; D=/home/claude/ms
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/2.5.3.docx --pdf $D/src/2.5.3.pdf --template resources --title "The Montessori Materials Sourcing" --folder $P \
  --menu-from $D/menu-ref.html --hero $D/src/hero/orig.jpg --hero-pos "center 50%" --section-href /essential-elements/ --no-blur pages/$P-noblur.json \
  --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
tail -5 $D/build/$B.log
