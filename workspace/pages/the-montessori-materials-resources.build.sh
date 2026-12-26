#!/bin/bash
# Build command for The Montessori Materials Resources (2.5.2), 26 Dec 2026. Usage: bash pages/the-montessori-materials-resources.build.sh bN
# Word: Drive 1Ck-lEZ4sC_lp4bab6k7t69LVMOL0O7vE (d0ad4bad...); PDF 1dgBYJ8uxaCyPj4NRxoRNgWLeERtoTarD (aea224ae...) as /home/claude/mr/src/2.5.2.docx/.pdf
# Menu: the live Comenius page's (26 Dec) with The Montessori Materials and this page linked (/home/claude/mr/menu-ref.html).
# Hero: its parent page's (The Montessori Materials), decided 18 Oct, Drive 1hPTyeojMuDCxkCLbJxtZv_e_9syGIOa0. Faces: none blurred, owner 26 Dec 12:22
set -e
cd /home/claude/mm
P=the-montessori-materials-resources; B=${1:?build name}; D=/home/claude/mr
mkdir -p $D/build; rm -rf $D/build/$B
python3 tools/build_page.py --docx $D/src/2.5.2.docx --pdf $D/src/2.5.2.pdf --template resources --title "The Montessori Materials Resources" --folder $P \
  --menu-from $D/menu-ref.html --hero $D/src/hero/orig.jpg --hero-pos "center 50%" --section-href /essential-elements/ --no-blur pages/$P-noblur.json \
  --settings pages/$P.py --out $D/build/$B > $D/build/$B.log 2>&1 || { tail -25 $D/build/$B.log; exit 1; }
tail -5 $D/build/$B.log
